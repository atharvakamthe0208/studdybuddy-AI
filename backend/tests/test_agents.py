"""
These tests mock the LLM call so they run without a real Gemini API key
and without hitting the network. That keeps the suite fast and
deterministic — it's testing the agents' plumbing, not Gemini itself.
"""

import agents.quiz_agent as quiz_agent
import agents.response_agent as response_agent
import agents.study_agent as study_agent


def test_study_agent_returns_non_empty_explanation(monkeypatch):
    monkeypatch.setattr(
        study_agent, "call_llm", lambda system_prompt, query: "## Definition\n..."
    )

    result = study_agent.run_study_agent("Explain operating systems.")

    assert result
    assert isinstance(result, str)


def test_quiz_agent_returns_five_questions(monkeypatch):
    fake_questions = "\n".join(f"{i}. Question {i}?" for i in range(1, 6))
    monkeypatch.setattr(
        quiz_agent, "call_llm", lambda system_prompt, query: fake_questions
    )

    result = quiz_agent.run_quiz_agent("Operating systems.")

    assert result.count("?") == 5


def test_response_agent_combines_study_and_quiz(monkeypatch):
    captured = {}

    def fake_call_llm(system_prompt, user_input):
        captured["user_input"] = user_input
        return "# Combined Response"

    monkeypatch.setattr(response_agent, "call_llm", fake_call_llm)

    result = response_agent.run_response_agent(
        study_result="DBMS is...",
        quiz_result="1. What is DBMS?",
    )

    assert result == "# Combined Response"
    assert "Study Result" in captured["user_input"]
    assert "Quiz Result" in captured["user_input"]
