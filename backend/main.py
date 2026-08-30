from dotenv import load_dotenv

# Must run before importing anything that reads GOOGLE_API_KEY at call time.
load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from graph.workflow import run_workflow
from models.schemas import ChatRequest, ChatResponse
from services.llm import LLMConfigurationError, LLMRequestError

app = FastAPI(title="StudyBuddy AI", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/api/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    query = request.query.strip()

    if not query:
        return JSONResponse(
            status_code=400,
            content={"success": False, "error": "Query must not be empty."},
        )

    try:
        final_state = run_workflow(query)
    except LLMConfigurationError as exc:
        return JSONResponse(
            status_code=500,
            content={"success": False, "error": str(exc)},
        )
    except LLMRequestError as exc:
        return JSONResponse(
            status_code=502,
            content={"success": False, "error": str(exc)},
        )
    except Exception:  # noqa: BLE001 - never leak internals to the client
        return JSONResponse(
            status_code=500,
            content={"success": False, "error": "Graph execution failed."},
        )

    return ChatResponse(
        success=True,
        query=query,
        selected_agents=final_state["selected_agents"],
        activity=final_state["activity"],
        response=final_state["final_response"] or "",
    )
