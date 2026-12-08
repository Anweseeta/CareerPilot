# CareerPilot AI
Local dark-themed career guidance dashboard using LangGraph, Streamlit and optional Groq. Python 3.11/3.12 recommended.

## Windows quick start
1. Extract ZIP. Double-click `setup.bat` (internet required for dependencies).
2. Double-click `run.bat`. Open the local URL shown in terminal.
3. Load sample profile and generate analysis in Demo mode. Demo uses deterministic tools and template advice, not an LLM.
4. For AI mode, turn off Demo mode and enter your Groq key in the sidebar or local `.env`. Model availability changes; set an available model in the sidebar. Never commit `.env`.

## Architecture
Supervisor routes eleven specialist nodes (resume, career, skill gap, roadmap, project, ATS, job match, interview, application, chat, review) using shared typed state. Review can trigger one roadmap revision. Deterministic Python tools compute skill coverage and ATS checklist; these are called by nodes, not autonomous LLM function calling. Agent monitor shows completed execution traces. Chat is profile-aware single-turn Q&A, not persistent conversation memory. Interview accepts a question and answer for feedback. History is opt-in SQLite with deletion. Reports export Markdown and JSON.

## Limitations and privacy
Curated role catalog is small and not live market data. Keyword matching cannot establish proficiency; scores are not hiring probabilities or actual ATS scores. Job matching covers recognized catalog skills only. PDF extraction is text-only, first 30 pages; scanned documents require pasted text. Groq receives resume and context in AI mode; use redacted resumes. Local history is unencrypted and generated advice may contain personal data. No authentication; run locally only. Free-tier limits and model availability depend on Groq. Full analysis uses multiple requests; retry later if rate limited. No paid infrastructure required. Demo advice is generic. Review is not independent factual verification.

## Tests
` .venv\Scripts\python.exe -m pytest -q ` from project root. Includes deterministic tool and graph smoke tests. Live API testing requires your key.

## Portfolio
Describe this as a LangGraph multi-agent workflow with conditional routing, deterministic skill scoring, optional LLM reasoning, local history and execution traces. Do not claim live job search or verified hiring predictions.
