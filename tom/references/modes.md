# Modes

Use the lightest mode that still protects against costly wrong assumptions.

## `quick`

Use when:

- this is a one-turn conversation
- the ambiguity is real but low risk
- you can recover easily if the first answer misses slightly

Behavior:

- keep the belief state implicit or compact
- generate at most 1 to 2 hypotheses
- avoid file setup unless the user asks for a reusable system

## `tracked`

Use when:

- the conversation spans multiple turns
- the task involves collaboration, iteration, or changing requirements
- user preferences or constraints are likely to matter later

Behavior:

- maintain `belief_state.json`
- update `memory.jsonl` with validated patterns only
- prefer stable ids for facts and hypotheses across turns

## `high-risk`

Use when:

- a wrong assumption could waste substantial time or money
- the user is emotionally sensitive, frustrated, or making a high-stakes decision
- the work has broad blast radius, such as automation, deletion, customer messaging, or production changes

Behavior:

- prefer `clarify` over unsupported confidence
- treat missing evidence as a real blocker
- run deterministic checks before acting
- keep the action scope narrow if you must proceed on an assumption
