# Day 5 lab: Resilient provider gateway

**Mission:** survive a flaky model provider without hammering it.

Edit `starter.py`:

- `call_with_retry(provider, prompt, max_attempts=3)`: retry `TransientProviderError` up to the cap, then re-raise.
- Never retry `PermanentProviderError`.
- `max_attempts` below 1 raises `ValueError`.

**Done when** `pytest -q tests/test_day5_gateway.py` passes (4 tests).

**Stretch:** add exponential backoff with jitter, a timeout, and token usage logging.
