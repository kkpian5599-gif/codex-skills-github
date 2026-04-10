# ToM Rules

## Separation Rules

1. Keep `observation`, `confirmed_fact`, `hypothesis`, and `open_question` separate.
2. Never present a hypothesis as a confirmed fact.
3. Every confirmed fact must cite at least 1 observation id.
4. Every hypothesis must cite at least 1 observation id.

## Calibration Rules

5. Confidence must stay in `[0, 1]`.
6. Do not increase confidence in tracked mode unless new evidence was added.
7. High-risk actions require either strong evidence or a clarifying question first.

## Scope Rules

8. Keep at most 3 active hypotheses at once.
9. Choose exactly 1 primary `next_action.type`: `answer`, `clarify`, or `act`.
10. If the same action and hypothesis set stays stable and no new evidence appears, stop iterating.

## Memory Rules

11. Save only validated or repeated patterns to memory.
12. Record rejected hypotheses instead of silently overwriting them.
