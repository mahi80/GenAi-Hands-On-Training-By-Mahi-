# Curriculum: 4 weeks, 20 sessions

You build one **Support Copilot** for a fictional company and grow it every week. Each week ends with a Friday demo, a quiz and an interview round.

| Week | Theme | By Friday the Copilot can | Friday milestone |
| --- | --- | --- | --- |
| [1](week-1-reliable-llm-apps.md) | Reliable LLM applications | Sort tickets, return validated JSON, survive provider failures | Triage service demo |
| [2](week-2-rag-and-graphrag.md) | RAG and knowledge graphs | Answer from the knowledge base and cite its sources | RAG eval leaderboard |
| [3](week-3-agents-langgraph-mcp-a2a.md) | Agents: LangGraph, MCP, A2A | Resolve tickets with tools, pause refunds for approval, hand off to a second agent | Agent failure clinic |
| [4](week-4-security-cicd-aws-azure.md) | Security, CI/CD, AWS, Azure | Pass security and eval gates and deploy to two clouds from one pipeline | Demo Day and mock interviews |

Also in this folder:

- [How each session runs](session-format.md)
- [Capstone and Demo Day](capstone.md)
- [Assessment and grading](assessment.md)
- [Interview support track](interview-support.md)
- [Prerequisites and setup](prerequisites.md)

## Format

| | |
| --- | --- |
| Length | 4 weeks, 5 sessions a week, 3 hours each (60 live hours) |
| Self-paced work | 1 to 2 hours a day |
| Audience | Students and working professionals with basic Python |
| Tracks | Foundation and advanced tasks in every lab, same outcomes |
| Data | Synthetic only. Never real personal, financial or company data |

## Stack

| Layer | What you use | From |
| --- | --- | --- |
| Language and API | Python 3.11+, Pydantic, FastAPI, pytest | Week 1 |
| Models | Any provider behind one interface, through the classroom LLM gateway | Week 1 |
| Source control | Git, GitHub pull requests, GitHub Actions | Day 1 |
| Data | PostgreSQL with pgvector; a knowledge graph in GraphBuilder | Week 2 |
| Agents | LangGraph 1.x: state graphs, checkpoints, interrupts | Week 3 |
| Tool protocol | MCP (revision 2026-07-28): stateless, Streamable HTTP | Week 3 |
| Agent protocol | A2A 1.0: Agent Cards, tasks, messages, artifacts | Week 3 |
| Delivery | Docker, GitHub Actions, GHCR, OIDC sign-in to the clouds | Week 4 |
| AWS | Amazon Bedrock, ECS Express Mode, Secrets Manager, CloudWatch | Week 4 |
| Azure | Azure OpenAI, Azure Container Apps, Key Vault, Application Insights | Week 4 |
| Observability | OpenTelemetry traces, structured logs, cost per request | Week 3 onward |

## Classroom tools

| Tool | Role |
| --- | --- |
| SmartIDE | Daily environment: plan, code, review diffs, run tests |
| LLM gateway | One endpoint for every model, with a daily token quota per learner |
| CodeRepoAnalyzer | Every Monday: map the week's starter code and its blast radius |
| GraphBuilder | GraphRAG lab (Day 9) |
| Agent platform (LangGraph + MCP) | Reference implementation for Week 3 |
| AgentCollab | Multi-agent lab (Day 14) |
