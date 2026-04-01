from __future__ import annotations

from dataclasses import dataclass
from typing import List

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


@dataclass
class WorkflowAnalysis:
    score: int
    verdict: str
    reasons: List[str]
    steps: List[dict]
    safeguards: List[str]
    scope_cuts: List[str]


PRESETS = {
    "lead-qualifier": {
        "name": "Lead qualifier",
        "task": "Qualify inbound leads and draft a CRM-ready summary",
        "trigger": "new form submission",
        "frequency": "daily",
        "systems": "Website form, CRM, email",
        "risk": "medium",
        "goal": "Reduce manual triage for sales ops",
    },
    "support-triage": {
        "name": "Support triage",
        "task": "Categorize support tickets and propose replies for human approval",
        "trigger": "new ticket",
        "frequency": "hourly",
        "systems": "Help desk, knowledge base, Slack",
        "risk": "high",
        "goal": "Speed up first response time without auto-sending risky answers",
    },
    "content-repurpose": {
        "name": "Content repurpose",
        "task": "Turn webinar notes into blog, email, and social draft packets",
        "trigger": "manual upload",
        "frequency": "weekly",
        "systems": "Docs, CMS, social scheduler",
        "risk": "low",
        "goal": "Reuse existing content with less creator effort",
    },
}


def _normalize_list(raw: str) -> List[str]:
    return [item.strip() for item in raw.replace("\n", ",").split(",") if item.strip()]


def analyze_workflow(task: str, trigger: str, frequency: str, systems: str, risk: str, goal: str) -> WorkflowAnalysis:
    systems_list = _normalize_list(systems)
    score = 50
    reasons: List[str] = []

    if any(word in task.lower() for word in ["triage", "classify", "summar", "draft", "extract", "qualify"]):
        score += 15
        reasons.append("The task is structured enough for an agent to follow repeatable steps.")
    else:
        reasons.append("The task may need tighter SOPs before an agent can run it reliably.")

    if trigger.lower() in {"new ticket", "new form submission", "manual upload", "scheduled run", "new email"}:
        score += 10
        reasons.append("The workflow has a clear trigger, which makes automation easier to orchestrate.")
    else:
        reasons.append("A fuzzy trigger usually creates operational drift.")

    if frequency.lower() in {"hourly", "daily", "weekly"}:
        score += 10
        reasons.append("Recurring work is a good fit for automation because time savings compound.")
    else:
        reasons.append("Low-frequency work may not justify building a dedicated flow yet.")

    if 1 <= len(systems_list) <= 4:
        score += 10
        reasons.append("The integration surface is small enough for an MVP.")
    elif len(systems_list) > 4:
        score -= 10
        reasons.append("Too many systems for a one-day MVP; integration complexity will dominate.")
    else:
        reasons.append("Missing systems makes the workflow hard to operationalize.")

    risk = risk.lower()
    if risk == "low":
        score += 10
        reasons.append("Low-risk outputs are safer to automate quickly.")
    elif risk == "medium":
        reasons.append("Medium-risk outputs should use a human approval step.")
    else:
        score -= 15
        reasons.append("High-risk outputs need stronger safeguards and should avoid auto-send.")

    score = max(0, min(100, score))

    if score >= 75:
        verdict = "Strong MVP candidate"
    elif score >= 55:
        verdict = "Promising, but keep a human in the loop"
    else:
        verdict = "Too risky or vague for a fast MVP"

    steps = [
        {"owner": "System", "title": "Trigger fires", "detail": f"When '{trigger}' happens, start the workflow for: {task}."},
        {"owner": "Agent", "title": "Collect context", "detail": f"Pull inputs from {', '.join(systems_list) if systems_list else 'the selected tools'} and summarize against the goal: {goal}."},
        {"owner": "Agent", "title": "Produce draft output", "detail": "Create a structured draft, tags, and next-action recommendation instead of taking irreversible actions."},
        {"owner": "Human", "title": "Approve or edit", "detail": "Review the draft, especially if customer-facing, financial, or policy-sensitive."},
        {"owner": "System", "title": "Sync result", "detail": "Write the approved result back to the destination system and log outcome metrics."},
    ]

    safeguards = [
        "Require human approval before any external send or destructive action.",
        "Log the source inputs and generated output for auditability.",
        "Add confidence or risk labels so reviewers know where to pay attention.",
    ]
    if risk == "high":
        safeguards.append("Start in suggestion-only mode and block direct customer-facing sends.")
    if len(systems_list) > 4:
        safeguards.append("Cut integrations to the smallest viable path before implementation.")

    scope_cuts = [
        "No direct third-party auth or live API execution in the MVP.",
        "No background job queue or multi-user accounts yet.",
        "No autonomous end-to-end execution without review.",
    ]

    return WorkflowAnalysis(score=score, verdict=verdict, reasons=reasons, steps=steps, safeguards=safeguards, scope_cuts=scope_cuts)


@app.get("/")
def index():
    return render_template("index.html", presets=PRESETS)


@app.post("/analyze")
def analyze():
    payload = request.get_json(silent=True) or request.form
    analysis = analyze_workflow(
        task=payload.get("task", ""),
        trigger=payload.get("trigger", ""),
        frequency=payload.get("frequency", ""),
        systems=payload.get("systems", ""),
        risk=payload.get("risk", "medium"),
        goal=payload.get("goal", ""),
    )
    result = {
        "score": analysis.score,
        "verdict": analysis.verdict,
        "reasons": analysis.reasons,
        "steps": analysis.steps,
        "safeguards": analysis.safeguards,
        "scopeCuts": analysis.scope_cuts,
    }
    if request.is_json:
        return jsonify(result)
    return result


if __name__ == "__main__":
    app.run(debug=True)
