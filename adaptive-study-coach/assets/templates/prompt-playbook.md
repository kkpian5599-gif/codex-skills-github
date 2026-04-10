# Study Prompt Playbook

Use these prompts as starting points and edit the topic.

## Learn a New Topic

```text
Please tell me whether `adaptive-study-coach` is active for this session and name the mode if it is.
I am learning [topic].
My goal is [goal].
My current level is [beginner/intermediate/advanced].
First give me:
1. the big picture
2. the 1 to 3 most important points for today
3. one small example for each point
4. 1 to 3 quick checks to verify understanding
5. a 1 to 5 mastery score and confidence score after I answer
Keep the scope small.
```

## Learn by Questions First

```text
Please tell me whether `adaptive-study-coach` is active for this session and name the mode if it is.
Use question-driven mode.
I am learning [topic].
My goal is [goal].
My current level is [beginner/intermediate/advanced].
Do not explain everything first.
Instead:
1. ask me 1 to 4 small questions
2. judge my answer briefly
3. tell me exactly what I got right and wrong
4. give me a one-line takeaway
5. ask the next smallest question
If I seem confused, simplify the question before adding more theory.
```

## Understand Code

```text
Please read [file path].
Show me where execution starts and how the main data flows.
Explain it for my level.
Then rewrite the core logic as the smallest possible demo.
Finally ask 3 questions to check whether I understood it.
```

## Learn by Hints

```text
Do not give the full answer first.
Give me one hint.
If I still cannot solve it, give me a stronger hint.
Only then give the full answer and explain the misconception.
```

## Diagnose Why I Am Stuck

```text
I do not just want the answer.
Help me find why I am confused about [topic].
Use question-driven mode.
After I answer, tell me whether the issue is mostly:
1. definition vs process confusion
2. part vs whole confusion
3. flow vs stored amount confusion
4. too much jargon at once
Then reteach only the missing piece and ask me the next small question.
```

## Process Optimization Review

```text
Please tell me whether `adaptive-study-coach` is active for this session and name the mode if it is.
Read `.study/profile.md`, `.study/log.md`, and `.study/review-queue.md`.
Based on my recent questions, answers, and weak points:
1. tell me what is working
2. tell me what is slowing progress
3. suggest process improvements
4. give me one better prompt template for the next session
```
