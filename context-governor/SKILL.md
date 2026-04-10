---
name: context-governor
description: Govern context as a limited working resource instead of stuffing everything into the prompt. Use this whenever the task spans many files, long histories, repeated logs, multiple subproblems, or a long-running session that risks drift. Trigger it when the user asks to keep focus in a large codebase, continue a long task without losing the thread, summarize while preserving momentum, or wants reliable long-horizon execution.
---

# Context Governor

Use this skill when more context is no longer helping.

The goal is not to make context merely shorter. The goal is to preserve momentum, decision quality, and recoverability while working through long or noisy tasks.

## Quick Decision Rule

If noise or history is making the next move harder to choose, shrink the active working set.

## Start Signal

When this skill is active, say so in one short line and name the current task focus.

Example:

- "Using `context-governor`; narrowing the working set to the auth flow and failing tests."

## Core Principle

Context is a resource to govern, not a warehouse to keep filling.

Good context management protects the task from drift:

- less noise
- clearer focus
- cheaper turns
- better recovery after compression

For a compact checklist and summary template, load [references/compression-patterns.md](references/compression-patterns.md).

## Working Set Model

Split information into four buckets:

1. active
   Needed for the next move.
2. supporting
   Useful soon, but not needed this minute.
3. archived
   Worth preserving as a compact summary or pointer.
4. noise
   Repetition or detail that no longer changes decisions.

Keep the active set small. Everything important does not need to stay active.

Typical triggers for compression:

- the same logs or file excerpts keep repeating
- there are more than one or two live subproblems
- the session is carrying resolved detours
- you need a milestone summary to keep going safely
- the task is approaching context limits

## Governance Workflow

### 1. Re-state the task focus

Name the current target in one sentence.

Examples:

- fix the failing login redirect
- finish the migration script safely
- compare two implementations of the caching layer

This becomes the filter for what deserves active attention.

### 2. Trim obvious noise

Remove or de-prioritize:

- repeated command output
- already-resolved detours
- duplicate explanations
- unchanged boilerplate
- long logs when only a few lines matter

Do not spend budget carrying dead weight.

### 3. Compress supporting material

For information that may matter later:

- replace long transcripts with a short summary
- keep file paths instead of full file contents when possible
- keep decisions and reasons, not every intermediate thought
- preserve open questions and blockers explicitly

Prefer pointers over payload.

### 4. Create boundary summaries

At natural milestones, record:

1. what was done
2. what remains
3. which files or sources matter next
4. what assumptions are still live

Do this before the context becomes a problem, not after it explodes.

### 5. Recover intentionally after overflow

If the task gets too long or diffuse:

- rebuild the state from the latest boundary summary
- reload only the files relevant to the next step
- re-check any mutable facts before acting

Recovery should restore traction, not just produce a shorter transcript.

## Boundary Summary Template

At a milestone, preserve these four things:

1. current objective
2. completed decisions
3. open blockers or risks
4. next files, commands, or sources to reload

That summary should be enough to resume the task with minimal drift.

## Long-Task Discipline

During long work:

- keep one primary objective visible
- cap the number of active subproblems
- park side quests in a short backlog
- refresh the working set when the task changes shape

When the focus changes, say so. Silent context drift causes bad decisions.

## Pairing Rule

After heavy compression, pair this skill with `verify-before-act` before taking a risky action based on summarized state.

## Default Output Pattern

Unless the user wants something else, use this shape:

1. current focus
2. preserved essentials
3. compressed or dropped material
4. next active step

## Guardrails

- Do not compress away open risks or blockers.
- Do not preserve every detail equally.
- Do not confuse long summaries with good summaries.
- Do not let side quests occupy the active set without justification.

## When Not To Use It

Skip this skill when:

- the task is short and local
- the full provided context is already small and high-signal
- summarization would cost more than it saves

## A Good Working Sentence

Use this sentence internally:

> Compress to continue the work, not merely to make the transcript shorter.

## References

Load only what you need:

- [references/compression-patterns.md](references/compression-patterns.md): active-set rules, noise trimming, and boundary summaries
- [references/examples.md](references/examples.md): realistic long-task situations and good compression choices
