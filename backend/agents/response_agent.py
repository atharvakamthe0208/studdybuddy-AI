"""
Response Agent — combines outputs from the specialist agents into one
final, well-formatted answer.

Runs even when only one specialist agent executed, so the final
response always goes through a single consistent formatting pass.
"""

from graph.state import StudyBuddyState
from services.llm import call_llm

SYSTEM_PROMPT = """You are the Response Agent.

Combine the available specialist outputs into one useful response.

Rules:
- Preserve important information.
- Remove unnecessary repetition.
- Use clear Markdown formatting.
- If a study explanation exists, present it first.
- If quiz questions exist, present them after the explanation.
- Do not mention internal implementation details.
"""


def _build_user_input(study_result: str | None, quiz_result: str | None) -> str:
    parts = []
    if study_result:
        parts.append(f"Study Result:\n{study_result}")
    if quiz_result:
        parts.append(f"Quiz Result:\n{quiz_result}")
    return "\n\n".join(parts)


def run_response_agent(study_result: str | None, quiz_result: str | None) -> str:
    combined_input = _build_user_input(study_result, quiz_result)
    return call_llm(SYSTEM_PROMPT, combined_input)


def response_node(state: StudyBuddyState) -> dict:
    result = run_response_agent(
        state.get("study_result"),
        state.get("quiz_result"),
    )

    return {
        "final_response": result,
        # See graph/state.py — "activity" has an operator.add reducer,
        # so only the new increment is returned here.
        "activity": ["Response Agent completed"],
    }
