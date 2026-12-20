# Week 1 Instructor Delivery Guide

## Common teaching principles
- Start with a business workflow, not a framework.
- Separate deterministic application code from probabilistic model behaviour.
- Treat model output as untrusted input.
- Demonstrate failure paths every day.
- Ask learners to explain why each validation and test exists.

## Day 1 — GenAI foundations and application lifecycle
**Objectives:** distinguish AI/ML/DL/GenAI/LLMs; explain tokens, context windows and inference; trace a request lifecycle.

**3-hour plan:** 0:00 terminology; 0:30 transformer intuition, tokens and context; 1:00 architecture walkthrough and live demo; 2:00 Lab 1; 2:45 exit ticket.

**Instructor explanation:** An LLM generates likely continuations from input and learned parameters. Fluency is not proof of truth. A context window is a finite working token budget, not durable memory. Show the lifecycle: user input → validation → prompt/context assembly → model inference → output validation → business rules → response and safe telemetry.

**Demo:** compare two prompts; show an over-budget request; show a plausible unsupported answer; discuss grounding and validation.

**Foundation task:** complete the supplied token-budget estimator. **Advanced task:** discuss tokenizer adapters, context budgeting, latency and cost.

## Day 2 — Python engineering refresh
**Objectives:** environments, dependencies, modules, type hints, Pydantic, exceptions, sync versus async I/O.

**3-hour plan:** project setup; type contracts; Pydantic runtime validation; live coding; Lab 2; review.

**Instructor explanation:** Type hints communicate intent; runtime validation checks actual values. Async is useful for waiting on network I/O, not an automatic speed-up for CPU-bound work. Prefer narrow exceptions and injectable dependencies.

**Demo:** invalid input; Pydantic validation error; async call; provider interface with a fake implementation.

**Foundation:** add fields to supplied models. **Advanced:** dependency injection and test doubles.

## Day 3 — Prompt engineering and model behaviour
**Objectives:** message roles, instruction structure, few-shot examples, sampling concepts, hallucination and prompt injection awareness.

**3-hour plan:** prompt anatomy; temperature and constraints; live prompt experiments; Lab 3; review.

**Instructor explanation:** A prompt is part of the application interface. Version it and test it on representative cases. Lower temperature does not guarantee factual correctness. Few-shot examples teach patterns but can introduce bias. Mark user-supplied content as untrusted; prompt wording is not a security boundary.

**Demo:** vague versus explicit prompt; positive/negative examples; malicious text inside quoted user content; evaluate against a rubric.

**Foundation:** use supplied prompt template. **Advanced:** add prompt versions and regression examples.

## Day 4 — APIs and structured outputs
**Objectives:** request/response lifecycle, JSON Schema, Pydantic validation, streaming trade-offs, tool calling concepts and provider boundaries.

**3-hour plan:** API lifecycle; structured outputs; live extraction service; Lab 4; review.

**Instructor explanation:** JSON-looking text is not necessarily valid JSON. Parse and validate it. A tool call is a proposal; the application must validate arguments, authorize the action and execute it. Streaming improves perceived responsiveness but complicates validation and cancellation.

**Demo:** valid JSON, malformed JSON, missing field, invalid confidence, unauthorized tool proposal.

**Foundation:** validate supplied JSON. **Advanced:** discuss idempotency and authorization.

## Day 5 — Reliability, providers, retries and cost
**Objectives:** provider-neutral interfaces, bounded retries, timeouts, failure classification and usage accounting.

**3-hour plan:** provider abstraction; timeout/retry/rate-limit concepts; live gateway; Lab 5; weekly assessment.

**Instructor explanation:** Retry only errors likely to recover. Cap attempts and use backoff. Do not blindly retry non-idempotent side effects. Timeouts bound resource consumption. Track usage and make cost assumptions explicit.

**Demo:** transient failure then success; permanent failure without retry; retry exhaustion; provider swap; usage metadata.

**Foundation:** implement bounded retry. **Advanced:** circuit-breaker design, per-tenant quotas and structured telemetry.

## Exit-ticket questions
1. Why is model output untrusted input?
2. Tokens versus words?
3. Context window versus persistent memory?
4. Why validate structured output?
5. When is async useful?
6. Which failures should be retried?
7. Why isolate provider SDKs?
8. What should logs avoid recording?

## Instructor acceptance checklist
All labs run from a clean environment; tests pass; each day includes a failure-path demo; learners explain key boundaries; only synthetic data is used.
