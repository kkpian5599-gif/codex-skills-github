# Verification Checklist

Use this when you need a quick pass before acting.

## Verify these first

1. Path facts
   - Does the file or directory still exist?
   - Is the path spelled the same way the plan assumes?

2. Symbol facts
   - Does the function, class, command, flag, or config key still exist?
   - Is the name unchanged?

3. State facts
   - Is the failure still reproducible?
   - Is the repository status still what the plan assumes?
   - Is the log output still current?

4. Recency facts
   - Anything described as `current`, `latest`, `recent`, `today`, or `now`
   - Anything likely to change between turns

## Evidence ladder

Prefer:

1. current source, logs, and command output
2. repository metadata and diff
3. recent notes or summaries
4. memory

## Minimal verification question

Ask:

> Which smallest fact, if wrong, would invalidate the next step?
