# StudyBuddy AI

A small multi-agent learning assistant, built to learn the fundamentals
of Agentic AI. A student's request is routed by an **Orchestrator** to
one or more specialist agents — a **Study Agent** and a **Quiz
Agent** — whose outputs are combined by a **Response Agent** into one
final answer.

```
USER
  │
  ▼
REQUEST
  │
  ▼
ORCHESTRATOR
  │
  ├──────────────┐
  ▼              ▼
STUDY AGENT   QUIZ AGENT
  │              │
  └──────┬───────┘
         ▼
 RESPONSE AGENT
         │
         ▼
   FINAL ANSWER
```

The workflow is implemented with **LangGraph**, LLM calls go through
**LangChain** to the **Gemini API**, the backend is **FastAPI**, and
the frontend is **React + Tailwind CSS**.

This is intentionally an MVP: no auth, no database, no RAG, no
long-term memory. See the SDD for the full design rationale and the
phase 2 roadmap.

## Project structure

```
studybuddy-ai/
├── backend/
│   ├── main.py              FastAPI app, POST /api/chat
│   ├── agents/               orchestrator, study, quiz, response
│   ├── graph/                shared state + LangGraph workflow
│   ├── models/                request/response schemas
│   ├── services/              Gemini LLM wrapper
│   └── tests/                 pytest suite
└── frontend/
    └── src/
        ├── App.jsx
        ├── components/         ChatInput, AgentActivity, ResponsePanel
        └── services/api.js
```

## Running it

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# edit .env and set GOOGLE_API_KEY=your_gemini_api_key

uvicorn main:app --reload --port 8000
```

The API is now live at `http://localhost:8000`. Check
`http://localhost:8000/api/health` to confirm it's up.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`.

### Tests

```bash
cd backend
pytest
```

Agent and API tests mock the LLM call, so the suite runs without a
Gemini key and without network access.

## How a request flows

1. You type a query in the UI and hit **Send**.
2. The frontend `POST`s it to `/api/chat`.
3. FastAPI hands the query to the compiled LangGraph workflow.
4. The **Orchestrator** node applies keyword rules to decide which
   agents are needed (`study`, `quiz`, or both — defaulting to `study`
   for unclear intent).
5. The selected agent(s) run — Study and Quiz are independent
   branches, so LangGraph can run them in the same step when both are
   selected.
6. The **Response Agent** combines whatever results exist into one
   Markdown answer.
7. FastAPI returns `{ success, selected_agents, activity, response }`.
8. The UI shows which agents ran (Agent Activity panel) and renders
   the final Markdown response.

## Notes on the LangGraph state

The shared state's `activity` field uses an `operator.add` reducer,
because Study and Quiz can write to it in the same step when both are
selected — without a reducer LangGraph rejects two concurrent writes
to one key. Each node returns only its own new entry (e.g.
`["Study Agent completed"]`); the reducer appends it, so nodes must
**not** re-return the accumulated list themselves.

## Extending it

See the SDD's Phase 2 section for the intended next steps: an
LLM-based router in place of keyword rules, sequential agent
communication (Quiz reading Study's output), a Summary Agent, a
simple tool-using agent, and eventually RAG.
