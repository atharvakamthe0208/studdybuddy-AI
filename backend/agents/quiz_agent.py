"""
Quiz Agent — generates interview, viva, or quiz questions.
"""

from graph.state import StudyBuddyState
from services.llm import call_llm

SYSTEM_PROMPT = """You are the Quiz Agent in a multi-agent student learning system.

Your responsibility is to create useful questions for student preparation.

Rules:
- Generate exactly 5 questions.
- Match the questions to the requested topic.
- Prefer conceptual and interview-style questions.
- Do not provide a long concept explanation unless necessary.
- Do not mention internal agents or orchestration.
"""


def run_quiz_agent(query: str) -> str:
    return call_llm(SYSTEM_PROMPT, query)


def quiz_node(state: StudyBuddyState) -> dict:
    result = run_quiz_agent(state["user_query"])

    return {
        "quiz_result": result,
        # See graph/state.py — "activity" has an operator.add reducer,
        # so only the new increment is returned here.
        "activity": ["Quiz Agent completed"],
    }
