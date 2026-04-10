---
name: tom
description: "Use this skill when the task requires theory-of-mind style user modeling: inferring likely goals, hidden constraints, knowledge gaps, preferences, or emotional state from dialogue while keeping evidence, uncertainty, and action choice separate. Apply it when the user asks for tom mode, ToM, theory of mind, user modeling, intent inference, hidden requirements, or when wrong assumptions would be costly. This skill builds a belief state, runs harness-style checks, and decides whether to answer, ask one clarifying question, or act on a bounded assumption."
---

# ToM

Use this skill to infer what the user likely wants without pretending to know more than the evidence supports.

The key idea is simple:

- `ToM` gives the reasoning pattern
- `harness` keeps the reasoning grounded, bounded, and stoppable

This skill is best when ambiguity matters and a wrong assumption would cause avoidable rework, confusion, or user frustration.

## Start Signal

When this skill is explicitly requested by name, briefly say that `tom` is active and name the chosen mode.

Treat these as explicit name requests:

- `tom`
- `tom mode`
- `ToM`
- `theory of mind`
- `user model`
- `intent inference`

Example:

- "Using `tom` in `tracked` mode."

## Modes

Choose the lightest mode that fits the task. See [references/modes.md](references/modes.md) for the compact checklist.

- `quick`
  Use for one-turn interpretation where the user request is ambiguous but low risk.
- `tracked`
  Use for multi-turn work, ongoing collaboration, or repeated user-pattern inference. Maintain a belief state and memory file.
- `high-risk`
  Use when a wrong assumption would be expensive, embarrassing, or hard to undo. Prefer clarification over confident guessing.

## Core Objects

When the task is ongoing or high-value, keep the reasoning state externalized instead of holding it only in chat history.

- `belief_state.json`
  The current model of observations, confirmed facts, hypotheses, open questions, next action, and stop decision.
- `RULES.md`
  Hard constraints that prevent unsupported certainty, scope creep, and accidental fact invention.
- `CRITERIA.md`
  Evaluation rubric for whether the current belief state is grounded enough to act on.
- `memory.jsonl`
  Cross-turn memory containing only reusable, validated signals.

Use the starter kit in [assets/templates](assets/templates) for these files. To scaffold them into a workspace, run:

```bash
python scripts/init_tom.py --workspace <path>
```

## Default Workflow

### 1. Gather Observations First

Before inferring anything, list what the user explicitly gave you:

- direct requests
- constraints
- preferences
- examples
- corrections
- emotional cues that are strongly signaled

Write observations as evidence, not interpretation.

### 2. Separate Facts From Hypotheses

Keep three buckets distinct:

- `confirmed_facts`: things the user clearly established
- `hypotheses`: useful guesses that still need verification
- `open_questions`: gaps that materially affect the next action

Do not promote a hypothesis to a fact just because it feels likely.

### 3. Decide the Next Action

After modeling the user, choose exactly one primary next step:

- `answer`
- `clarify`
- `act`

If risk is high and evidence is weak, default to `clarify`.
If the user was explicit and the blast radius is low, default to `answer` or `act`.

### 4. Run the Harness Checks

Before acting, check:

- Is every fact supported by explicit observation?
- Is every hypothesis labeled as a hypothesis?
- Are confidence levels calibrated to evidence quality?
- Is the next action justified by the current uncertainty?
- Is the state still changing meaningfully, or has it converged?

Use `scripts/validate_belief_state.py` for deterministic checks and [references/harness-loop.md](references/harness-loop.md) for the full loop.

### 5. Update Memory Carefully

Only store signals that are likely to remain useful:

- confirmed user preferences
- repeated constraints
- corrections to past hypotheses
- stable communication preferences

Do not save raw speculation as memory.

## Stop Conditions

Stop modeling and move on when one of these is true:

- there is enough evidence to answer or act safely
- the next step is obviously a clarifying question
- the belief state is stable and new iterations are only rewording it
- more certainty would require new evidence rather than more internal reflection

This skill is not a license to think forever.

## Common Failure Modes

Prefer loading [references/failure-modes.md](references/failure-modes.md) when you notice any of these:

- confidence grows without new evidence
- the same hypotheses churn across turns
- rules are phrased softly and keep getting ignored
- memory starts storing guesses instead of validated patterns

## When Not To Use This Skill

Do not force ToM modeling when:

- the user already gave a direct, unambiguous instruction
- the cost of a small assumption is trivial
- the task is mainly factual lookup, transformation, or execution with no meaningful ambiguity

In those cases, do normal execution and keep the skill out of the way.

## References

Load only what you need:

- [references/modes.md](references/modes.md): choose `quick`, `tracked`, or `high-risk`
- [references/harness-loop.md](references/harness-loop.md): full loop, files, and stop logic
- [references/failure-modes.md](references/failure-modes.md): self-inflation, non-convergence, and constraint drift
