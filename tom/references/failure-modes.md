# Failure Modes

## 1. Self-Inflation

Symptom:

- confidence rises because the reasoning sounds polished, not because new evidence appeared

Why it happens:

- the model is acting as both reasoner and judge

Countermeasures:

- separate observations from hypotheses
- require evidence ids on every fact and hypothesis
- forbid confidence increases without new evidence in tracked mode
- use user corrections and downstream outcomes as the real evaluation surface

## 2. Non-Convergence

Symptom:

- the system keeps iterating while the hypothesis set and next action barely change

Why it happens:

- there is no explicit stop rule, so the model keeps polishing phrasing

Countermeasures:

- define stop conditions in `belief_state.json`
- warn when the next action and hypotheses are unchanged from the previous turn
- prefer one clarifying question over endless internal reflection

## 3. Constraint Drift

Symptom:

- rules exist in prose, but the model keeps violating them in subtle ways

Why it happens:

- soft instructions are easy to reinterpret under pressure

Countermeasures:

- encode rules as deterministic checks where possible
- cap active hypotheses
- require stable labels for `fact`, `hypothesis`, and `unknown`
- keep operation scope narrow so the model cannot rewrite its own judge

## 4. Memory Pollution

Symptom:

- remembered "preferences" are actually one-off guesses or outdated assumptions

Why it happens:

- the system stores every hypothesis instead of only validated patterns

Countermeasures:

- save only confirmed or repeated signals
- record rejected hypotheses explicitly
- demote or remove stale memory when the user contradicts it

## 5. Over-Clarification

Symptom:

- the system keeps asking questions even when it could have answered safely

Why it happens:

- the harness rewards caution without accounting for user friction

Countermeasures:

- ask only when the answer materially changes the next action
- if blast radius is low, proceed with a bounded assumption and say so briefly
- keep clarifying questions narrow and concrete
