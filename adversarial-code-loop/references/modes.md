# Modes

Use the lightest mode that still matches the task's risk and cost of failure.

## lite

Use for:

- single-file fixes
- small helper scripts
- minor tests
- low-risk refactors

Minimum loop:

1. draft
2. one focused critic pass
3. one verification step
4. repair if needed

## standard

Use for:

- most feature work
- non-trivial bug fixes
- repo automation
- interface changes
- moderate refactors

Minimum loop:

1. draft
2. multi-angle critic pass
3. tests plus one extra check such as lint, type check, or edge-case exercise
4. repair
5. concise residual-risk summary

## hard

Use for:

- migrations
- auth or permission logic
- payment, billing, or quota logic
- concurrency or retry behavior
- data integrity paths
- high-blast-radius production code

Minimum loop:

1. draft
2. aggressive critic pass
3. targeted negative-path analysis
4. stronger verification with the highest-signal available checks
5. repair
6. explicit residual-risk report

## Escalation Rules

Escalate one level when:

- the failure would be silent
- rollback is expensive
- user trust or money is involved
- the repo has weak test coverage in the touched area
