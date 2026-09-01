"""
StudyBuddy AI LangGraph workflow.

             START
               |
               v
          Orchestrator
               |
      +------------------+
      |                  |
      v                  v
  Study Agent        Quiz Agent      (either or both, based on routing)
      |                  |
      +--------+---------+
               |
               v
        Response Agent
               |
               v
              END

Study and Quiz are independent branches — neither needs the other's
output — so LangGraph can schedule both when they're both selected.
"""

from langgraph.graph import END, START, StateGraph

from agents.orchestrator import orchestrator_node
from agents.quiz_agent import quiz_node
from agents.response_agent import response_node
from agents.study_agent import study_node
from graph.state import StudyBuddyState


def _route_after_orchestrator(state: StudyBuddyState) -> list[str]:
    """Conditional edge: fan out to whichever specialist agents the
    Orchestrator selected."""
    return state["selected_agents"]


def build_graph():
    graph = StateGraph(StudyBuddyState)

    graph.add_node("orchestrator", orchestrator_node)
    graph.add_node("study", study_node)
    graph.add_node("quiz", quiz_node)
    graph.add_node("response", response_node)

    graph.add_edge(START, "orchestrator")

    graph.add_conditional_edges(
        "orchestrator",
        _route_after_orchestrator,
        {
            "study": "study",
            "quiz": "quiz",
        },
    )

    # Both branches funnel into the Response Agent. LangGraph waits for
    # every incoming edge before running a node, so if both "study" and
    # "quiz" were selected, "response" only runs once both are done.
    graph.add_edge("study", "response")
    graph.add_edge("quiz", "response")

    graph.add_edge("response", END)

    return graph.compile()


# Compiled once at import time and reused across requests.
studybuddy_graph = build_graph()


def run_workflow(user_query: str) -> StudyBuddyState:
    initial_state: StudyBuddyState = {
        "user_query": user_query,
        "selected_agents": [],
        "study_result": None,
        "quiz_result": None,
        "final_response": None,
        "activity": [],
    }

    return studybuddy_graph.invoke(initial_state)
