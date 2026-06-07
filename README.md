# Agentic AI Prior Authorization & Medical Coding Assistant

A healthcare GenAI project that automates prior authorization and medical coding support using Agentic AI, MCP-style tools, FastAPI, Streamlit, and healthcare policy matching.

---

## Project Overview

Healthcare providers spend significant time preparing prior authorization requests for treatments, imaging, procedures, and medications. This project helps extract clinical facts, match payer policy criteria, suggest ICD-10/CPT codes, detect missing information, and generate a medical necessity letter for human review.

The project is built as a local-first healthcare GenAI application with a modular backend, agent-based workflow, API layer, and interactive frontend.

---

## Use Case

The application supports healthcare administrative and clinical review teams by helping them:

- Extract key clinical information from patient notes
- Match payer policy requirements
- Suggest ICD-10 diagnosis codes
- Suggest CPT procedure codes
- Identify missing information before submission
- Generate prior authorization medical necessity letters
- Support human-in-the-loop review

---

## Problem Statement

Prior authorization is a manual and time-consuming healthcare workflow. Clinical staff often need to review long patient notes, payer policy documents, diagnosis codes, procedure codes, and missing documentation requirements before submitting a request.

This process can lead to:

- Delayed approvals
- Manual administrative burden
- Missing documentation
- Incorrect or incomplete coding
- Higher denial risk
- Rework for clinical and billing teams

This project demonstrates how an agentic GenAI workflow can assist with this process using structured agents, MCP-style tools, policy matching, and human review.

---

## Solution

This project provides an AI-powered prior authorization assistant that accepts a clinical note and requested procedure, then generates a structured prior authorization package.

The system performs:

1. Clinical note intake
2. PHI-aware note handling
3. ICD-10 code suggestion
4. CPT code suggestion
5. Payer policy matching
6. Missing information detection
7. Medical necessity explanation
8. Prior authorization letter generation
9. Human review support

---

## Key Features

- Clinical note intake and summarization
- ICD-10 diagnosis code suggestions
- CPT procedure code suggestions
- Payer policy matching
- Missing information checklist
- Medical necessity reasoning
- Prior authorization letter generation
- Confidence and compliance check
- Human-in-the-loop review flow
- FastAPI backend
- Streamlit frontend
- MCP-style tool layer
- Local-first project structure

---

## Tech Stack

| Layer | Technology |
|---|---|
| Programming Language | Python |
| Backend API | FastAPI |
| Frontend UI | Streamlit |
| Data Processing | Pandas |
| API Validation | Pydantic |
| API Calls | Requests |
| Agent Workflow | Modular Python Agents |
| Tool Layer | MCP-style Python Tools |
| Medical Coding Data | ICD-10 and CPT sample CSV files |
| Policy Matching | Rule-based healthcare policy matching |
| Local LLM Ready | Ollama / Qwen2.5:1.5b-ready architecture |
| Version Control | Git and GitHub |

---

## Project Architecture

```text
Clinical Note + Requested Procedure
        |
        v
Intake Agent
        |
        v
Compliance Agent
        |
        v
Policy Agent
        |
        v
Coding Agent
        |
        v
Letter Generation Agent
        |
        v
Final Prior Authorization Package



| Agent            | Responsibility                                           |
| ---------------- | -------------------------------------------------------- |
| Intake Agent     | Reads clinical note and creates a clinical summary       |
| Compliance Agent | Masks basic PHI patterns and detects missing information |
| Policy Agent     | Loads payer policy and checks policy criteria match      |
| Coding Agent     | Suggests ICD-10 and CPT codes using sample coding data   |
| Letter Agent     | Generates a prior authorization medical necessity letter |


| Tool Module         | Purpose                                               |
| ------------------- | ----------------------------------------------------- |
| coding_tools.py     | Looks up ICD-10 and CPT codes from sample CSV files   |
| policy_tools.py     | Loads payer policy and checks policy criteria         |
| compliance_tools.py | Masks PHI patterns and checks missing required fields |




Output Generated

The system generates:

Clinical summary
Masked clinical note
Suggested ICD-10 codes
Suggested CPT codes
Payer policy match result
Missing information checklist
Prior authorization medical necessity letter
Confidence score
Human review requirement



Sample Use Case
Input
Patient is a 54-year-old male with chronic lower back pain for 8 months.
Pain radiates to the right leg with numbness and difficulty walking.
Patient completed NSAIDs, activity modification, and 6 weeks of physical therapy.
Provider is requesting MRI lumbar spine without contrast.


Expected Output
ICD-10:
M54.16 - Radiculopathy lumbar region
M54.50 - Low back pain unspecified

CPT:
72148 - MRI lumbar spine without contrast

Policy Match:
4 / 4 criteria matched

Missing Information:
Provider NPI missing
Insurance member ID missing
Exact physical therapy dates missing



Folder Structure
agentic-healthcare-prior-auth-assistant/
│
├── app/
│   ├── agents/
│   │   ├── intake_agent.py
│   │   ├── coding_agent.py
│   │   ├── policy_agent.py
│   │   ├── compliance_agent.py
│   │   └── letter_agent.py
│   │
│   ├── api/
│   │   ├── routes.py
│   │   └── server.py
│   │
│   ├── data/
│   │   ├── sample_clinical_note.txt
│   │   ├── payer_policy_mri.txt
│   │   ├── icd10_codes.csv
│   │   └── cpt_codes.csv
│   │
│   ├── mcp_tools/
│   │   ├── coding_tools.py
│   │   ├── policy_tools.py
│   │   └── compliance_tools.py
│   │
│   └── workflow.py
│
├── frontend/
│   └── streamlit_app.py
│
├── docs/
├── tests/
├── main.py
├── requirements.txt
├── README.md
└── .gitignore



## Local Setup

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd agentic-healthcare-prior-auth-assistant

2. Create virtual environment
python -m venv venv

3. Activate virtual environment on Windows
venv\Scripts\activate

4. Install dependencies
pip install -r requirements.txt



Run the Application
This project requires two terminals.

Terminal 1: Run FastAPI Backend
uvicorn app.api.server:app --reload

FastAPI will run at:
http://127.0.0.1:8000

Swagger API docs:
http://127.0.0.1:8000/docs


Terminal 2: Run Streamlit Frontend
streamlit run frontend/streamlit_app.py

Streamlit will run at:
http://localhost:8501


API Endpoint
Generate Prior Authorization Package
POST /prior-auth


Sample Request
{
  "clinical_note": "Patient is a 54-year-old male with chronic lower back pain for 8 months. Pain radiates to the right leg with numbness and difficulty walking. Patient completed NSAIDs, activity modification, and 6 weeks of physical therapy. Provider is requesting MRI lumbar spine without contrast.",
  "requested_procedure": "MRI lumbar spine without contrast"
}


Sample Response Fields
{
  "clinical_summary": "...",
  "masked_note": "...",
  "icd10_codes": [],
  "cpt_codes": [],
  "policy_match": {},
  "missing_information": [],
  "prior_authorization_letter": "...",
  "confidence_score": {}
}


Why This Project Is Valuable
This project demonstrates senior-level GenAI engineering concepts including:
Agentic AI workflow design
Healthcare prior authorization automation
Medical coding support
MCP-style tool integration
FastAPI backend development
Streamlit frontend development
Human-in-the-loop review
Healthcare compliance-aware design
Local-first GenAI architecture
Modular and extensible project structure



Senior GenAI Engineer Highlights
This project shows practical experience in:
Designing agent-based workflows
Building healthcare GenAI use cases
Creating API-driven AI applications
Structuring MCP-style tool integrations
Handling healthcare policy logic
Supporting medical coding workflows
Designing human review checkpoints
Building GitHub-ready AI project architecture


Future Enhancements
Add LangGraph workflow orchestration
Add ChromaDB-based RAG for payer policies
Add Ollama Qwen2.5:1.5b for LLM-generated summaries and letters
Add PDF upload support
Add SQLite audit logging
Add downloadable prior authorization letter
Add Docker support
Add unit tests with Pytest
Add RAGAS-style evaluation metrics
Add role-based review dashboard
Add generated letter export as PDF