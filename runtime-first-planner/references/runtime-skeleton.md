# Runtime Skeleton

Use this when you need a minimal architecture pass before features.

## Define these first

1. Runtime boundary
   - What counts as one run or session?

2. Session object
   - What state must persist across turns?

3. Turn loop
   - What is one execution cycle?

4. Tool protocol
   - How do tools declare inputs, outputs, and failures?

5. Permission result
   - How are blocked actions represented?

6. Error result
   - Which failures are retryable, recoverable, or fatal?

## Recommended build order

1. minimal runtime skeleton
2. file read or other basic inspection
3. one or two safe actions
4. context governance
5. extensions
6. multi-agent coordination

## Smell checks

These usually mean the design is too feature-first:

- every tool has bespoke execution logic
- retries are handled ad hoc in each feature
- permissions are bolted on after the fact
- state is scattered across unrelated objects
- adding a new capability requires changing multiple special paths
