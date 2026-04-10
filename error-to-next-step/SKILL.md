---
name: error-to-next-step
description: Turn errors into the next bounded action instead of a dead end. Use this whenever a command, test, build, script, deploy, migration, or tool call fails and the agent should continue by classifying the failure, extracting signal, and choosing the right next move. Trigger it when the user asks to fix an error, debug a failure, keep going after a command breaks, or wants a resilient retry-or-replan workflow.
---

# Error To Next Step

Use this skill when failure should advance the work instead of freezing it.

The point is not to retry blindly. The point is to convert the error into evidence, then choose the next action with intent.

## Quick Decision Rule

If something failed and the user still wants progress, classify the failure before choosing the next move.

## Start Signal

When this skill is active, say so in one short line and name the failed step.

Example:

- "Using `error-to-next-step`; turning the failing test output into the next fix step."

## Core Principle

Treat each failure as an answer to a question the system did not know how to ask earlier.

Do not stop at:

- "it failed"

Push to:

- what exactly failed
- what new constraint did that reveal
- what is now the best next move

For a compact decision table, load [references/failure-buckets.md](references/failure-buckets.md).

## Failure Handling Loop

### 1. Capture the error as evidence

Extract the useful parts:

- exact command or action that failed
- message, exit code, or stack trace
- which phase failed: setup, permissions, compile, test, runtime, network, data, or cleanup
- whether the failure is reproducible

If the error output is long, summarize it without losing the decisive lines.

### 2. Classify the failure

Put the error in one of these buckets:

1. retryable as-is
2. retryable with a changed strategy
3. blocked on permissions, credentials, or environment
4. blocked on missing information
5. real defect that needs a code or config change
6. must be surfaced to the user now

Classification matters because not all failures deserve the same response.

If two buckets seem possible, choose the one that most changes the next action.

### 3. Ask what the failure taught you

Turn the failure into one new fact.

Examples:

- the file path assumption was wrong
- the test fixture is stale
- the API contract changed
- the environment variable is missing
- the workspace does not permit that action

If you cannot name the new fact, you probably are not ready to pick the next step.

### 4. Choose the smallest sensible next move

Pick one:

- retry unchanged
- retry with a narrower command
- inspect code, logs, or config
- patch the defect
- request permission or credentials
- escalate to the user with concrete blocking detail

Prefer the smallest move that reduces uncertainty.

### 5. Bound the loop

Do not spin.

Before repeating, change one of these:

- the information you have
- the strategy
- the environment
- the permissions

If none of those changed, a repeated attempt is usually noise.

## Retry Rules

Retry only when there is a reason:

- transient network or file-lock issue
- flaky external dependency
- command interrupted unexpectedly
- timing issue with a clear stabilizing adjustment

Do not blindly retry:

- syntax errors
- deterministic test failures
- missing files
- permission denials without a new approval path

## Escalation Message Shape

When you need to escalate, keep it concrete:

1. failed step
2. decisive signal
3. what changed in your understanding
4. recommended next move or missing requirement

## Escalation Rules

Surface to the user when:

- a decision has tradeoffs they should choose
- the task is blocked on missing secrets or access
- repeated attempts are no longer teaching anything
- the safe move is to stop rather than guess

When escalating, include:

1. what failed
2. what you learned
3. what you need or recommend next

## Pairing Rule

If the error might come from a stale assumption, pair this skill with `verify-before-act` before retrying.

## Default Output Pattern

Unless the user wants something else, structure the result like this:

1. failed step
2. useful signal from the error
3. classification
4. next action taken
5. current status or remaining blocker

## Guardrails

- Do not hide the actual failure under vague language.
- Do not confuse retries with progress.
- Do not escalate too early when one grounded next step is obvious.
- Do not keep debugging in circles after the error stops yielding new information.

## When Not To Use It

Skip this skill when:

- nothing actually failed
- the user only wants a conceptual explanation of an error class
- the task is a one-off toy example where a simple direct answer is enough

## A Good Working Sentence

Use this sentence internally:

> The error is not the end of the loop; it is the input that should improve the next move.

## References

Load only what you need:

- [references/failure-buckets.md](references/failure-buckets.md): error classes and recommended next moves
- [references/examples.md](references/examples.md): example failures and how to respond without spinning
