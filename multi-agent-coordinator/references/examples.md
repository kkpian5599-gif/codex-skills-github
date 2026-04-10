# Examples

## Example 1

Prompt:

`这个改动比较大，你来当主控，再拆几个子代理并行做，但别让他们互相踩文件。`

Good use of the skill:

- split the work by module or write scope
- define ownership clearly
- keep one integrator responsible for the final merge

## Example 2

Prompt:

`I want parallel agent work here, but one agent should inspect the auth flow while another fixes tests. How do we keep them from duplicating effort?`

Good use of the skill:

- assign bounded roles
- limit each worker's context
- set a clear sync point before integration

## Example 3

Prompt:

`我们是不是该做多代理了？如果做，谁负责拆任务，谁负责汇总？`

Good use of the skill:

- explain when multi-agent work is justified
- define coordinator, workers, and integration authority
