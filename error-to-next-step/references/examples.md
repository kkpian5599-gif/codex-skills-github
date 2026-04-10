# Examples

## Example 1

Prompt:

`pytest 直接挂了，别停，继续推进，把报错变成下一步。`

Good use of the skill:

- capture the decisive part of the test output
- classify whether this is a real code defect or a setup issue
- take the smallest next debugging or patch step

## Example 2

Prompt:

`npm run build 失败了，但我不想你只告诉我失败了，我想知道下一步最该做什么。`

Good use of the skill:

- identify the failing phase
- state what the error taught you
- choose one concrete next move instead of a vague checklist

## Example 3

Prompt:

`这个脚本报 access denied，别瞎重试，判断下是权限问题还是路径问题。`

Good use of the skill:

- classify the failure first
- avoid blind retries
- escalate only if the missing permission really blocks the safe next move
