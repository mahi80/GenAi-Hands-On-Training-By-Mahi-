# Day 1 lab: Token budget estimator

**Mission:** decide whether a prompt fits a model's context window before you send it.

Edit `starter.py`:

- `estimate_tokens(text)`: about 4 characters per token, rounded up. Empty text is 0. Non-strings raise `TypeError`.
- `calculate_budget(text, context_limit, reserved_output_tokens)`: returns a `BudgetResult`. The prompt fits only if input tokens plus reserved output tokens stay within the limit. A non-positive limit or a negative reservation raises `ValueError`.

**Done when** `pytest -q tests/test_day1_budget.py` passes (4 tests).

**Stretch:** swap the 4-characters rule for a real tokenizer behind the same function.
