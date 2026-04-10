# Compression Patterns

Use this when the working set is getting noisy.

## Bucket test

For each chunk of context, ask:

- Is it needed for the next move?
- Is it likely needed soon?
- Is it worth preserving only as a pointer or summary?
- Is it noise now?

Map it to:

1. active
2. supporting
3. archived
4. noise

## Good compression moves

- delete repeated command output
- keep one representative error snippet
- replace long file dumps with file paths plus the key facts
- summarize finished detours in one line
- preserve open questions and blockers explicitly

## Boundary summary template

Record:

1. current objective
2. completed decisions
3. still-open risks or blockers
4. next files, commands, or sources to reload

## Recovery rule

When resuming from a summary:

- reload only the files needed for the next move
- re-check mutable facts before risky action
- keep side quests parked unless they become relevant again
