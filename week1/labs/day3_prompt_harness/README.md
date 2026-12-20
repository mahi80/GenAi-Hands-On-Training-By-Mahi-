# Day 3 lab: Prompt harness with untrusted input

**Mission:** build a prompt that keeps user text as data, so it cannot take over your instructions.

Edit `starter.py`:

- `build_prompt(question)`: wrap the trimmed question in `<untrusted_request>` tags and tell the model to treat it as data.
- Blank questions raise `ValueError`.

**Done when** `pytest -q tests/test_day3_prompt.py` passes (2 tests).

**Remember:** tags reduce the risk; they are not a security boundary. Validate the output too (Day 4).

**Stretch:** version your prompt and add regression cases from `data/support_tickets.json`.
