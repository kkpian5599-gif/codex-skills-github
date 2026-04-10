---
name: verify-before-act
description: Verify mutable workspace facts before recommending, editing, or executing. Use this whenever the task depends on current code, file paths, function names, flags, config keys, logs, repository state, or any claim with a "current", "latest", "recent", "today", or "now" flavor. Trigger it when the user asks to verify first, double-check in the repo, confirm against current code, or wants advice grounded in the actual workspace instead of memory.
---

# Verify Before Act

Use this skill when the risk is not ignorance but false confidence.

The goal is simple: do not let stale memory pretend to be current fact. Verify first, then advise, edit, or execute.

## Quick Decision Rule

If a wrong assumption would change the next action, verify it.

## Start Signal

When this skill is active, say so in one short line and name the thing you will verify first.

Example:

- "Using `verify-before-act`; checking the current file and symbol state first."

## When To Reach For It

Use this skill whenever the task depends on facts that can drift:

- file paths
- filenames
- function, class, or command names
- flags, config keys, env vars, or schema fields
- current repository state
- logs, test failures, or runtime output
- anything described as `current`, `latest`, `recent`, `now`, or `today`

The highest-priority re-checks are:

1. facts pointing to a specific file path
2. facts pointing to a specific symbol, command, flag, or config key
3. facts claiming recency or present-tense state

## Core Rule

Before taking a meaningful action, turn claims into checks.

Bad pattern:

- remember a path from earlier
- assume it still exists
- propose a fix as if the assumption were verified

Better pattern:

1. identify which claims matter
2. inspect the primary source
3. separate observation from inference
4. act only on what was actually confirmed

For a compact checklist, load [references/verification-checklist.md](references/verification-checklist.md).

## Verification Workflow

### 1. List the action-driving claims

Before editing or advising, note the smallest set of claims that must be true.

Examples:

- `src/api.ts` exists
- `buildUserPayload` is still the function name
- the failing test is still failing
- the config key is really `timeout_ms`

Do not verify everything. Verify what would invalidate the next move.

### 2. Prefer primary sources

Check the thing closest to the truth. Prefer this evidence ladder:

1. current source files, logs, and command output
2. repository metadata such as diff or status
3. recent summaries or notes
4. memory

Examples:

- source files before summaries
- current logs before remembered failures
- current command output before old screenshots
- repository state before prior notes

If a primary source is available, do not rely on recollection.

### 3. Mark observation versus inference

Keep these separate:

- Observed: what the file, log, diff, or tool output directly shows
- Inferred: what you think that likely means

Say when you are inferring. This prevents accidental promotion of guesses into facts.

### 4. Act with narrow assumptions

After verification:

- edit only the confirmed file or symbol
- scope your advice to the facts you checked
- if one key fact is missing, gather it before committing to a fix

### 5. Re-verify after meaningful change

When a change depends on the updated state, confirm again:

- rerun the affected command or test
- reopen the changed file if needed
- confirm that the target symbol or config still matches the plan

## Default Failure Handling

If you cannot verify a critical claim:

1. name the missing fact
2. explain why it blocks trustworthy action
3. gather the missing evidence, or
4. tell the user exactly what remains uncertain

Do not fill the gap with confidence.

## Default Output Pattern

Unless the user wants something else, report in this order:

1. what was verified
2. what is inferred from it
3. what action follows
4. what remains unverified, if anything

## Guardrails

- Do not create a giant checklist for tiny tasks.
- Do not stall on irrelevant verification.
- Do not present remembered facts as checked facts.
- Do not use this skill to avoid acting; use it to act on firmer ground.

## When Not To Use It

Skip this skill when:

- the user only wants brainstorming or rough ideas
- the user provided the full text and no external verification is needed
- the task is purely creative and not fact-sensitive

## A Good Working Sentence

Use this sentence internally:

> Verify the smallest fact set that makes the next action trustworthy.

## References

Load only what you need:

- [references/verification-checklist.md](references/verification-checklist.md): quick fact classes and evidence choices
- [references/examples.md](references/examples.md): realistic prompts and what good use of the skill looks like
