# Examples

## Example 1

Prompt:

`帮我改掉 src/api.ts 里那个 buildUserPayload 的 bug，顺手把测试也修了。`

Good use of the skill:

- confirm `src/api.ts` exists
- confirm `buildUserPayload` still exists and is the right symbol
- check the current failing test rather than relying on old memory
- only then patch and rerun the affected tests

## Example 2

Prompt:

`这个仓库现在是不是已经切到 pnpm 了？如果是就把 npm 的脚本说明改掉。`

Good use of the skill:

- inspect lockfiles, package manager config, and package scripts
- distinguish observed facts from inference
- only update docs if the repo state really supports it

## Example 3

Prompt:

`我记得之前有个 ENABLE_EXPERIMENTAL_CACHE 的 flag，你帮我打开。`

Good use of the skill:

- verify the flag still exists
- verify where it is configured
- if the flag is gone, do not pretend to enable it
