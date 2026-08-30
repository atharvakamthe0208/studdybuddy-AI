from agents.orchestrator import route_query


def test_study_only():
    assert route_query("Explain DBMS.") == ["study"]


def test_quiz_only():
    assert route_query("Give DBMS interview questions.") == ["quiz"]


def test_combined():
    assert route_query("Explain DBMS and give interview questions.") == [
        "study",
        "quiz",
    ]


def test_unknown_intent_defaults_to_study():
    assert route_query("Hello") == ["study"]
    assert route_query("Help me.") == ["study"]
