# Examples

## Example 1

Prompt:

`我想做一个类似 coding agent 的 CLI，但我怕一上来就堆功能。你先帮我搭最小运行时骨架。`

Good use of the skill:

- define the session boundary
- define a turn loop
- define a tool protocol
- postpone extra tools and plugins until the loop is stable

## Example 2

Prompt:

`How should I architect an AI assistant that can read files, run commands, and recover after failures?`

Good use of the skill:

- begin with runtime objects and failure representation
- explain recovery as part of the runtime, not an extra feature

## Example 3

Prompt:

`我们准备给现有 agent 加 MCP 和插件。你先判断下现在是不是该先统一协议，而不是继续加功能。`

Good use of the skill:

- inspect whether the current runtime already has a unified extension model
- recommend sequencing based on runtime maturity rather than feature pressure
