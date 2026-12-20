# Day 2 lab: Typed request and response models

**Mission:** reject bad input at the edge of your service, before any model sees it.

Edit `starter.py` with Pydantic v2:

- `SupportRequest.question`: 1 to 2,000 characters, trimmed, blank rejected.
- `SupportResponse`: `answer` and `category` required, `confidence` between 0 and 1.

**Done when** `pytest -q tests/test_day2_models.py` passes (4 tests).

**Stretch:** add a provider interface and a fake provider so tests never call a real model.
