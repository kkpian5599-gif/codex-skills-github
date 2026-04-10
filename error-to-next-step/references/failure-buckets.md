# Failure Buckets

Use this table to classify the failure before choosing the next move.

## 1. Retryable as-is

Use when:

- a transient network hiccup interrupted the command
- a temporary file lock or timeout occurred

Next move:

- rerun once
- note why a retry is justified

## 2. Retryable with a changed strategy

Use when:

- the command was too broad
- timing or ordering was wrong
- a smaller scoped retry can teach more

Next move:

- narrow the command
- reload inputs
- change the sequence or flags

## 3. Blocked on permissions, credentials, or environment

Use when:

- access is denied
- a secret, token, or approval is missing
- the runtime tool is unavailable

Next move:

- state the blocker clearly
- request the missing capability or switch to a safe fallback

## 4. Blocked on missing information

Use when:

- the exact path, name, or target is unclear
- the failure message points to a missing fact rather than a bad action

Next move:

- gather the missing fact before retrying

## 5. Real defect

Use when:

- the failure is deterministic
- code, config, data, or schema is wrong

Next move:

- patch the issue
- rerun the narrowest useful check

## 6. Must escalate now

Use when:

- the user must choose between tradeoffs
- the next step would be unsafe guesswork
- retries are no longer generating new information

Next move:

- summarize the failure, the learned constraint, and the requested decision
