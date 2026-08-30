# StudyBuddy AI --- Software Design Document (SDD)

**Project:** StudyBuddy AI -- Multi-Agent Learning Assistant\
**Version:** 1.0\
**Status:** MVP / Learning Project\
**Target Duration:** 3--5 days\
**Primary Goal:** Learn the fundamentals of Agentic AI by building a
small, observable multi-agent application.

------------------------------------------------------------------------

## 1. Project Overview

StudyBuddy AI is a small multi-agent learning assistant that accepts a
student's natural-language request and routes it to one or more
specialized AI agents.

The MVP contains four logical agents:

1.  **Orchestrator** --- determines which agents are required.
2.  **Study Agent** --- explains academic concepts.
3.  **Quiz Agent** --- creates interview/quiz questions.
4.  **Response Agent** --- combines agent outputs into one final
    response.

The workflow is implemented with **LangGraph**, LLM calls are handled
through **LangChain**, the backend uses **FastAPI**, and the frontend
uses **React + Tailwind CSS**.

The project intentionally excludes authentication, databases, RAG,
vector databases, long-term memory, and complex tool use. These features
can be introduced after the core workflow is understood.

------------------------------------------------------------------------

# 2. Problem Statement

A normal chatbot may answer different types of student requests through
one general-purpose prompt.

For example:

> Explain DBMS normalization and give me interview questions.

A multi-agent system separates these responsibilities:

``` text
User Request
     |
     v
Orchestrator
     |
     +---------> Study Agent
     |
     +---------> Quiz Agent
     |
     v
Response Agent
     |
     v
Final Answer
```

This allows the project to demonstrate:

-   specialized agents
-   orchestration
-   conditional routing
-   parallel agent execution
-   shared state
-   agent-to-agent communication
-   response synthesis
-   observable workflows

------------------------------------------------------------------------

# 3. Learning Objectives

By completing this project, the developer should understand:

## 3.1 LLM Integration

-   How to call an LLM from Python.
-   How prompts affect model behavior.
-   How to structure model input and output.
-   How to handle API errors.

## 3.2 LangChain

Understand:

-   chat models
-   prompts
-   message-based interactions
-   model invocation
-   basic chains/components

## 3.3 Agents

Understand that an agent is a specialized AI component with:

-   a role
-   a responsibility
-   instructions
-   input
-   output

## 3.4 Orchestration

Understand how a manager determines:

-   which agent should run
-   whether multiple agents are required
-   what information should be passed onward

## 3.5 LangGraph

Understand:

-   State
-   Nodes
-   Edges
-   Conditional edges
-   START
-   END
-   Workflow execution

## 3.6 Agent Communication

Understand how one node's output becomes part of the shared workflow
state and can be consumed by another node.

## 3.7 Full-Stack Integration

Understand the path:

``` text
React
  ↓
HTTP
  ↓
FastAPI
  ↓
LangGraph
  ↓
Agents
  ↓
Gemini
  ↓
FastAPI
  ↓
React
```

------------------------------------------------------------------------

# 4. Scope

## 4.1 Included in MVP

-   React frontend
-   Tailwind CSS
-   FastAPI backend
-   Gemini API
-   LangChain
-   LangGraph
-   Study Agent
-   Quiz Agent
-   Orchestrator
-   Response Agent
-   Shared graph state
-   Conditional routing
-   Agent execution status
-   Basic error handling
-   Basic automated tests
-   Environment-variable configuration

## 4.2 Explicitly Not Included

Do not implement these in the MVP:

-   User authentication
-   User accounts
-   Database
-   PostgreSQL
-   Supabase
-   RAG
-   Vector database
-   PDF ingestion
-   Web search tools
-   Long-term memory
-   Conversation persistence
-   Autonomous tool use
-   Multi-user authorization
-   Production deployment optimization
-   Billing

These are intentionally deferred so the core Agentic AI concepts remain
clear.

------------------------------------------------------------------------

# 5. Functional Requirements

## FR-01 --- Submit Query

The user must be able to enter a natural-language study request.

Example:

``` text
Explain operating system scheduling.
```

## FR-02 --- Route Query

The orchestrator must determine which specialist agents are required.

Initial routing rules:

``` text
explain / teach / describe / what is
    → Study Agent

question / quiz / interview / viva
    → Quiz Agent

both study intent and quiz intent
    → Study Agent + Quiz Agent
```

## FR-03 --- Study Response

The Study Agent must generate a clear educational explanation.

Expected structure:

``` text
Definition
Key Concepts
Example
Important Points
```

## FR-04 --- Quiz Response

The Quiz Agent must generate five relevant questions.

## FR-05 --- Combined Response

If multiple agents execute, the Response Agent must synthesize their
outputs.

## FR-06 --- Execution Visibility

The frontend should display agent execution status.

Example:

``` text
✓ Orchestrator
✓ Study Agent
✓ Quiz Agent
✓ Response Agent
```

## FR-07 --- Error Handling

The application must return a useful error if:

-   the Gemini API key is missing
-   the LLM request fails
-   the graph execution fails
-   the frontend cannot reach the backend

------------------------------------------------------------------------

# 6. Non-Functional Requirements

## NFR-01 --- Simplicity

The code must remain understandable to someone learning Agentic AI.

Avoid unnecessary abstractions.

## NFR-02 --- Modularity

Each agent must have its own module.

## NFR-03 --- Observability

The workflow should expose which agents ran.

## NFR-04 --- Configuration

Secrets must never be hardcoded.

## NFR-05 --- Maintainability

The graph should be easy to extend with additional agents later.

## NFR-06 --- Responsiveness

The UI should clearly show that processing is occurring while the graph
executes.

------------------------------------------------------------------------

# 7. High-Level Architecture

``` text
┌──────────────────────┐
│        User          │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│   React Frontend     │
│   + Tailwind CSS     │
└──────────┬───────────┘
           │ POST /api/chat
           ▼
┌──────────────────────┐
│      FastAPI         │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────────────────────┐
│             LangGraph                │
│                                      │
│  ┌───────────────┐                   │
│  │ Orchestrator  │                   │
│  └───────┬───────┘                   │
│          │                            │
│     ┌────┴─────┐                      │
│     ▼          ▼                      │
│ ┌────────┐ ┌────────┐                 │
│ │ Study  │ │  Quiz  │                 │
│ │ Agent  │ │ Agent  │                 │
│ └────┬───┘ └───┬────┘                 │
│      └────┬────┘                       │
│           ▼                            │
│   ┌────────────────┐                  │
│   │ Response Agent │                  │
│   └────────────────┘                  │
└──────────┬───────────────────────────┘
           │
           ▼
      Gemini LLM
```

------------------------------------------------------------------------

# 8. Recommended Repository Structure

``` text
studybuddy-ai/
│
├── README.md
├── .gitignore
│
├── backend/
│   ├── .env
│   ├── requirements.txt
│   ├── main.py
│   │
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── orchestrator.py
│   │   ├── study_agent.py
│   │   ├── quiz_agent.py
│   │   └── response_agent.py
│   │
│   ├── graph/
│   │   ├── __init__.py
│   │   ├── state.py
│   │   └── workflow.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   └── llm.py
│   │
│   └── tests/
│       ├── test_orchestrator.py
│       ├── test_agents.py
│       └── test_api.py
│
└── frontend/
    ├── package.json
    ├── src/
    │   ├── components/
    │   │   ├── ChatInput.jsx
    │   │   ├── AgentActivity.jsx
    │   │   └── ResponsePanel.jsx
    │   │
    │   ├── services/
    │   │   └── api.js
    │   │
    │   ├── App.jsx
    │   ├── main.jsx
    │   └── index.css
    │
    └── public/
```

------------------------------------------------------------------------

# 9. Technology Stack

  Layer                Technology
  -------------------- --------------
  Frontend             React
  Styling              Tailwind CSS
  Backend              FastAPI
  Language             Python
  LLM Framework        LangChain
  Workflow             LangGraph
  Model Provider       Gemini API
  HTTP                 REST
  Testing              pytest
  Package Management   pip / npm

Use the current supported LangChain/Gemini integration packages rather
than relying on deprecated package names.

------------------------------------------------------------------------

# 10. Environment Configuration

Backend `.env`:

``` env
GOOGLE_API_KEY=your_gemini_api_key
```

Never commit `.env`.

`.gitignore`:

``` text
.env
__pycache__/
*.pyc
node_modules/
.venv/
venv/
```

------------------------------------------------------------------------

# 11. Shared Graph State

The most important LangGraph concept in this project is **state**.

Recommended state:

``` python
from typing import TypedDict, List, Optional

class StudyBuddyState(TypedDict):
    user_query: str
    selected_agents: List[str]
    study_result: Optional[str]
    quiz_result: Optional[str]
    final_response: Optional[str]
    activity: List[str]
```

Conceptually:

``` text
                    State
                      |
        ┌─────────────┼─────────────┐
        │             │             │
   user_query   selected_agents   results
                                      |
                              final_response
```

Each node reads from and updates the state.

------------------------------------------------------------------------

# 12. Agent Design

## 12.1 Orchestrator

### Responsibility

Determine which specialist agents are required.

### MVP Implementation

Use deterministic rules first.

Pseudo-logic:

``` python
def route_query(query):
    query = query.lower()

    study = any(
        word in query
        for word in ["explain", "teach", "describe", "what is", "concept"]
    )

    quiz = any(
        word in query
        for word in ["question", "quiz", "interview", "viva"]
    )

    selected = []

    if study:
        selected.append("study")

    if quiz:
        selected.append("quiz")

    if not selected:
        selected.append("study")

    return selected
```

This is intentionally simple.

The objective is to understand routing before introducing an LLM router.

------------------------------------------------------------------------

# 13. Study Agent

## Responsibility

Teach an academic topic clearly.

### System Prompt

``` text
You are the Study Agent in a multi-agent student learning system.

Your responsibility is to explain academic concepts clearly and accurately.

Rules:
- Use simple language.
- Explain the core definition first.
- Break complex ideas into sections.
- Use examples when useful.
- Focus on teaching rather than generating interview questions.
- Do not mention internal agents or orchestration.
```

### Input

``` text
Explain DBMS normalization.
```

### Expected Output

``` text
## DBMS Normalization

### Definition
...

### Why it is used
...

### Normal Forms
...

### Example
...
```

------------------------------------------------------------------------

# 14. Quiz Agent

## Responsibility

Generate interview, viva, or quiz questions.

### System Prompt

``` text
You are the Quiz Agent in a multi-agent student learning system.

Your responsibility is to create useful questions for student preparation.

Rules:
- Generate exactly 5 questions.
- Match the questions to the requested topic.
- Prefer conceptual and interview-style questions.
- Do not provide a long concept explanation unless necessary.
- Do not mention internal agents or orchestration.
```

### Input

``` text
Generate interview questions on DBMS.
```

### Expected Output

``` text
1. What is DBMS?

2. What is normalization?

3. What is a primary key?

4. What is a foreign key?

5. What is the difference between SQL and NoSQL?
```

------------------------------------------------------------------------

# 15. Response Agent

## Responsibility

Combine outputs from specialist agents.

### System Prompt

``` text
You are the Response Agent.

Combine the available specialist outputs into one useful response.

Rules:
- Preserve important information.
- Remove unnecessary repetition.
- Use clear Markdown formatting.
- If a study explanation exists, present it first.
- If quiz questions exist, present them after the explanation.
- Do not mention internal implementation details.
```

### Example

Input:

``` text
Study Result:
DBMS is...

Quiz Result:
1. What is DBMS?
2. ...
```

Output:

``` text
# DBMS

## Explanation

DBMS is...

## Interview Questions

1. What is DBMS?
2. ...
```

------------------------------------------------------------------------

# 16. LangGraph Workflow

The graph should contain:

``` text
START
  |
  v
Orchestrator
  |
  +------------------+
  |                  |
  v                  v
Study Agent       Quiz Agent
  |                  |
  +--------+---------+
           |
           v
    Response Agent
           |
           v
          END
```

For a study-only query:

``` text
START
 ↓
Orchestrator
 ↓
Study Agent
 ↓
Response Agent
 ↓
END
```

For a quiz-only query:

``` text
START
 ↓
Orchestrator
 ↓
Quiz Agent
 ↓
Response Agent
 ↓
END
```

For a combined query:

``` text
START
 ↓
Orchestrator
 ↓
Study Agent ──┐
              ├──> Response Agent
Quiz Agent ───┘
                    ↓
                   END
```

------------------------------------------------------------------------

# 17. Important LangGraph Concept

The graph is not simply a collection of Python functions.

Each node operates on shared state.

Conceptually:

``` text
State
 ↓
Orchestrator
 ↓
State updated:
selected_agents = ["study", "quiz"]
 ↓
Study Agent
 ↓
State updated:
study_result = "..."
 ↓
Quiz Agent
 ↓
State updated:
quiz_result = "..."
 ↓
Response Agent
 ↓
State updated:
final_response = "..."
```

This is the key concept to understand.

------------------------------------------------------------------------

# 18. Parallel vs Sequential Execution

For the MVP, the conceptual target is:

``` text
              ┌── Study Agent ──┐
Orchestrator ─┤                 ├── Response Agent
              └── Quiz Agent ──┘
```

Study and Quiz do not need each other's output.

Therefore, they can be treated as independent branches.

Later, learn sequential communication:

``` text
Study Agent
    ↓
Quiz Agent
    ↓
Response Agent
```

For example, the Quiz Agent could generate questions specifically from
the Study Agent's explanation.

Do not make this dependency mandatory in v1.

------------------------------------------------------------------------

# 19. API Design

## POST `/api/chat`

### Request

``` json
{
  "query": "Explain DBMS normalization and give interview questions"
}
```

### Response

``` json
{
  "success": true,
  "query": "Explain DBMS normalization and give interview questions",
  "selected_agents": [
    "study",
    "quiz"
  ],
  "activity": [
    "Orchestrator completed",
    "Study Agent completed",
    "Quiz Agent completed",
    "Response Agent completed"
  ],
  "response": "# DBMS Normalization..."
}
```

------------------------------------------------------------------------

# 20. API Error Response

Example:

``` json
{
  "success": false,
  "error": "Unable to process request"
}
```

Do not expose API keys, stack traces, or internal secrets to the
frontend.

------------------------------------------------------------------------

# 21. Backend Flow

`main.py` should roughly perform:

``` text
Receive request
      ↓
Validate request
      ↓
Invoke LangGraph
      ↓
Read final state
      ↓
Return JSON
```

The graph itself should own agent orchestration.

FastAPI should not contain the agent routing logic.

------------------------------------------------------------------------

# 22. Frontend Design

The UI should remain intentionally small.

``` text
┌─────────────────────────────────────────┐
│              StudyBuddy AI              │
│     Multi-Agent Learning Assistant      │
├─────────────────────────────────────────┤
│                                         │
│ Ask StudyBuddy                          │
│                                         │
│ ┌─────────────────────────────────────┐ │
│ │ Explain DBMS and give questions...  │ │
│ └─────────────────────────────────────┘ │
│                                         │
│              [ Send ]                   │
│                                         │
├─────────────────────────────────────────┤
│ Agent Activity                          │
│                                         │
│ ✓ Orchestrator                          │
│ ✓ Study Agent                           │
│ ✓ Quiz Agent                            │
│ ✓ Response Agent                        │
│                                         │
├─────────────────────────────────────────┤
│ Response                                │
│                                         │
│ # DBMS                                  │
│                                         │
│ Explanation...                          │
│                                         │
│ ## Interview Questions                  │
│ 1. ...                                   │
└─────────────────────────────────────────┘
```

------------------------------------------------------------------------

# 23. Frontend Components

## `ChatInput`

Responsibilities:

-   input text
-   submit button
-   loading state
-   prevent empty submissions

## `AgentActivity`

Responsibilities:

-   display agents selected/executed
-   display running/completed status
-   make the workflow visible

## `ResponsePanel`

Responsibilities:

-   render final Markdown
-   handle empty state
-   handle errors

## `App`

Responsibilities:

-   maintain application state
-   call backend
-   connect child components

------------------------------------------------------------------------

# 24. UI State

Recommended frontend state:

``` javascript
const [query, setQuery] = useState("");
const [loading, setLoading] = useState(false);
const [activity, setActivity] = useState([]);
const [response, setResponse] = useState("");
const [error, setError] = useState("");
```

------------------------------------------------------------------------

# 25. Example User Flows

## Flow A --- Study Only

User:

``` text
Explain virtual memory.
```

Expected:

``` text
Orchestrator
    ↓
Study Agent
    ↓
Response Agent
```

UI:

``` text
✓ Orchestrator
✓ Study Agent
✓ Response Agent
```

------------------------------------------------------------------------

## Flow B --- Quiz Only

User:

``` text
Give me interview questions about virtual memory.
```

Expected:

``` text
Orchestrator
    ↓
Quiz Agent
    ↓
Response Agent
```

------------------------------------------------------------------------

## Flow C --- Multi-Agent

User:

``` text
Explain virtual memory and give me interview questions.
```

Expected:

``` text
Orchestrator
     ↓
 ┌───┴────┐
 ▼        ▼
Study    Quiz
 └───┬────┘
     ▼
Response
```

------------------------------------------------------------------------

# 26. Unknown Query Behavior

If the user enters:

``` text
Hello
```

or:

``` text
Help me.
```

The MVP should default to the Study Agent or return a simple
clarification.

Recommended behavior:

``` text
No clear intent detected
        ↓
Study Agent
```

Later, an LLM router can make this more intelligent.

------------------------------------------------------------------------

# 27. Development Plan

# Day 1 --- Foundation

## Goal

Get Gemini working independently.

### Tasks

-   Create repository.
-   Create Python virtual environment.
-   Install dependencies.
-   Configure `.env`.
-   Create LLM service.
-   Send a simple Gemini request.
-   Verify response.

### Milestone

This must work before continuing:

``` text
Python → Gemini → Response
```

------------------------------------------------------------------------

# Day 2 --- Individual Agents

## Goal

Create specialized agents independently.

### Tasks

-   Create `study_agent.py`.
-   Create `quiz_agent.py`.
-   Give each agent a dedicated prompt.
-   Test each agent independently.
-   Keep prompts simple.

### Milestone

Both must work independently:

``` text
Study Agent → Explanation

Quiz Agent → 5 Questions
```

------------------------------------------------------------------------

# Day 3 --- Orchestration + LangGraph

## Goal

Build the actual multi-agent workflow.

### Tasks

-   Define graph state.
-   Implement orchestrator.
-   Implement conditional routing.
-   Add Study node.
-   Add Quiz node.
-   Add Response node.
-   Compile graph.
-   Test study-only flow.
-   Test quiz-only flow.
-   Test combined flow.

### Milestone

The graph works without a frontend.

``` text
query
 ↓
LangGraph
 ↓
final_response
```

------------------------------------------------------------------------

# Day 4 --- FastAPI + React

## Goal

Connect the AI workflow to a web application.

### Backend

-   Add `/api/chat`.
-   Add request schema.
-   Add response schema.
-   Add CORS.
-   Connect endpoint to graph.

### Frontend

-   Create React application.
-   Add Tailwind.
-   Build chat input.
-   Build activity panel.
-   Build response panel.
-   Connect API.

### Milestone

A user can enter a query in the browser and receive the graph-generated
answer.

------------------------------------------------------------------------

# Day 5 --- Testing + Polish

## Goal

Make the MVP reliable and presentable.

### Tasks

-   Test all routing scenarios.
-   Test invalid/empty requests.
-   Test missing API key.
-   Test API failures.
-   Improve prompts.
-   Improve UI.
-   Add loading state.
-   Add agent activity.
-   Update README.
-   Record a short demo.

### Final Milestone

A clean demo:

``` text
User Query
    ↓
Orchestrator
    ↓
Specialized Agents
    ↓
Response Agent
    ↓
Final Answer
```

------------------------------------------------------------------------

# 28. Testing Strategy

## Unit Tests

Test the orchestrator separately.

### Test 1

Input:

``` text
Explain DBMS.
```

Expected:

``` text
["study"]
```

### Test 2

Input:

``` text
Give DBMS interview questions.
```

Expected:

``` text
["quiz"]
```

### Test 3

Input:

``` text
Explain DBMS and give interview questions.
```

Expected:

``` text
["study", "quiz"]
```

------------------------------------------------------------------------

# 29. Agent Tests

Study Agent:

``` text
Input: Explain operating systems.
Expected: non-empty educational response.
```

Quiz Agent:

``` text
Input: Operating systems.
Expected: five questions.
```

Response Agent:

``` text
Input: study_result + quiz_result.
Expected: combined response.
```

------------------------------------------------------------------------

# 30. API Tests

Test:

``` text
POST /api/chat
```

with:

1.  valid query
2.  empty query
3.  very short query
4.  combined query
5.  missing API configuration
6.  simulated LLM failure

------------------------------------------------------------------------

# 31. Definition of Done

The project is complete when all of these are true:

-   [ ] Gemini API works.
-   [ ] LangChain model integration works.
-   [ ] Study Agent works independently.
-   [ ] Quiz Agent works independently.
-   [ ] Orchestrator routes requests.
-   [ ] LangGraph workflow executes.
-   [ ] Shared state is used.
-   [ ] Response Agent synthesizes results.
-   [ ] FastAPI exposes the workflow.
-   [ ] React calls the API.
-   [ ] Agent activity is visible.
-   [ ] Study-only request works.
-   [ ] Quiz-only request works.
-   [ ] Combined request works.
-   [ ] Basic error handling works.
-   [ ] Tests pass.
-   [ ] README explains how to run the project.

------------------------------------------------------------------------

# 32. What NOT to Do During MVP

Avoid these common mistakes.

## Do not start with an autonomous agent.

Start with:

``` text
Explicit graph
+
Explicit nodes
+
Explicit routing
```

Then learn autonomous behavior later.

## Do not use one giant prompt.

The point is to understand specialization.

Bad:

``` text
You are a chatbot that explains concepts,
creates quizzes, routes requests, and synthesizes answers.
```

Better:

``` text
Study Agent
Quiz Agent
Response Agent
```

## Do not add a database.

It provides little learning value for the first version.

## Do not add RAG.

RAG is useful, but it introduces another major concept.

Learn agents first.

## Do not over-engineer the frontend.

The UI exists to demonstrate the workflow.

------------------------------------------------------------------------

# 33. Recommended Learning Order

While implementing the project, learn each concept immediately before
using it.

``` text
1. LLM API
      ↓
2. Prompt
      ↓
3. LangChain
      ↓
4. Agent
      ↓
5. Shared State
      ↓
6. LangGraph Node
      ↓
7. Conditional Edge
      ↓
8. Orchestrator
      ↓
9. Multi-Agent Workflow
      ↓
10. FastAPI
      ↓
11. React Integration
```

Do not try to learn LangGraph, RAG, memory, tools, MCP, vector
databases, and autonomous agents simultaneously.

------------------------------------------------------------------------

# 34. Phase 2 --- After MVP

Once StudyBuddy v1 works, improve it incrementally.

## Phase 2.1 --- LLM Router

Replace rule-based routing:

``` text
if "explain"...
```

with an LLM-based structured decision.

Example:

``` json
{
  "agents": ["study", "quiz"]
}
```

This teaches intelligent orchestration.

------------------------------------------------------------------------

# 35. Phase 2.2 --- Agent Communication

Change the workflow to:

``` text
Study Agent
     ↓
Quiz Agent
     ↓
Response Agent
```

Pass the Study Agent's explanation into the Quiz Agent.

Now the Quiz Agent can generate questions specifically from what was
taught.

------------------------------------------------------------------------

# 36. Phase 2.3 --- Add Summary Agent

Architecture:

``` text
                 ┌── Study Agent
                 │
Orchestrator ────┼── Quiz Agent
                 │
                 └── Summary Agent
                         ↓
                  Response Agent
```

Only add this after the first workflow is stable.

------------------------------------------------------------------------

# 37. Phase 2.4 --- Tool-Using Agent

Introduce a simple tool.

For example:

``` text
Calculator
```

Then learn:

``` text
Agent
  ↓
Decides tool is needed
  ↓
Tool
  ↓
Result
  ↓
Agent
```

This is a natural transition from workflows to tool-using agents.

------------------------------------------------------------------------

# 38. Phase 2.5 --- RAG

Only after the above concepts are comfortable.

Example:

``` text
Student Question
       ↓
Retriever
       ↓
Relevant Study Material
       ↓
Study Agent
       ↓
Response
```

Then experiment with:

-   PDFs
-   embeddings
-   vector databases
-   document retrieval

------------------------------------------------------------------------

# 39. Phase 3 --- Campus Copilot

After StudyBuddy, the larger Campus Copilot project becomes much easier
to understand.

Potential agents:

``` text
Orchestrator
     │
     ├── Academic Agent
     ├── Attendance Agent
     ├── Career Agent
     ├── Event Agent
     ├── Study Planner
     └── Notification Agent
              │
              ▼
        Response Agent
```

At that point, you will already understand:

-   agents
-   orchestration
-   state
-   graph workflows
-   conditional routing
-   agent communication
-   LLM integration

Campus Copilot then becomes an **extension of concepts you already
understand**, rather than a giant experiment where everything is new.

------------------------------------------------------------------------

# 40. Suggested Git Commit Plan

Use commits to track learning milestones.

``` text
git commit -m "chore: initialize project"

git commit -m "feat: integrate gemini llm"

git commit -m "feat: add study agent"

git commit -m "feat: add quiz agent"

git commit -m "feat: add orchestrator"

git commit -m "feat: build langgraph workflow"

git commit -m "feat: add response agent"

git commit -m "feat: expose chat api"

git commit -m "feat: build react interface"

git commit -m "feat: display agent activity"

git commit -m "test: add workflow tests"

git commit -m "docs: add setup and architecture"
```

------------------------------------------------------------------------

# 41. Final Architecture to Remember

The most important mental model is:

``` text
              USER
                │
                ▼
             REQUEST
                │
                ▼
         ┌──────────────┐
         │ ORCHESTRATOR │
         └──────┬───────┘
                │
       ┌────────┴────────┐
       ▼                 ▼
 ┌───────────┐     ┌───────────┐
 │   STUDY   │     │   QUIZ    │
 │   AGENT   │     │   AGENT   │
 └─────┬─────┘     └─────┬─────┘
       │                  │
       └────────┬─────────┘
                ▼
       ┌────────────────┐
       │ RESPONSE AGENT │
       └───────┬────────┘
               │
               ▼
          FINAL ANSWER
```

The key idea is not simply:

> "I built a chatbot with four prompts."

The key idea is:

> **A user request is represented as state, an orchestrator determines
> the workflow, specialized agents perform focused tasks, and a
> synthesis step produces the final result.**

That is the foundation you should carry forward into larger Agentic AI
systems.
