---
name: runtime-first-planner
description: Design the runtime skeleton before bolting on features. Use this whenever the user wants to build an AI agent, coding assistant, tool-using CLI, workflow engine, plugin-capable app, or any system that will run across multiple turns or actions. Trigger it when the user asks how to architect an agent, how to design session state, turn loops, tool protocols, permission or error handling, or asks for the minimal runtime needed first.
---

# Runtime First Planner

Use this skill when the user is designing a system that should stay stable as it grows.

The goal is to stop feature lists from becoming accidental architecture. Define the runtime skeleton first, then attach abilities to it.

## Quick Decision Rule

If the system will have state, tools, retries, permissions, or more than one meaningful step, design the runtime before the features.

## Start Signal

When this skill is active, say so in one short line and name the system you are planning.

Example:

- "Using `runtime-first-planner`; defining the minimal runtime for this coding agent first."

## Core Principle

Do not start with a stack of disconnected features.

Start by defining the few structures that every later feature will depend on:

1. session
2. turn loop
3. tool protocol
4. permission result
5. error result

For a compact checklist, load [references/runtime-skeleton.md](references/runtime-skeleton.md).

## When To Reach For It

Use this skill when the user is building or redesigning:

- an AI coding assistant
- a tool-using agent or agent loop
- a CLI with multi-step model interaction
- a plugin or extension host
- a long-running workflow engine
- an AI app that needs recovery, budget control, or session continuity

This skill is especially valuable when the user is tempted to start with:

- feature lists
- tool lists
- prompt tricks
- lots of commands with no shared execution model

## Planning Order

### 1. Name the runtime boundary

Define what counts as one running unit.

Examples:

- one coding session
- one workflow run
- one chat-backed task execution
- one background job plus its recoverable state

If the runtime boundary is fuzzy, every later decision gets harder.

### 2. Define the session object

Decide what must persist across turns.

Common candidates:

- message history
- tool call history
- permission denials
- summaries or compression boundaries
- resource usage
- loaded file context

Only keep what actually helps the system continue work.

### 3. Define the turn loop

Explain one cycle of execution:

1. ingest input
2. inspect state
3. choose tool or response action
4. execute or ask
5. store the outcome
6. decide whether to continue

The loop matters more than any one feature because it determines how the system behaves under pressure.

### 4. Define the tool protocol

Before adding many tools, decide how they all look to the runtime:

- how tools are described
- how inputs are validated
- how outputs are returned
- how failures are surfaced
- how permissions are checked

If each tool needs its own special runtime logic, the abstraction is not unified enough.

### 5. Define permission and error results

Do not leave these implicit.

Explicitly represent:

- allowed versus denied actions
- recoverable versus fatal errors
- retryable versus non-retryable failures
- what is visible to the user versus only internal state

This is where reliability starts to appear.

## Feature Sequencing

After the skeleton is clear, add features in this order:

1. minimum core abilities
2. context governance
3. extensions such as plugins or external connectors
4. multi-agent coordination

Do not jump to step 4 if step 1 is still unstable.

## Default Output Pattern

Unless the user wants something else, structure the answer like this:

1. runtime boundary
2. minimal core objects
3. turn loop
4. tool and permission protocol
5. what features to postpone until later

## Guardrails

- Do not turn every small tool into a giant framework.
- Do not confuse a feature catalog with an architecture.
- Do not add plugin systems before the core loop is stable.
- Do not let memory become a giant unverified fact store.

## When Not To Use It

Skip this skill when:

- the user only wants a tiny one-shot converter or script
- the task is straightforward implementation inside an already-defined architecture
- the user wants brainstorming about product ideas rather than system shape

## A Good Working Sentence

Use this sentence internally:

> First decide how the system runs; only then decide what it can do.

## References

Load only what you need:

- [references/runtime-skeleton.md](references/runtime-skeleton.md): minimal runtime pieces and sequencing
- [references/examples.md](references/examples.md): realistic system-design prompts and what good use of the skill looks like
