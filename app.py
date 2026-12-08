import hashlib
import io
import json
import os

import streamlit as st
from dotenv import load_dotenv
from pypdf import PdfReader
import plotly.express as px

# Load the local .env before importing project modules that may read settings.
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))

from careerpilot.tools import ROLES, history
from careerpilot.graph import build_graph

st.set_page_config(
    page_title="CareerPilot AI",
    page_icon="🧭",
    layout="wide",
)

st.title("🧭 CareerPilot AI")
st.caption("Multi-agent career intelligence • LangGraph + Groq")

# Initialise session state before widgets use these values.
st.session_state.setdefault("resume", "")
st.session_state.setdefault("target", list(ROLES)[0] if ROLES else "AI / ML Engineer")
st.session_state.setdefault("interests", "")
st.session_state.setdefault("jd", "")
st.session_state.setdefault("report", None)
st.session_state.setdefault("last", None)
st.session_state.setdefault("upload_hash", None)
st.session_state.setdefault("chat_messages", [])

def sync_profile(field):
    value = st.session_state["edit_" + field]
    if value != st.session_state[field]:
        st.session_state[field] = value
        for name in ("report", "last", "job_match", "interview", "application", "chat", "chat_messages"):
            st.session_state.pop(name, None)

def profile_widget(field, widget, label, **kwargs):
    st.session_state["edit_" + field] = st.session_state[field]
    return widget(label, key="edit_" + field, on_change=sync_profile, args=(field,), **kwargs)

# Public deployments must not set LOCAL_HISTORY=1 or GROQ_API_KEY.
local_history = os.getenv("LOCAL_HISTORY", "0") == "1"


with st.sidebar:
    st.header("Settings")
    demo = st.toggle("Demo mode (no API calls)", value=True)

    if demo:
        key = ""
        model = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
        st.info("Demo mode is on. No Groq API calls will be made.")
    else:
        # A local .env key is prefilled; a visitor can replace it with their own.
        key = st.text_input(
            "Groq API key",
            value="",
            type="password",
            help="On your laptop this can be loaded from .env. Visitors can enter their own key.",
        )
        key = key.strip() or os.getenv("GROQ_API_KEY", "")
        model = st.text_input(
            "Groq model",
            value=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
        )

    page = st.radio(
        "Workspace",
        [
            "Overview",
            "Resume & ATS",
            "Job matching",
            "Roadmap & projects",
            "Mock interview",
            "Application assistant",
            "Career chat",
            "Agent monitor",
            "History",
        ],
    )
    st.caption(
        "AI mode sends resume text to Groq. Avoid uploading confidential information. "
        "History is local and opt-in."
    )


def execute(mode: str, question: str = "", jd: str | None = None):
    """Run the LangGraph workflow and return its final state."""
    if not demo and mode != "job_match" and not key.strip():
        st.error("Enter a Groq API key in the sidebar, or turn on Demo mode.")
        return None

    try:
        llm = None
        if not demo and mode != "job_match":
            from langchain_groq import ChatGroq

            llm = ChatGroq(
                api_key=key.strip(),
                model=model.strip(),
                temperature=0.2,
                max_tokens=1000,
                max_retries=1,
                timeout=60,
            )

        initial_state = {
            "resume": st.session_state.get("resume", ""),
            "target": st.session_state.get(
                "target", list(ROLES)[0] if ROLES else "AI / ML Engineer"
            ),
            "interests": st.session_state.get("interests", ""),
            "jd": jd if jd is not None else st.session_state.get("jd", ""),
            "question": question,
            "mode": mode,
            "outputs": {},
            "logs": [],
            "revisions": 0,
        }

        with st.spinner("Running CareerPilot agents…"):
            graph = build_graph(llm)
            result = graph.invoke(
                initial_state,
                config={"recursion_limit": 40},
            )
        return result

    except Exception as exc:
        st.error(
            "Analysis failed. Check your API key, model availability, internet connection, "
            "and installed dependencies."
        )
        st.caption(f"Error type: {type(exc).__name__}. If rate limited, wait 60 seconds before retrying.")
        return None


def show_output(name: str, source=None):
    """Safely display one agent result, if it exists."""
    report = source if source is not None else st.session_state.get("report")
    if not isinstance(report, dict):
        st.info("Run an analysis from Overview first.")
        return

    outputs = report.get("outputs", {})
    item = outputs.get(name) if isinstance(outputs, dict) else None
    if not isinstance(item, dict):
        st.info(f"No {name.replace('_', ' ')} result is available yet. Run the relevant analysis first.")
        return

    advice = item.get("advice", "")
    data = item.get("data")
    if advice:
        st.markdown(str(advice))
    if isinstance(data, dict) and data:
        if "score" in data:
            score = data["score"]
            st.metric("Checklist score" if name == "ats" else "Skill coverage", "Not enough keywords" if score is None else f"{score}%")
            if score is not None:
                st.progress(max(0, min(100, score)))
        for field in ("skills", "matched", "missing", "suggestions"):
            if field in data:
                st.markdown("**" + field.title() + "**")
                st.write(" · ".join(map(str, data[field])) or "None detected")
        if "sections" in data:
            st.table([{"Section": k.title(), "Detected": "Yes" if v else "No"} for k,v in data["sections"].items()])
            st.write(f"Word count: {data.get('words', 0)}")
        if "rankings" in data:
            st.dataframe([{"Career": r["role"], "Coverage (%)": r["score"]} for r in data["rankings"]], hide_index=True)
        if "items" in data:
            for row in data["items"]:
                if name == "roadmap":
                    with st.expander(f"Week {row['week']} — {row['goal']}", expanded=True):
                        st.write("Deliverable: " + row['deliverable'])
                        st.write("Resource: " + row['resource'])
                else:
                    with st.expander(row['title'], expanded=True):
                        st.write(row['purpose']); st.write("Stack: " + row['stack'])
                        for step in row['milestones']: st.write("• " + step)
        with st.expander("Technical details"):
            st.json(data)



def render_report(report: dict):
    outputs = report.get("outputs", {})
    if not isinstance(outputs, dict):
        st.warning("The workflow returned an unexpected result format.")
        return

    career_data = outputs.get("career", {}).get("data", {})
    rankings = career_data.get("rankings", []) if isinstance(career_data, dict) else []
    ats_data = outputs.get("ats", {}).get("data", {})
    resume_data = outputs.get("resume", {}).get("data", {})

    col1, col2, col3 = st.columns(3)
    top_score = rankings[0].get("score", 0) if rankings and isinstance(rankings[0], dict) else 0
    ats_score = ats_data.get("score", "—") if isinstance(ats_data, dict) else "—"
    skills = resume_data.get("skills", []) if isinstance(resume_data, dict) else []
    col1.metric("Target skill coverage", f"{outputs.get('skill_gap', {}).get('data', {}).get('score', 0)}%")
    col2.metric("ATS checklist", ats_score)
    col3.metric("Skills detected", len(skills) if isinstance(skills, list) else 0)

    if rankings:
        try:
            st.plotly_chart(
                px.bar(
                    rankings,
                    x="score",
                    y="role",
                    orientation="h",
                    range_x=[0, 100],
                    template="plotly_dark",
                    title="Recommended career paths",
                ),
                use_container_width=True,
            )
        except (KeyError, TypeError, ValueError):
            st.info("Career rankings are available, but could not be plotted.")

    st.caption("Scores measure curated skill keyword coverage, not hiring probability.")
    show_output("career", report)
    show_output("skill_gap", report)
    st.subheader("Learning roadmap")
    show_output("roadmap", report)
    st.subheader("Portfolio projects")
    show_output("project", report)

    export = {
        k: v for k, v in report.items()
        if k not in ("resume", "jd", "question")
    }
    st.download_button(
        "Download career report (JSON)",
        data=json.dumps(export, indent=2, default=str),
        file_name="career-report.json",
        mime="application/json",
    )

    readable_report = "\n\n".join(
        f"# {name.replace('_', ' ').title()}\n\n"
        f"{item.get('advice', '')}\n\n"
        f"```json\n{json.dumps(item.get('data', {}), indent=2, default=str)}\n```"
        for name, item in outputs.items()
        if isinstance(item, dict)
    )
    st.download_button(
        "Download readable report (Markdown)",
        data=readable_report,
        file_name="career-report.md",
        mime="text/markdown",
    )

    if st.button("Save analysis to history"):
        try:
            history("save", export) if local_history else st.session_state.setdefault("private_reports", []).append(export)
            st.success("Analysis saved to local database." if local_history else "Analysis saved to this session only.")
        except Exception as exc:
            st.error(f"Could not save analysis: {type(exc).__name__}: {exc}")


if page == "Overview":
    st.subheader("Your career profile")
    uploaded_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])
    sample_clicked = st.button("Load sample profile")

    if sample_clicked:
        st.session_state.resume = (
            "Education: Computer Science. Skills: Python, SQL, Git, pandas, "
            "LangGraph, RAG, Docker. Projects: Career chatbot. "
            "Experience: Student developer."
        )
        st.session_state.upload_hash = None
        st.session_state.report = None
        for name in ("job_match", "interview", "application", "chat_messages", "last"):
            st.session_state.pop(name, None)

    if uploaded_file is not None and not sample_clicked:
        pdf_bytes = uploaded_file.getvalue()
        current_hash = hashlib.sha256(pdf_bytes).hexdigest()
        if st.session_state.upload_hash != current_hash:
            try:
                reader = PdfReader(io.BytesIO(pdf_bytes))
                extracted_text = "\n".join(
                    page.extract_text() or "" for page in reader.pages[:30]
                )
                st.session_state.resume = extracted_text[:20000]
                st.session_state.report = None
                for name in ("job_match", "interview", "application", "chat_messages", "last"):
                    st.session_state.pop(name, None)
                st.session_state.upload_hash = current_hash
                if not extracted_text.strip():
                    st.warning("This PDF has no selectable text. Paste your resume text below.")
            except Exception as exc:
                st.error(f"Could not read this PDF: {type(exc).__name__}. Paste resume text manually.")

    profile_widget("resume", st.text_area, "Resume text (editable)", height=180, max_chars=20000)
    if ROLES:
        role_options = list(ROLES)
        current_target = st.session_state.get("target")
        if current_target not in role_options:
            st.session_state.target = role_options[0]
        profile_widget("target", st.selectbox, "Target career", options=role_options)
    else:
        st.text_input("Target career", key="target")

    profile_widget("interests", st.text_input, "Interests and career goals")
    profile_widget("jd", st.text_area, "Optional job description", max_chars=10000)

    if st.button("Generate career analysis", type="primary"):
        if not st.session_state.resume.strip():
            st.warning("Add resume text or upload a PDF first.")
        else:
            result = execute("analysis")
            if result:
                st.session_state.report = result
                st.session_state.last = result

    current_report = st.session_state.get("report")
    if isinstance(current_report, dict):
        render_report(current_report)

elif page == "Resume & ATS":
    show_output("resume")
    show_output("ats")

elif page == "Roadmap & projects":
    show_output("roadmap")
    show_output("project")

elif page == "Career chat":
    st.subheader("Career companion")
    st.caption("Ask about careers, skills, projects and interviews. A resume is optional.")
    messages = st.session_state.setdefault("chat_messages", [])
    if st.button("Clear conversation"):
        st.session_state.chat_messages = []
        st.rerun()
    for message in messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    if question := st.chat_input("Ask about your career", max_chars=1500):
        context = "\n".join(m["role"] + ": " + m["content"] for m in messages[-4:])[-450:]
        prompt = "Recent conversation:\n" + context + "\nLatest user question:\n" + question
        with st.chat_message("user"):
            st.markdown(question)
        with st.chat_message("assistant"):
            result = execute("chat", prompt)
            if result:
                st.session_state.last = result
                item = result.get("outputs", {}).get("chat", {})
                data = item.get("data", {})
                answer = item.get("advice", "")
                if data.get("generation_failed") or not answer.strip():
                    st.warning(answer or "No answer received. Try again.")
                else:
                    st.markdown(answer)
                    messages.extend([{"role": "user", "content": question},
                                     {"role": "assistant", "content": answer}])
                    del messages[:-40]
elif page in ["Job matching", "Mock interview", "Application assistant"]:
    mode_by_page = {
        "Job matching": "job_match",
        "Mock interview": "interview",
        "Application assistant": "application",
        "Career chat": "chat",
    }
    prompt_by_mode = {
        "job_match": "Paste the job description to compare it with your resume.",
        "interview": "Leave blank to generate interview questions, or paste a question and your answer.",
        "application": "Request a cover letter, recruiter email, LinkedIn summary or resume bullet improvements.",
        "chat": "Ask a question about your career, skills or learning plan.",
    }
    mode = mode_by_page[page]
    difficulty = st.selectbox("Difficulty", ["Internship / beginner", "Intermediate", "Advanced"]) if mode == "interview" else ""
    kind = st.selectbox("Document type", ["Cover letter", "Recruiter email", "LinkedIn summary", "Resume bullets"]) if mode == "application" else ""
    question = st.text_area(prompt_by_mode[mode], key=f"prompt_{mode}")

    if st.button("Run agent", type="primary"):
        if not st.session_state.get("resume", "").strip():
            st.warning("Add your resume in Overview first.")
            st.stop()
        if mode == "job_match" and not question.strip():
            st.warning("Paste a job description first.")
        else:
            result = execute(mode, ("Difficulty: " + difficulty + "\n" + (question or "Generate questions") if mode == "interview" else kind + "\n" + question if mode == "application" else question), jd=question if mode == "job_match" else None)
            if result:
                st.session_state[mode] = result
                st.session_state.last = result

    if mode in st.session_state:
        show_output(mode, st.session_state[mode])
        if "review" in st.session_state[mode].get("outputs", {}):
            show_output("review", st.session_state[mode])
    else:
        st.info("Run this agent to see its results. Complete a resume analysis first for personalised guidance.")

elif page == "Agent monitor":
    st.subheader("Agent workflow")
    st.graphviz_chart(
        'digraph { graph [bgcolor="#10131e"]; node [style=filled, fillcolor="#26213e", fontcolor=white, color="#a78bfa"]; edge [color="#a78bfa"]; supervisor -> {resume career skill_gap roadmap project ats job_match interview application chat review}; review -> supervisor; supervisor -> end; }'
    )
    st.caption("Architecture overview. The actual execution log appears after an agent run.")
    last_result = st.session_state.get("last") or {}
    logs = last_result.get("logs", []) if isinstance(last_result, dict) else []
    if last_result.get("outputs", {}).get("review"):
        show_output("review", last_result)
    if logs:
        st.dataframe(logs, use_container_width=True)
    else:
        st.info("No agent execution logs yet. Run an analysis first.")

elif page == "History":
    st.subheader("Saved analysis history")
    if not local_history:
        st.caption("Private browser-session history. Download reports before closing this session.")
        for i, report in enumerate(st.session_state.get("private_reports", [])):
            with st.expander(f"Report {i+1} · {report.get('target', '')}"):
                st.download_button("Download", json.dumps(report, indent=2), file_name=f"report-{i+1}.json", key=f"private_dl_{i}")
                if st.button("Delete", key=f"private_del_{i}"):
                    st.session_state.private_reports.pop(i)
                    st.rerun()
        if st.button("Clear session history"):
            st.session_state.private_reports = []
            st.rerun()
        st.stop()
    try:
        saved_items = history("list") or []
        if not saved_items:
            st.info("No saved reports yet. Save an analysis from the Overview page.")
        for item in saved_items:
            try:
                record_id, timestamp, data = item
            except (TypeError, ValueError):
                st.warning("A saved history entry has an unexpected format and was skipped.")
                continue

            target_name = data.get("target", "Career report") if isinstance(data, dict) else "Career report"
            with st.expander(f"{record_id} · {timestamp} · {target_name}"):
                st.json(data)
                st.download_button(
                    "Export report",
                    data=json.dumps(data, indent=2, default=str),
                    file_name=f"report-{record_id}.json",
                    mime="application/json",
                    key=f"download_{record_id}",
                )
                if st.button("Delete this report", key=f"delete_{record_id}"):
                    history("delete", record_id)
                    st.rerun()

        confirm_clear = st.checkbox("I understand: delete all saved reports")
        if confirm_clear and st.button("Clear all history"):
            history("clear")
            st.success("History cleared.")
            st.rerun()
    except Exception as exc:
        st.error(f"Could not load history: {type(exc).__name__}: {exc}")
