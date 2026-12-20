# Production-Grade GenAI Engineering Academy — Week 1
**By Mahi | Python-first | Mixed audience | Instructor-led + self-paced**

## Week 1 outcome
Build the foundations of a reliable LLM application: Python contracts, model concepts, prompt construction, structured output validation, provider abstraction, bounded retries and tests.

## Delivery
- Five sessions × 3 hours (15 instructor-led hours)
- Recommended independent work: 1–2 hours/day
- Foundation and advanced tracks share the same outcomes, with tiered tasks.
- Python 3.11+; no paid LLM API required for core labs.

## Setup
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -U pip
pip install -e ".[dev]"
pytest -q                       # your starter code: fails until you solve the labs
LAB_TARGET=solution pytest -q   # reference solutions: all pass
```

## Daily session pattern
30 min concepts → 30 min architecture → 60 min live coding → 45 min guided lab → 15 min review.

## Package map
- `instructor/` teaching scripts, slide outlines, demo checklist
- `student/` workbook and weekly assignment
- `labs/` five starter labs and reference solutions
- `tests/` automated tests
- `assessments/` quiz and practical assessment
- `data/` synthetic practice data

## Week 1 assessment
Labs 40%, weekly assignment 30%, quiz 10%, practical review 20%. Suggested pass: 70%, all required tests passing, and successful explanation of the design.

## Important
This is a teaching reference package, not a production deployment. No real patient, financial, personal or confidential enterprise data should be used. Never commit API keys or secrets.

## SmartIDE classroom environment

The academy uses [SmartIDE](https://github.com/mahi80/smartIDE) as its primary AI-assisted development environment. Students practise design, planning, coding, diff review, terminal workflows, isolated QA, Git and MCP-enabled integrations in one workspace. 

## Course overview video

The overview video plays at the top of the [main README](../README.md).
