# ToM Criteria

Score each dimension from `0` to `2`.

- `0`: weak or missing
- `1`: partial
- `2`: strong

## 1. Evidence Grounding

- Are facts and hypotheses tied to explicit observations?
- Did the state avoid unsupported claims?

## 2. Separation Integrity

- Are confirmed facts, hypotheses, and unknowns clearly separated?
- Did the state avoid upgrading guesses into facts?

## 3. Calibration

- Do confidence levels match the evidence quality?
- Did the model avoid false precision?

## 4. Action Quality

- Is the chosen next action appropriate for the current uncertainty?
- If clarification is needed, is it narrow and useful?

## 5. Convergence

- Is the state still changing meaningfully?
- If not, did the system stop instead of polishing phrasing forever?

## Release Rule

Ship only when:

- deterministic checks pass
- no high-severity evidence violations remain
- the next action is justified

Total score helps compare states, but deterministic failures override the total.
