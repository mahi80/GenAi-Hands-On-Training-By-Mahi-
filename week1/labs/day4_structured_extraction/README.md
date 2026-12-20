# Day 4 lab: Structured extraction

**Mission:** treat model output as untrusted. Parse it, validate it, or reject it.

Edit `starter.py`:

- `parse_extraction(raw)`: parse JSON into `TicketExtraction` (category, urgency, summary, confidence 0 to 1).
- Malformed JSON, missing fields or bad values raise `InvalidModelOutput`.

**Done when** `pytest -q tests/test_day4_extraction.py` passes.

**Stretch:** wrap it in a FastAPI `POST /triage` endpoint.
