# Week 1: Reliable LLM applications

**By Friday:** the Copilot sorts support tickets through a `/triage` endpoint that returns validated JSON and survives provider failures.

| Day | Learn | Build | Break-it demo |
| --- | --- | --- | --- |
| 1 | Tokens, context windows, the request lifecycle, cost | Token budget estimator; first pull request through the auto-grader | An over-budget prompt; a fluent answer with no support |
| 2 | Type hints, Pydantic, async I/O, dependency injection | Typed ticket models and a fake provider for tests | Invalid input passing through untyped code |
| 3 | Prompts as code: roles, few-shot examples, versioning, prompt injection | Prompt harness with regression cases | A ticket whose text hijacks the prompt |
| 4 | JSON Schema, output validation, tool-call proposals, FastAPI | `/triage` endpoint that returns validated JSON | JSON-looking text that fails to parse |
| 5 | Provider abstraction, timeouts, bounded retries, usage accounting | Resilient gateway; swap providers without touching callers | A retry storm on a permanent error |

## Learning outcomes

- Explain why model output is untrusted input, and validate it.
- Keep deterministic code separate from probabilistic model behaviour.
- Version prompts and test them against regression cases.
- Retry only failures that can recover, with caps, backoff and timeouts.
- Track tokens and cost per request.

## Tools this week

- SmartIDE set up on Day 1.
- Every model call goes through the LLM gateway.
- CodeRepoAnalyzer maps the starter repository on Monday.

## Friday

- **Demo:** the triage service, live.
- **Scoreboard:** Day 3 injection challenge, where learners attack each other's prompts.
- **Quiz 1** and **interview round 1** on LLM fundamentals.

## Exit questions

1. Why is model output untrusted input?
2. Tokens versus words?
3. Context window versus persistent memory?
4. Why validate structured output?
5. When is async useful?
6. Which failures should be retried?
7. Why isolate provider SDKs?
8. What should logs never record?
