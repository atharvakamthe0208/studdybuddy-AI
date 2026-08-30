import pytest
from fastapi.testclient import TestClient

import main
from services.llm import LLMConfigurationError, LLMRequestError


@pytest.fixture
def client():
    return TestClient(main.app)


def _fake_state(selected_agents, activity, final_response):
    return {
        "user_query": "irrelevant",
        "selected_agents": selected_agents,
        "study_result": None,
        "quiz_result": None,
        "final_response": final_response,
        "activity": activity,
    }


def test_valid_query(client, monkeypatch):
    monkeypatch.setattr(
        main,
        "run_workflow",
        lambda query: _fake_state(
            ["study"],
            ["Orchestrator completed", "Study Agent completed", "Response Agent completed"],
            "# DBMS Normalization\n...",
        ),
    )

    response = client.post("/api/chat", json={"query": "Explain DBMS normalization."})

    assert response.status_code == 200
    body = response.json()
    assert body["success"] is True
    assert body["selected_agents"] == ["study"]
    assert "DBMS" in body["response"]


def test_empty_query(client):
    response = client.post("/api/chat", json={"query": ""})

    assert response.status_code == 400
    assert response.json()["success"] is False


def test_very_short_query(client, monkeypatch):
    # A short query like "Hi" should still make it through the graph —
    # the orchestrator defaults to the Study Agent for unclear intent.
    monkeypatch.setattr(
        main,
        "run_workflow",
        lambda query: _fake_state(
            ["study"],
            ["Orchestrator completed", "Study Agent completed", "Response Agent completed"],
            "How can I help you study today?",
        ),
    )

    response = client.post("/api/chat", json={"query": "Hi"})

    assert response.status_code == 200
    assert response.json()["success"] is True


def test_combined_query(client, monkeypatch):
    monkeypatch.setattr(
        main,
        "run_workflow",
        lambda query: _fake_state(
            ["study", "quiz"],
            [
                "Orchestrator completed",
                "Study Agent completed",
                "Quiz Agent completed",
                "Response Agent completed",
            ],
            "# DBMS\n\n## Explanation\n...\n\n## Interview Questions\n1. ...",
        ),
    )

    response = client.post(
        "/api/chat",
        json={"query": "Explain DBMS normalization and give me interview questions."},
    )

    body = response.json()
    assert response.status_code == 200
    assert body["selected_agents"] == ["study", "quiz"]
    assert "Interview Questions" in body["response"]


def test_missing_api_configuration(client, monkeypatch):
    def raise_config_error(query):
        raise LLMConfigurationError("GOOGLE_API_KEY is not set.")

    monkeypatch.setattr(main, "run_workflow", raise_config_error)

    response = client.post("/api/chat", json={"query": "Explain DBMS."})

    assert response.status_code == 500
    assert response.json()["success"] is False


def test_simulated_llm_failure(client, monkeypatch):
    def raise_request_error(query):
        raise LLMRequestError("Gemini request failed: timeout")

    monkeypatch.setattr(main, "run_workflow", raise_request_error)

    response = client.post("/api/chat", json={"query": "Explain DBMS."})

    assert response.status_code == 502
    assert response.json()["success"] is False
