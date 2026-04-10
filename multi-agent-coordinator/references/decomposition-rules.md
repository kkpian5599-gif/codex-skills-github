# Decomposition Rules

Use this when planning multi-agent work.

## Good decomposition properties

Each task should be:

- concrete
- bounded
- independently reviewable
- tied to a useful output

## Prefer these split patterns

1. Different modules, services, or directories
2. Read-only exploration versus code edits
3. Implementation versus verification
4. Separate files with disjoint write scopes

## Avoid these split patterns

- overlapping hot files
- duplicated exploration of the same unknown
- handoffs with no output contract
- many tiny workers that increase coordination overhead

## Ownership checklist

For each worker, define:

1. responsibility
2. write boundary
3. required context
4. expected output
5. sync point

## Integration checklist

Before merging work, verify:

- all delegated tasks returned something reviewable
- overlapping assumptions are resolved
- interface changes were synchronized
- one integrator is responsible for the final outcome
