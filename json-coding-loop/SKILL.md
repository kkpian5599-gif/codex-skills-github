---
name: json-coding-loop
description: Run a planner-builder-reviewer coding loop directly inside Codex, and only scaffold external JSON or SQLite workflow files when the user explicitly wants persistence, long-running orchestration, or a reusable loop tool. Use this whenever the user asks for coding-loop, planner-builder-reviewer flow, three-agent coding workflow, JSON or SQLite task tracking, looped coding execution, direct Codex task orchestration, or wants coding work handled in explicit iterative stages instead of one-shot generation.
---

# Json Coding Loop

Use this skill when Codex should handle coding work as a small explicit loop rather than a single pass.

Default to running the loop directly inside the current Codex turn. Do not create workflow files, a runner, or a database unless the user asks for them or the task clearly benefits from persistence.

## Pick the mode quickly

Choose one mode early:

1. Direct Codex mode
Default. Use Codex itself as the loop engine inside the current turn.

2. Scaffold mode
Create a reusable workflow tool in the workspace.

3. Operate mode
Read an existing JSON or SQLite-backed loop and advance or repair it.

4. Explain mode
Teach the workflow shape, tradeoffs, and implementation strategy.

If the user says `use coding-loop`, `run this in Codex directly`, `use planner builder reviewer`, or similar, start in Direct Codex mode unless they explicitly ask for files or automation.

## Direct Codex mode

This is the default and should be preferred.

### Goal

Turn the user request into a compact task loop, execute it in the current workspace, and report what passed review and what remains.

### How to run it

1. Translate the request into `1` to `5` concrete tasks.
2. Give each task a status from this small state machine:

```text
todo -> planned -> implemented -> done
implemented -> needs_changes -> implemented -> done
```

3. Run the loop in this order:
   - `planner`: define the next task, acceptance criteria, and likely files
   - `builder`: make the code or file changes
   - `reviewer`: challenge the result, run checks, and either approve or send it back
4. If review fails, loop once more through `builder -> reviewer` before moving on.
5. Keep the loop bounded. Finish the important work in the current turn whenever feasible.

### Default output shape

Prefer a concise close-out with:

1. Current task board
2. What was implemented
3. Reviewer outcome
4. Verification run
5. Remaining tasks, if any

### Important behavior

- Actually perform the implementation work. Do not stop at planning unless the user asked only for design.
- Keep role boundaries clear even if one Codex turn performs all three roles.
- Prefer one small verified cycle over a large speculative plan.
- When the task is simple, compress the loop and keep the response light.
- When the task is risky, let the reviewer be strict and surface residual risks clearly.

## When to externalize state

Only externalize the loop when the user wants persistence, reuse, or long-running execution.

Use these rules:

1. No file at all
Best for normal in-turn coding work inside Codex.

2. JSON file
Use when the user wants a visible editable task list for one project.

3. SQLite
Use when the user wants retry counters, leases, crash recovery, long-running loops, or one loop serving multiple projects.

Do not force SQLite just because it is available. Prefer the smallest state surface that solves the user's actual problem.

If the user asks for a reusable loop runner, keep the engine generic and keep provider-specific logic outside the dispatcher when possible.

## Scaffold mode

Use this only when the user explicitly wants a reusable loop tool, workflow project, or local orchestrator.

When scaffolding:

1. Create a dedicated folder in the workspace.
2. Generate a starter loop tool or adapt the local templates if they already exist.
3. Prefer English file names.
4. Start with the same planner-builder-reviewer state machine as Direct Codex mode.
5. Keep state storage easy to inspect.

If the user wants a durable final tool:

- prefer SQLite over JSON for live state
- keep task seeds readable as JSON
- keep role commands configurable rather than hardcoded

After scaffolding, validate the generated files before handing them off.

## Operate mode

When the user already has a loop:

1. Read the config and current task state
2. Determine the next dispatch role from the status
3. Check whether the role execution is dry-run or real
4. Run a small safe verification before switching to continuous mode
5. Repair stuck states, retries, or file path issues if needed

Treat reviewer rejection as a normal loop outcome, not a fatal error.

## Explain mode

When the user wants to learn the design, read [references/workflow-pattern.md](references/workflow-pattern.md) and summarize only the relevant parts:

1. Why direct Codex mode is the default
2. When JSON is enough
3. When SQLite becomes worth it
4. Why three roles are usually enough
5. Why the state machine matters more than the provider

## Guardrails

- Do not create automation, daemons, or background workers unless the user asks.
- Do not add extra agents or services just to imitate the loop shape.
- Do not turn every small coding request into a heavy orchestration system.
- Keep the loop inspectable. The user should be able to see what the current task is and why it moved to the next state.

## Output expectations

When using this skill, prefer delivering one of these:

1. A direct Codex execution loop that completes the coding task now
2. A small task board plus the next verified implementation step
3. A reusable JSON or SQLite-backed loop tool when the user explicitly wants persistence
4. A short explanation of how to apply the loop in this project

If the user did not ask for a standalone tool, stay inside Codex and use the workflow as a method, not as extra infrastructure.
