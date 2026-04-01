from app import app, analyze_workflow


def test_analyze_workflow_high_signal_case():
    analysis = analyze_workflow(
        task="Qualify inbound leads and draft a CRM summary",
        trigger="new form submission",
        frequency="daily",
        systems="Website form, CRM, email",
        risk="medium",
        goal="Reduce manual sales triage",
    )

    assert analysis.score >= 75
    assert analysis.verdict == "Strong MVP candidate"
    assert len(analysis.steps) == 5
    assert any("human approval" in item.lower() for item in analysis.safeguards)


def test_analyze_endpoint_returns_json():
    client = app.test_client()
    response = client.post(
        "/analyze",
        json={
            "task": "Categorize support tickets and propose replies",
            "trigger": "new ticket",
            "frequency": "hourly",
            "systems": "Help desk, Slack, knowledge base",
            "risk": "high",
            "goal": "Improve first response time",
        },
    )

    assert response.status_code == 200
    payload = response.get_json()
    assert payload["verdict"] in {
        "Strong MVP candidate",
        "Promising, but keep a human in the loop",
        "Too risky or vague for a fast MVP",
    }
    assert len(payload["scopeCuts"]) == 3
