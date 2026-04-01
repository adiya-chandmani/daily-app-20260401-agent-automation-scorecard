# Agent Automation Scorecard

A tiny Flask app built from the April 1, 2026 trend scan: **AI workflow automation / agent workflows embedded in everyday work**.

## Why this trend

Across Product Hunt, open-source GitHub results, workflow automation blogs, and community-style discovery pages, the strongest repeated signal was not "giant AGI platform" hype but **teams wanting practical agent workflows that fit inside existing systems**.

### Short-list from the trend scan

1. **AI workflow automation / agent workflows**
   - Sources: Product Hunt AI Agents + AI Workflow Automation pages, Gumloop workflow automation article, Sim/openfang/open-source agent tooling, related blog coverage.
   - Why trending now: repeated references to agents doing real work in existing tools, not just chat demos.
   - Engagement signal (approx): appeared across multiple recent sources within the last week, including launch/discovery pages and open-source repos.
2. **Open-source agent operating systems / frameworks**
   - Sources: GitHub/open-source results like openfang and sim.
   - Why not chosen: too big for a one-day build; trend is real, scope is not.
3. **AI content trend generators / viral-content helpers**
   - Sources: Product Hunt, TikTok-style trend snippets, creator tools.
   - Why not chosen: noisy, dependent on external platforms, and less defensible for a practical MVP.

### Filtering rationale

I filtered for trends that were:
- visible in **multiple source types**,
- recent (roughly within the last week),
- specific enough to inspire a product,
- and **small enough to build in one day**.

That ruled out giant frameworks and vague "AI everything" trends. The winner was a practical helper for scoping agent workflows.

## Chosen app

**Goal:** Help a team decide whether a workflow is a good AI automation MVP before they waste time building the wrong thing.

### Core features

1. Score a workflow for automation fit.
2. Generate a suggested handoff map across system → agent → human.
3. Produce safeguards and explicit scope cuts for a safe MVP.

### Scope cuts

- No live third-party auth or API execution.
- No background queues or multi-user accounts.
- No autonomous end-to-end action without human review.

## Tech choice

Fastest format for this run: **Flask web app**.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
flask --app app run
```

Then open <http://127.0.0.1:5000>.

## Test

```bash
source .venv/bin/activate
pytest
ruff check .
```

## Files

- `app.py` — Flask app and workflow scoring logic
- `templates/index.html` — UI
- `static/styles.css` — styles
- `tests/test_app.py` — minimal regression tests
