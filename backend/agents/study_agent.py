"""
Study Agent — explains academic concepts clearly.
"""

from graph.state import StudyBuddyState
from services.llm import call_llm

SYSTEM_PROMPT = """You are the Study Agent in a multi-agent student learning system.

Your responsibility is to explain academic concepts clearly and accurately.

Rules:
- Use simple language.
- Explain the core definition first.
- Break complex ideas into sections.
- Use examples when useful.
- Focus on teaching rather than generating interview questions.
- Do not mention internal agents or orchestration.
"""


def run_study_agent(query: str) -> str:
    return call_llm(SYSTEM_PROMPT, query)


def study_node(state: StudyBuddyState) -> dict:
    result = run_study_agent(state["user_query"])

    return {
        "study_result": result,
        # See graph/state.py — "activity" has an operator.add reducer,
        # so only the new increment is returned here.
        "activity": ["Study Agent completed"],
    }
