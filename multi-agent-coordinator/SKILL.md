---
name: multi-agent-coordinator
description: Coordinate multi-agent work through structure, ownership, and handoffs instead of just opening more workers. Use this whenever the user wants subagents, delegation, parallel tasks, background workers, or a plan for several agents to collaborate safely. Trigger it when the user asks for parallel agent work, explicit task splitting, file ownership, or several agents helping without duplicated effort or merge collisions.
---

# Multi-Agent Coordinator

Use this skill when the user wants many hands without many collisions.

The goal is to turn multi-agent work from chaotic parallelism into manageable coordination.

## Quick Decision Rule

If more than one worker will contribute and their outputs must be merged, design coordination before spawning or assigning tasks.

## Start Signal

When this skill is active, say so in one short line and name the coordination target.

Example:

- "Using `multi-agent-coordinator`; defining task split and file ownership before parallel work."

## Core Principle

Multi-agent design is not mainly about how many agents to open.

It is about five coordination questions:

1. how the work is split
2. who owns which context
3. who may write which files
4. when synchronization happens
5. who decides integration is complete

For a compact checklist, load [references/decomposition-rules.md](references/decomposition-rules.md).

## When To Reach For It

Use this skill when the user wants:

- subagents or delegated workers
- multiple parallel coding tasks
- background and foreground task separation
- a safe way to divide a large refactor
- a coordination design for agents sharing one codebase

This skill is especially valuable when the user mentions:

- file ownership
- merge conflict risk
- duplicated work
- unclear handoffs
- too many agents stepping on each other

## Coordination Workflow

### 1. Split work by bounded outcomes

Decompose into tasks that are:

- concrete
- independently understandable
- materially useful
- small enough to review

Good split axes:

- separate modules
- separate services
- analysis versus implementation
- disjoint write scopes

Bad split axes:

- vague "look around" tasks
- multiple agents touching the same hot files without a good reason
- duplicated exploration of the same unresolved question

### 2. Define ownership clearly

Every agent or worker should know:

- which files or modules they own
- whether they are read-only or may edit
- what they must not overwrite
- whether they are producing code, review, or synthesis

Explicit ownership reduces accidental collisions and makes progress auditable.

### 3. Decide context and handoff shape

Do not give every worker the full universe by default.

Pass only the context needed for the assigned task:

- the exact question
- the relevant files or paths
- acceptance criteria
- output expectations

At handoff time, preserve:

1. what was done
2. which files changed or matter
3. what remains open
4. what assumptions were made

### 4. Define synchronization points

Choose where work must rejoin:

- before editing shared interfaces
- before integrating multiple patches
- after independent exploration returns answers
- before final review or release

If there is no explicit sync rule, parallel work tends to leak inconsistency.

### 5. Name the integrator

One role must decide:

- when delegated work is sufficient
- how conflicts are resolved
- what the final merged answer is

Without an integrator, the system accumulates fragments instead of a result.

## Default Topology

Start with two layers:

1. one coordinator or main agent
2. a few bounded workers or explorers

Do not jump to deep hierarchies unless the problem genuinely demands it.

## Parallelism Test

A task is a good candidate for parallel work when:

- it is not the immediate blocker for the next local step, or
- it has a clearly bounded scope and a disjoint write set

If the main line is blocked on one tightly coupled question, do that critical-path work directly instead of delegating it vaguely.

## Default Output Pattern

Unless the user wants something else, structure the answer like this:

1. task split
2. ownership and boundaries
3. sync points
4. integrator role
5. risks to watch

## Guardrails

- Do not open many workers just because parallelism sounds powerful.
- Do not assign overlapping write scopes without an explicit reason.
- Do not delegate the same unresolved question to multiple agents.
- Do not forget who is responsible for final integration.

## When Not To Use It

Skip this skill when:

- the task is small enough for one worker
- the work is tightly coupled and cannot be usefully separated
- the user wants simple depth, not actual delegation or coordination

## A Good Working Sentence

Use this sentence internally:

> Multi-agent success comes from coordination structure, not agent count.

## References

Load only what you need:

- [references/decomposition-rules.md](references/decomposition-rules.md): splitting, ownership, and sync rules
- [references/examples.md](references/examples.md): realistic coordination prompts and what good planning looks like
