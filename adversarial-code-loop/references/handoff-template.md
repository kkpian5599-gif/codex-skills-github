# Handoff Template

Use a short final report. Prefer this shape:

1. outcome
2. key change
3. what the critic pass found
4. what was verified
5. residual risk

Example:

- Outcome: added the retry guard and fixed duplicate writes.
- Critic pass: found idempotency risk on repeated requests and a missing null-path test.
- Verified: ran `pytest tests/foo/test_bar.py` and exercised the duplicate-request case.
- Residual risk: integration with the external API was not exercised end-to-end.
