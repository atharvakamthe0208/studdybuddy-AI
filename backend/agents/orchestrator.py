"""
Orchestrator — decides which specialist agents should run.

MVP implementation is deliberately deterministic (keyword rules), not
an LLM call. The goal at this stage is to understand routing before
introducing an LLM-based router (see SDD Phase 2.1).
"""

from graph.state import StudyBuddyState

STUDY_KEYWORDS = ["explain", "teach", "describe", "what is", "concept"]
QUIZ_KEYWORDS = ["question", "quiz", "interview", "viva"]


def route_query(query: str) -> list[str]:
    """Pure routing logic, kept separate from the node so it's easy to
    unit test without touching graph state."""
    normalized = query.lower()

    wants_study = any(word in normalized for word in STUDY_KEYWORDS)
    wants_quiz = any(word in normalized for word in QUIZ_KEYWORDS)

    selected = []
    if wants_study:
        selected.append("study")
    if wants_quiz:
        selected.append("quiz")

    # Unknown intent (e.g. "Hello") defaults to the Study Agent.
    if not selected:
        selected.append("study")

    return selected


def orchestrator_node(state: StudyBuddyState) -> dict:
    selected_agents = route_query(state["user_query"])

    return {
        "selected_agents": selected_agents,
        # "activity" uses an operator.add reducer (see graph/state.py) —
        # return only this node's new entry, not the accumulated list,
        # or it gets concatenated on top of itself.
        "activity": ["Orchestrator completed"],
    }
