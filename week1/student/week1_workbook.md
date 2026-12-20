# Student Workbook — Week 1

## Learning contract
Build a small, testable LLM application foundation. Explain invalid input, malformed output, provider failure and resource limits—not only the happy path.

### Day 1 — Foundations
Answer: What is an LLM versus a search engine? Why are tokens not words? What does a context window limit? Why can fluent output be incorrect? Draw the request lifecycle.
Lab: `labs/day1_token_budget/`. Deliverable: estimator and tests.

### Day 2 — Python
Answer: Why use a virtual environment? Pydantic versus type hints? Why avoid broad exception handling? What does `await` do? Why inject a provider?
Lab: `labs/day2_typed_models/`. Deliverable: validated models and tests.

### Day 3 — Prompting
Answer: What makes an instruction testable? What are few-shot examples for? Why doesn't low temperature guarantee truth? How should quoted text be treated? Define a prompt rubric.
Lab: `labs/day3_prompt_harness/`. Deliverable: prompt variants and experiment report.

### Day 4 — Structured output
Answer: Why is JSON parsing insufficient? What if a required field is missing? Tool proposal versus execution? Streaming trade-offs? Where does authorization belong?
Lab: `labs/day4_structured_extraction/`. Deliverable: extraction service and tests.

### Day 5 — Reliability
Answer: Which failures are transient? Why bounded retries? Why timeouts? Why isolate provider SDKs? Which usage metrics matter?
Lab: `labs/day5_resilient_gateway/`. Deliverable: resilient gateway and weekly assessment.

## Submission format
Source code, tests and output, README with setup/run commands, architecture/sequence diagram, short design explanation and known limitations. Never submit API keys, patient records, personal data or confidential company data.
