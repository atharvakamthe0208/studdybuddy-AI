"""
Shared state for the StudyBuddy AI LangGraph workflow.

This is the most important concept in the project: every node reads
from this state and writes back into it. Nothing is passed between
agents directly — it all flows through here.
"""

import operator
from typing import Annotated, List, Optional, TypedDict


class StudyBuddyState(TypedDict):
    # The raw request from the user.
    user_query: str

    # Which specialist agents the Orchestrator decided to run.
    # e.g. ["study"], ["quiz"], or ["study", "quiz"]
    selected_agents: List[str]

    # Output written by the Study Agent (if it ran).
    study_result: Optional[str]

    # Output written by the Quiz Agent (if it ran).
    quiz_result: Optional[str]

    # Output written by the Response Agent — the final answer.
    final_response: Optional[str]

    # A running log of which nodes have completed, in order.
    # Used to power the "agent activity" display in the UI.
    #
    # Annotated with operator.add (append/merge) because Study and Quiz
    # can run in the same step when both are selected — without a
    # reducer, LangGraph would reject two concurrent writes to the same
    # key ("Can receive only one value per step").
    activity: Annotated[List[str], operator.add]
