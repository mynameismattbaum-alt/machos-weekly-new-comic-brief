---
routine: <name as shown on the routines page>
trigger_id: <trig_...>
cron: "<m h * * d>"   # <plain-language time>
live_synced: <YYYY-MM-DD, or never>
status: draft
---
# <Routine> — <one-line job>

Job: <what it produces, for whom>.

## Inputs
- Working: `prompt.md`
- Reference: <exact paths of the `_shared/` fragments it includes>

## Process
<the stages in one line>

## Outputs
<what leaves the sandbox>

## Check
<the gate inside the prompt, and `build/<name>.check.md`>
