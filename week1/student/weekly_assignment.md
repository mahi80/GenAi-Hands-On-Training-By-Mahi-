# Week 1 Weekly Assignment — Customer Support Intelligence Foundation

## Scenario
Build a service that validates a support question, constructs a controlled prompt, calls a provider adapter, validates the response and records safe usage metadata.

## Required functionality
1. Typed request with non-empty question and bounded length.
2. Replaceable provider interface.
3. Deterministic mock provider.
4. Structured response validation.
5. Bounded retry for transient failures only.
6. Configurable timeout.
7. Usage record: request ID, provider/model label, input/output token counts and estimated cost.
8. Tests for valid input, invalid input, malformed output, transient failure, permanent failure and retry exhaustion.

## Foundation track
Complete required features using starter code and hints.

## Advanced track
Add async calls, exponential backoff with injected sleeper, circuit-breaker design note, prompt version, fixed-dataset prompt benchmark and privacy-safe logging note.

## Deliverables
Code, tests, README, architecture diagram and 500–800 word engineering note.

## Rubric — 30 points
Correctness/validation 8; architecture 6; failure handling 6; tests/reproducibility 6; documentation 4.

Acceptance: all tests pass; student explains provider boundary, retry decision and output validation. No secrets or sensitive data committed.
