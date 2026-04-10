# Session Modes

Use the lightest mode that matches the user's request.

## overview

Use when the user is new to a topic or asks for a roadmap.

Output:

1. big picture
2. today's smallest useful slice
3. prerequisite check
4. next step

## concept

Use for learning one idea clearly.

Output:

1. core idea
2. minimal example
3. one or two checks
4. correction
5. mastery/confidence estimate if the user answered

## question-driven

Use when the user learns better by answering questions, asks not to be told the answer immediately, or seems to recognize terms without having a stable mental model.

Default loop:

1. ask 1 to 4 laddered questions
2. let the user answer freely
3. keep what is correct
4. correct one misconception only
5. end with a one-line takeaway
6. ask the next smallest question

Question order:

- intuition check
- true/false or A/B distinction
- fill in the blank
- explain in your own words
- tiny application

If the user is stuck:

- shrink the question
- replace jargon with plain language
- ask for a path, flow, or role description
- contrast two nearby concepts

Output:

1. short judgment
2. one correction
3. one-line summary
4. 1 to 3 next questions

## code-walkthrough

Use when the user wants to learn from real code.

Output:

1. entry point
2. data flow
3. smallest equivalent demo
4. check question
5. mastery/confidence estimate if the user answered

## quiz

Use when the user mainly needs retrieval practice.

Mix question types:

- prediction
- explain in your own words
- fill in the blank
- fix the bug

Start easy, then increase difficulty only if the user is comfortable.

After the quiz, estimate mastery and confidence from the user's answers.

## hint-only

Use when the user wants to think first.

Rule:

- first response gives a hint, not the answer
- second response gives a stronger hint
- final response gives the answer and names the misconception

## review

Use for due items from `.study/review-queue.md`.

Output:

1. quick recall
2. one tiny application
3. confidence check
4. keep or reschedule the item
5. refresh mastery/confidence estimate

## process-optimization

Use when the user asks how to learn faster or asks to improve prompting.

Output:

1. what is working
2. what is slowing progress
3. one to three process changes
4. a better reusable prompt
