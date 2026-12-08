
<div align="center">

# 🧭 CareerPilot AI

### An Agentic AI-Based Multi-Agent System for Personalized Career Guidance Using LangGraph

*Discover. Learn. Prepare. Achieve.*

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge)
![LangChain](https://img.shields.io/badge/LangChain-121212?style=for-the-badge)
![Groq](https://img.shields.io/badge/Groq-F55036?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)

![Version](https://img.shields.io/badge/Version-2.2-blue)
![Architecture](https://img.shields.io/badge/Architecture-Multi--Agent-purple)
![Deployment](https://img.shields.io/badge/Deployment-Streamlit_Cloud-red)
![Demo](https://img.shields.io/badge/Demo-No_API_Key_Required-green)
![AI](https://img.shields.io/badge/AI-Agentic_AI-orange)

**An intelligent career guidance platform powered by specialized AI agents, conditional workflows, deterministic analytics and large language models.**

[Live Application](https://careerpilot-aiii.streamlit.app/) • [Features](#-key-features) • [Architecture](#-system-architecture) • [Installation](#-installation-and-setup)

</div>

---

## 📖 Abstract

CareerPilot AI is an Agentic AI-based multi-agent system developed to provide personalized career guidance to students, graduates and job seekers.

The system integrates LangGraph-based agent orchestration, large language models through Groq, deterministic skill analysis, resume evaluation and interactive data visualization.

Multiple specialized agents collaborate through a supervisor-controlled workflow to analyze user profiles, identify skill gaps, recommend career paths, generate personalized learning roadmaps, suggest portfolio projects and assist with interview preparation.

Unlike conventional single-prompt AI chatbots, CareerPilot AI decomposes career guidance into specialized tasks, enabling modular execution, conditional routing, shared state management and structured output validation.

The application is deployed using Streamlit Community Cloud and supports both an API-free demonstration mode and an AI-powered mode using user-provided Groq API credentials.

---

## 🎯 Problem Statement

Students and early-career professionals frequently encounter difficulties in:

- Identifying suitable career paths.
- Understanding industry-specific technical requirements.
- Recognizing missing skills.
- Preparing effective resumes.
- Matching their profiles with job descriptions.
- Developing structured learning plans.
- Selecting meaningful portfolio projects.
- Preparing for technical and behavioral interviews.

Traditional career guidance platforms often provide generic recommendations or require users to navigate multiple disconnected tools.

CareerPilot AI addresses these challenges through a unified, personalized, multi-agent career intelligence platform.

---

## 🚀 Project Objectives

- Develop a functional Agentic AI-based application.
- Implement specialized agents using LangGraph.
- Enable supervisor-controlled conditional agent execution.
- Analyze resumes and identify technical competencies.
- Generate personalized career recommendations.
- Identify skill gaps and recommend learning strategies.
- Provide AI-assisted interview and application preparation.
- Optimize LLM usage within limited API budgets.
- Visualize agent execution and analytical results.
- Deploy an accessible web-based career guidance system.

---

## 🌐 Live Application

CareerPilot AI is deployed using Streamlit Community Cloud.

### [🚀 Launch CareerPilot AI](YOUR_STREAMLIT_URL)

The application supports:

- **Demo Mode:** Explore core features without an API key.
- **AI Mode:** Connect your own Groq API key for personalized AI-generated assistance.

No paid subscription is required by CareerPilot AI itself. External API usage remains subject to provider limits.

---

## ✨ Key Features

| Module | Functionality |
|---|---|
| 📄 Resume Intelligence | PDF resume extraction and technical skill identification |
| 🎯 Career Recommendations | Personalized career path ranking |
| 📊 ATS Resume Analysis | Heuristic resume evaluation and improvement suggestions |
| 🔍 Skill Gap Analysis | Identification of matched and missing technical skills |
| 💼 Job Description Matching | Resume-to-job skill compatibility analysis |
| 🗺️ Learning Roadmap | Personalized eight-week learning plans |
| 💡 Portfolio Projects | Three career-oriented project recommendations |
| 🎤 AI Mock Interview | Interview question generation and answer feedback |
| ✍️ Application Assistant | Cover letters, recruiter emails and professional summaries |
| 🤖 AI Career Companion | Context-aware conversational career guidance |
| 📈 Interactive Analytics | Career rankings and skill coverage visualizations |
| 🧠 Agent Monitor | Agent workflow visualization and execution logs |
| 🗃️ Analysis History | Local SQLite or session-based analysis history |
| 📥 Report Export | Downloadable Markdown and JSON analysis reports |
| 🔐 BYOK Support | Bring Your Own Groq API Key |
| 🆓 Demo Mode | Core functionality without external LLM requests |

---

## 🤖 Why CareerPilot AI Is an Agentic AI System

CareerPilot AI implements several fundamental Agentic AI concepts.

| Agentic AI Concept | Implementation |
|---|---|
| Task Decomposition | Career guidance is divided into specialized analytical and generative tasks. |
| Multi-Agent Collaboration | Multiple agent nodes contribute to a shared career analysis workflow. |
| Supervisor Architecture | A central supervisor coordinates agent execution. |
| Conditional Routing | Agents are selected according to the requested task. |
| Shared State | Agents exchange information through LangGraph state. |
| Tool Integration | Python-based analytical functions perform deterministic computations. |
| LLM Integration | Generative agents use Groq-hosted language models. |
| Reflection and Review | A review agent checks structural completeness of generated plans. |
| Error Recovery | Retry mechanisms and fallback plans handle selected generation failures. |
| Observability | Agent execution status, duration and workflow logs are displayed. |
| Human-in-the-Loop | Users provide profiles, select goals, initiate tasks and review recommendations. |

The system uses controlled agent orchestration rather than unrestricted autonomous execution.

---

## 🧠 System Architecture

CareerPilot AI follows a hybrid multi-agent architecture that combines deterministic analytical agents with LLM-powered generative agents.

```mermaid
flowchart TD
    U["User Input"] --> UI["Streamlit Interface"]
    UI --> S["LangGraph Supervisor"]

    S --> R["Resume Agent"]
    S --> C["Career Agent"]
    S --> G["Skill Gap Agent"]
    S --> A["ATS Agent"]
    S --> J["Job Matching Agent"]
    S --> L["Roadmap Agent"]
    S --> P["Project Agent"]
    S --> I["Interview Agent"]
    S --> AP["Application Agent"]
    S --> CH["Career Chat Agent"]
    S --> V["Review Agent"]

    R --> T["Deterministic Python Tools"]
    C --> T
    G --> T
    A --> T
    J --> T

    L --> AI["Groq LLM"]
    P --> AI
    I --> AI
    AP --> AI
    CH --> AI

    T --> ST["Shared LangGraph State"]
    AI --> ST
    V --> ST

    ST --> S
    S --> O["Final Results"]
    O --> D["Interactive Dashboard"]
    D --> H["Analysis History"]
    D --> E["Report Export"]

    classDef supervisor fill:#7c3aed,color:#fff,stroke:#5b21b6
    classDef analytical fill:#0f766e,color:#fff,stroke:#115e59
    classDef generative fill:#2563eb,color:#fff,stroke:#1d4ed8

    class S supervisor
    class R,C,G,A,J,T analytical
    class L,P,I,AP,CH,AI generative
```

---

## 👥 Specialized Agents

The system consists of eleven specialized worker agents coordinated by a supervisor.

| Agent | Responsibility | Execution Type |
|---|---|---|
| Supervisor | Workflow coordination and conditional routing | Rule-based |
| Resume Agent | Resume processing and skill extraction | Deterministic |
| Career Agent | Career suitability ranking | Deterministic |
| Skill Gap Agent | Identification of missing competencies | Deterministic |
| ATS Agent | Resume completeness evaluation | Deterministic |
| Job Matching Agent | Job description compatibility analysis | Deterministic |
| Roadmap Agent | Personalized learning plan generation | LLM / Fallback |
| Project Agent | Portfolio project recommendations | LLM / Fallback |
| Interview Agent | Interview questions and feedback | LLM |
| Application Agent | Professional application content | LLM |
| Career Chat Agent | Conversational career guidance | LLM |
| Review Agent | Structural validation of recommendations | Rule-based |

This hybrid design reduces unnecessary LLM calls while maintaining personalized assistance.

---

## 🔄 Agent Workflow

```mermaid
flowchart TD
    A["Start"] --> B["Collect User Profile"]
    B --> C["Extract Resume Skills"]
    C --> D["Rank Career Paths"]
    D --> E["Identify Skill Gaps"]
    E --> F["Evaluate Resume"]
    F --> G{"Job Description Available?"}
    G -->|Yes| H["Job Matching"]
    G -->|No| I["Generate Learning Roadmap"]
    H --> I
    I --> J["Recommend Portfolio Projects"]
    J --> K["Review Generated Results"]
    K --> L["Display Career Report"]
    L --> M["Export or Save Results"]
    M --> N["End"]
```

Interactive requests such as career chat, mock interviews and application drafting use task-specific agent routes rather than executing the entire career analysis workflow.

---

## ⚡ LLM Optimization and Reliability

CareerPilot AI is designed to operate efficiently within limited API resources.

### Token Optimization

- Compact prompt construction.
- Task-specific context selection.
- Limited conversational history.
- Agent-specific output token budgets.
- Reduced redundant LLM calls.
- Deterministic processing for analytical tasks.
- Optimized reasoning settings for compatible models.

### Reliability Mechanisms

- Automatic retries for incomplete responses.
- Structured JSON validation.
- Template-based roadmap fallback.
- Template-based portfolio project fallback.
- API authentication error handling.
- Rate-limit error handling.
- Model availability error handling.
- Preservation of usable partial responses.
- Exclusion of failed responses from chatbot history.

These mechanisms improve application resilience without requiring a paid AI infrastructure.

---

## 📊 Analytical Methodology

### Career Skill Coverage

Career recommendations are based on the overlap between detected resume skills and curated role-specific skill requirements.

Conceptually:

    Skill Coverage = (Matched Required Skills / Total Required Skills) × 100

### Skill Gap Identification

    Missing Skills = Required Skills − Detected Skills

### Resume Evaluation

The ATS module evaluates resume characteristics using a heuristic checklist covering relevant skills, resume sections and other detectable indicators.

### Job Description Matching

The system compares detected candidate skills with skills identified in a job description.

These scores are indicative analytical measures and should not be interpreted as actual hiring probabilities.

---

## 🛠️ Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Agentic AI Framework | LangGraph |
| LLM Integration | LangChain |
| AI Inference | Groq API |
| Language Model | GPT-OSS or other available compatible models |
| Frontend | Streamlit |
| Backend | Python |
| Database | SQLite |
| Data Visualization | Plotly |
| PDF Processing | PyPDF |
| Configuration Management | Python-dotenv |
| Automated Testing | Pytest |
| Version Control | Git |
| Source Repository | GitHub |
| Deployment | Streamlit Community Cloud |

---

## 🖥️ Application Modules

### 1. Overview

Provides a centralized workspace for uploading resumes, entering career preferences and generating comprehensive career analysis reports.

### 2. Resume & ATS

Analyzes resume content, identifies technical skills and evaluates resume completeness.

### 3. Job Matching

Compares the candidate's skills with a provided job description and highlights missing requirements.

### 4. Roadmap & Projects

Generates structured learning roadmaps and practical portfolio project recommendations aligned with career objectives.

### 5. Mock Interview

Supports AI-generated interview questions, preparation strategies and response evaluation.

### 6. Application Assistant

Assists with cover letters, recruiter communication, LinkedIn summaries and resume content improvements.

### 7. Career Chat

Provides conversational career guidance using relevant profile information and recent conversation context.

### 8. Agent Monitor

Displays the multi-agent architecture, agent execution status, processing duration and workflow logs.

### 9. History

Allows users to access previous analyses through session-based history or optional local SQLite storage.

---

## 📂 Project Structure

```text
CareerPilot/
│
├── .streamlit/
│   └── config.toml
│
├── careerpilot/
│   ├── __init__.py
│   ├── graph.py
│   ├── plans.py
│   └── tools.py
│
├── tests/
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── setup.bat
├── run.bat
└── README.md
```

### Core Components

| File | Purpose |
|---|---|
| app.py | Streamlit application and user interaction |
| graph.py | Agent definitions, orchestration and workflow routing |
| tools.py | Skill extraction, analytical scoring and utility functions |
| plans.py | Structured plan validation and fallback generation |
| config.toml | Streamlit interface configuration |
| requirements.txt | Python dependencies |
| tests/ | Automated application tests |

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.11 or 3.12 recommended
- Git
- Internet connection for AI Mode
- Groq API key for generative features

### Step 1: Clone the Repository

```bash
git clone https://github.com/Anweseeta/CareerPilot.git
cd CareerPilot
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

### Quick Setup for Windows

Alternatively, use the provided scripts:

```powershell
.\setup.bat
.\run.bat
```

---

## 🔑 API Configuration

CareerPilot AI supports two operating modes.

### Demo Mode

- No API key required.
- Deterministic career analytics.
- Resume evaluation.
- Skill gap analysis.
- Template-based learning plans.
- Demonstration responses for selected AI features.

### AI Mode

1. Visit the [Groq Console](https://console.groq.com/keys).
2. Create an API key.
3. Open CareerPilot AI.
4. Disable Demo Mode.
5. Enter the API key in the sidebar.
6. Select a compatible model.

For local development, create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
GROQ_MODEL=openai/gpt-oss-120b
```

Model availability and free-tier limits may change.

**Never upload your API key or `.env` file to GitHub.**

---

## 🧪 Testing and Validation

Run the automated tests using:

```bash
python -m pytest tests -v
```

For Windows virtual environments:

```powershell
.\.venv\Scripts\python.exe -m pytest tests -v
```

Validation areas include:

- Skill extraction.
- Career ranking.
- Resume evaluation.
- Job matching.
- Structured plan generation.
- Fallback mechanisms.
- Agent workflow execution.

Live AI features additionally require functional API credentials and available inference capacity.

---

## 🔒 Privacy and Security

- API credentials are provided by individual users.
- Secret credentials must remain outside version control.
- Demo Mode avoids external LLM requests.
- AI Mode sends relevant user information to the inference provider.
- Online analysis history is session-based.
- Persistent SQLite history is intended for optional local use.
- Local history is not encrypted.
- Users should avoid uploading confidential personal information.
- AI-generated professional content should be reviewed before use.

---

## ⚠️ Current Limitations

- Resume analysis relies primarily on text extraction and skill detection.
- ATS scores are heuristic estimates rather than commercial ATS results.
- Career recommendations use curated skill requirements.
- Scanned PDF documents may require manual text entry.
- Live job-market information is not currently integrated.
- AI responses may contain inaccurate information.
- API rate limits may temporarily affect generative features.
- The public deployment does not include a complete authenticated account system.

---

## 🔮 Future Scope

- Retrieval-Augmented Generation for career knowledge.
- Graph RAG-based skill intelligence.
- Semantic resume and job description matching.
- Real-time job and internship discovery.
- Autonomous job search assistance with user approval.
- Personalized career progress tracking.
- User authentication and persistent profiles.
- Voice-enabled mock interviews.
- Multilingual career guidance.
- Advanced agent reflection and evaluation.
- Skill knowledge graph integration.
- Cloud-native scalable deployment.

---

## 🎓 Academic Relevance

**Subject:** Agentic AI

**Project Title:** CareerPilot AI – An Agentic AI-Based Multi-Agent System for Personalized Career Guidance Using LangGraph

### Concepts Demonstrated

- Agentic AI fundamentals
- Multi-Agent Systems
- Supervisor-worker architecture
- Agent orchestration
- Conditional workflow routing
- Shared state management
- Agent collaboration
- Tool-assisted reasoning
- Large language model integration
- Prompt engineering
- Structured output generation
- Reflection and validation
- Error recovery
- Human-guided agent execution
- Agent observability
- Cloud deployment

---

## 🌍 Real-World Applications

CareerPilot AI can be applied in:

- University career guidance departments.
- Student placement and training cells.
- Technical education platforms.
- Internship preparation programs.
- Professional skill development.
- Career transition assistance.
- Resume improvement services.
- Interview preparation platforms.

---

## 🏆 Project Highlights

- End-to-end Agentic AI application.
- Eleven specialized worker agents and one supervisor.
- Nine interactive application modules.
- Hybrid deterministic and generative architecture.
- Conditional LangGraph workflows.
- Structured learning and project recommendations.
- Interactive analytical dashboards.
- API-efficient inference strategies.
- Demo mode without API credentials.
- Public cloud deployment.
- Modular and extensible Python implementation.

---

## 👩‍💻 Developer

**Anweseeta Sahoo**

Student Developer | Artificial Intelligence | Agentic AI | Machine Learning | Generative AI

[![GitHub](https://img.shields.io/badge/GitHub-Anweseeta-181717?style=for-the-badge&logo=github)](https://github.com/Anweseeta)

---

## 🤝 Contributions

Suggestions, feedback and improvements are welcome.

If you encounter an issue or have a feature recommendation, feel free to open an issue in the GitHub repository.

---

## ⭐ Support

If you find this project useful or interesting, consider giving the repository a star.

<div align="center">

### 🧭 CareerPilot AI

**Navigate Your Career with Intelligence.**

*Built with Python, LangGraph, Groq and Streamlit.*

</div>
