# Attack Checklist

Use this checklist to stress the first draft. Do not mechanically apply every item. Pick the ones that fit the task.

## Correctness

- Does the implementation satisfy the stated behavior, not just the most obvious path?
- Are there off-by-one, ordering, or state-reset errors?
- Does renamed or moved code still wire into callers correctly?

## Inputs and Data Shape

- What happens with empty, null, malformed, or missing input?
- Are defaults applied correctly?
- Are schema or field-name assumptions actually true?

## Integration Risk

- Does the code call the right API with the right argument order?
- Did any path change without updating tests, docs, or callers?
- Are error messages and status codes still sensible?

## State and Concurrency

- Can repeated execution create duplicate side effects?
- Is retry behavior safe?
- Can two operations interleave badly?

## Security and Permissions

- Are trust boundaries respected?
- Could the change widen access unintentionally?
- Is user-controlled input handled safely?

## Performance

- Did the change add extra loops, queries, allocations, or network round trips?
- Is there a path that becomes much slower at scale?

## Verification Gaps

- Which realistic failure mode is still untested?
- What is the highest-signal test or command to run next?
- If nothing can be run, what confidence claim is still justified?
