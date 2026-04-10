---
name: adversarial-code-loop
description: Use this skill when the user wants code implemented with a built-in generator-critic loop instead of one-pass generation. Apply it for medium or high-value coding tasks, bug fixes, refactors, tests, automation, and production-facing changes where reliability matters more than raw speed. This skill drafts a solution, attacks it like a hostile reviewer, verifies it, repairs it, and reports residual risks. Trigger it when the user asks for a generator-critic flow, adversarial review, stricter verification, or a safer multi-pass coding workflow.
---

# Adversarial Code Loop

Use this skill to raise code quality with a deliberate multi-pass workflow:

1. generate a working draft
2. attack the draft like a critic
3. verify with concrete checks
4. repair what failed
5. hand off with explicit residual risk

This is not for every tiny edit. Use it when the cost of shipping a weak first draft is high enough to justify an extra pass.

## Start Signal

When this skill is explicitly requested by name, briefly say that `adversarial-code-loop` is active and state the chosen mode.

Treat these as explicit name requests:

- `adversarial-code-loop`
- `瀵规姉寮忎唬鐮佽凯浠
- `generator-critic`
- `adversarial review`

Example:

- "Using `adversarial-code-loop` in `standard` mode."

## Mode Selection

Choose the lightest mode that still matches the risk. See [references/modes.md](references/modes.md) for the compact checklist.

- `lite`
  Use for small edits, localized fixes, minor tests, or low-risk scripts.
- `standard`
  Use for most feature work, bug fixes, refactors, and automation changes.
- `hard`
  Use for production-critical code, tricky state transitions, data integrity work, auth, payments, migrations, concurrency, or security-sensitive changes.

Escalate the mode when any of these are true:

- the blast radius is broad
- the task touches persistence or infra
- silent failure would be costly
- the user explicitly asks for higher confidence

## Core Loop

### 1. Frame the Task

Before editing:

- identify the user-visible goal
- identify the likely failure modes
- choose `lite`, `standard`, or `hard`
- say the chosen mode in one short line

Do not spend a long time planning unless the task is genuinely risky or ambiguous.

### 2. Draft the Smallest Viable Solution

Write the first version to be:

- correct in the happy path
- aligned with the existing codebase
- no more complex than needed

Avoid premature hardening in this pass. The critic pass exists for that.

### 3. Run the Critic Pass

Assume the first draft is incomplete.

Attack only the checks that are relevant to the task. Prefer the checklist in [references/attack-checklist.md](references/attack-checklist.md).

Common attack angles:

- correctness and edge cases
- null, empty, malformed, and missing input
- API misuse or schema mismatch
- off-by-one and state-transition errors
- concurrency, retries, and idempotency
- performance cliffs
- security and permission assumptions
- test gaps and regression risk

The critic pass is not a rewrite pass. It is a structured attempt to break the draft.

### 4. Verify with Real Checks

Prefer concrete verification over intuition:

- run the relevant tests
- run lint or type checks if they are part of the repo
- add or update targeted tests when the risk warrants it
- exercise at least one negative or edge case when practical

If checks are unavailable, say so plainly. Do not imply a level of confidence that was not earned.

### 5. Repair

Fix only the issues found in the critic and verification passes.

After each meaningful fix:

- rerun the affected checks
- confirm the original goal still works

Do not keep looping forever. Stop when:

- the meaningful risks are addressed, or
- further hardening would be speculative and low-value

### 6. Hand Off Cleanly

At the end, report:

- what changed
- what the critic pass found
- what was verified
- what remains uncertain

Prefer short, concrete statements over a long changelog.

## Review Discipline

Keep the review adversarial in method, not in tone.

- preserve good code instead of rewriting by reflex
- criticize assumptions, not the user
- name the exact failure mode when possible
- if nothing is wrong, say that explicitly and name residual gaps

## Default Output Pattern

Unless the user wants something else, structure the work like this:

1. Mode and goal
2. Draft implementation
3. Critic findings or "no findings"
4. Verification run
5. Repairs
6. Final outcome with residual risk

## When Not to Use This Skill

Do not force this workflow when:

- the task is trivial and a second pass would be pure overhead
- the user only wants a quick idea, sketch, or brainstorming
- the task is not mainly about code or code-adjacent verification

In those cases, do normal execution and keep the skill out of the way.

## References

Load only what you need:

- [references/modes.md](references/modes.md): mode selection and expected depth
- [references/attack-checklist.md](references/attack-checklist.md): critic prompts and failure patterns
- [references/handoff-template.md](references/handoff-template.md): concise final reporting pattern
