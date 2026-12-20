# Capstone and Demo Day

The capstone is the Copilot itself. By Day 20 it must pass eight checks, six of them verified by the pipeline.

| # | Requirement | Checked by |
| --- | --- | --- |
| 1 | `/triage` returns validated JSON for every ticket in the test set | Pipeline |
| 2 | `/answer` cites its sources and refuses without evidence | Pipeline |
| 3 | A LangGraph agent uses at least two MCP tools | Pipeline |
| 4 | Refunds stop at a human approval gate | Pipeline |
| 5 | One A2A handoff to a second agent completes | Pipeline |
| 6 | Security tests pass, including indirect prompt injection | Pipeline |
| 7 | Live on AWS or Azure, deployed by GitHub Actions; both clouds for distinction | Instructor |
| 8 | README with an architecture diagram and a 2-minute demo video | Instructor |

Demo Day gives each learner 8 minutes to demo and 4 minutes of questions.

Working professionals may swap the support domain for their own (banking, healthcare, manufacturing), on synthetic data only.
