# Week 3: Agents with LangGraph, MCP and A2A

**By Friday:** the Copilot resolves tickets with tools, pauses refunds for human approval, and hands billing work to a second agent.

| Day | Learn | Build | Break-it demo |
| --- | --- | --- | --- |
| 11 | From tool calling to LangGraph: state, nodes, edges, routing, checkpoints | Ticket-resolution graph with a PostgreSQL checkpointer | A tool loop that loses the thread with no state |
| 12 | Interrupts, approval gates, durable execution, per-node timeouts, idempotent tools | Refunds that pause for approval and resume after a restart | A retry that issues the same refund twice |
| 13 | MCP: tools, resources, prompts; stateless Streamable HTTP; authorization and least privilege | MCP server for orders and knowledge-base search, wired into the agent | An over-privileged tool returning another customer's order |
| 14 | A2A: Agent Cards, tasks, messages, artifacts; supervisor and handoff patterns | Copilot exposed as an A2A agent; a billing agent takes refund handoffs | Two agents passing one task back and forth without end |
| 15 | Agent failures and evals: loops, bad tool arguments, cost blowups, tracing | Step budget, traces and trajectory evals for the agent | The whole session is a failure clinic |

## MCP or A2A?

- **MCP** connects an agent to tools and data.
- **A2A** connects an agent to another agent.
- The Copilot uses both.

## Learning outcomes

- Model an agent as a state graph with checkpoints you can resume.
- Put a human approval gate in front of any step with side effects.
- Build and secure an MCP server with least-privilege tools.
- Hand work between agents over A2A, with a clear owner per task.
- Trace, budget and evaluate an agent's whole trajectory.

## Tools this week

- The agent platform (LangGraph + MCP) is the reference code.
- AgentCollab on Day 14 shows both agents working together.

## Friday

- **Scoreboard:** agent task success on 20 scripted tickets.
- **Stretch lab:** an interview coach agent that asks from the question bank and scores answers.
- **Quiz 3** and **interview round 3:** design a refund agent that cannot pay twice.
