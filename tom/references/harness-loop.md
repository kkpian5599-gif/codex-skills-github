# Harness Loop

This skill uses `ToM` for inference and a `harness` for control.

The four harness elements map cleanly to user modeling:

- `operation object`: the current `belief_state.json`
- `evaluation function`: `CRITERIA.md` plus deterministic validation
- `constraint system`: `RULES.md`
- `cross-turn memory`: `memory.jsonl`

## Core Loop

1. Read the latest user message and prior validated memory.
2. Extract explicit observations before making inferences.
3. Update the belief state:
   - confirmed facts
   - hypotheses
   - open questions
   - next action
   - stop decision
4. Run deterministic checks with `scripts/validate_belief_state.py`.
5. If checks fail, repair the state instead of acting on it.
6. If checks pass but semantic uncertainty is still high, ask one focused clarifying question.
7. If the state is good enough to act on, answer or act.
8. Append only validated learning signals to `memory.jsonl`.

## What Counts As External Signal

ToM systems drift when they only reward themselves internally. Prefer signals that come from outside the model's self-judgment:

- explicit user corrections
- whether a clarifying question resolved the ambiguity
- whether the user's next message confirms or rejects the hypothesis
- whether the chosen action reduced rework
- whether the user's stated goal was actually satisfied

These signals are stronger than "this reasoning sounds better to me now."

## Deterministic Layer vs Semantic Layer

The harness works best with two layers:

### Deterministic Layer

Use rules that do not require subtle interpretation:

- every fact cites evidence
- every hypothesis has confidence in `[0, 1]`
- no action type outside `answer`, `clarify`, `act`
- no more than 3 active hypotheses at once
- no confidence increase without new evidence when comparing tracked turns

### Semantic Layer

Ask whether the model is interpreting the user well, not just formatting state correctly:

- did it preserve the user's actual request?
- did it avoid mind-reading?
- did the chosen next step reduce uncertainty?
- did the response match the user's preferred level and tone?

## Convergence Signals

Treat the belief state as converged when:

- the same core hypothesis set persists with no meaningful change
- the next action has stayed stable across turns
- additional thought is only rephrasing, not discovering new evidence
- the only way to get more certainty is to ask the user or observe new behavior

At that point, stop looping. Either answer, ask, or explicitly mark the remaining uncertainty.
