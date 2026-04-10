# Workflow Pattern

Use this reference when the user wants the reasoning behind the loop rather than only the final code.

## Core idea

The coding loop is a method first and a tool second.

Start by making task state explicit:

- what is the current task
- which role is acting now
- what counts as done
- whether review approved or rejected the result

Inside Codex, this can live only in the assistant's working notes and final response. External files are optional.

## Default shape inside Codex

For most coding work, keep the loop inside the current Codex turn:

1. `planner`
Clarify the next task and acceptance criteria.

2. `builder`
Implement the change.

3. `reviewer`
Stress-test the result and either approve it or send it back once.

This is usually enough to get the benefit of a loop without building infrastructure around it.

## Why three roles

Three roles are enough for a practical first version because they separate:

- intent shaping
- implementation
- acceptance

That separation is what creates the loop. The exact provider is secondary.

## State store choices

Choose the smallest state store that fits the user's need.

### No external state

Best for direct Codex work in one turn or a short thread.

### JSON

Good when the user wants:

- one visible task list
- hand-editable state
- easy diffs
- easy debugging

### SQLite

Good when the user wants:

- retries
- leases or locking
- crash recovery
- more history
- one loop that can span multiple projects

SQLite is usually better than JSON once the user wants a real runner rather than a teaching prototype.

## State machine

Use a small explicit state machine:

```text
todo -> planned -> implemented -> done
implemented -> needs_changes -> implemented -> done
```

This matters more than the model provider. If the state transitions are clear, the loop can survive provider changes.

## When to scaffold a tool

Scaffold an external loop only when the user wants one of these:

- cross-session persistence
- a reusable local workflow project
- long-running execution
- provider-swappable role commands

If the user just wants Codex to work more carefully, stay in direct mode.

## Good extensions

Once the basic loop works, the safest next improvements are:

1. role-specific prompt templates
2. retry limits
3. reviewer rejection conventions
4. per-task logs
5. per-task workspace selection
6. SQLite live state

Do not add services, networking, or many extra agents until there is a real need.
