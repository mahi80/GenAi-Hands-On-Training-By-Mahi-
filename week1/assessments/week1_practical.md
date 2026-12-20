# Week 1 Practical Assessment

**Duration:** 60 minutes. **Scenario:** extract a structured support-ticket record.

Tasks:
1. Validate incoming request.
2. Use injected provider interface.
3. Parse and validate structured JSON.
4. Retry transient failure with bounded attempts.
5. Do not retry malformed input or permanent provider errors.
6. Return safe usage metadata.

Instructor test cases: empty question, normal question, malformed JSON, missing category, timeout, rate limit then success, authentication failure, retry exhaustion.

Scoring /20: validation 4; provider boundary 3; failure classification 4; bounded retries 3; tests 4; explanation 2. Pass 14/20 with no critical security failure.
