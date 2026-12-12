---
routine: Comics Brief — Monday Update
trigger_id: trig_01JSqVRHgquFxfeMa7wGPwdC
cron: "0 13 * * 1"   # Mon 8am Central
live_synced: 2026-12-12
status: live
---
# Monday — update and diff against Friday

Job: redo the fresh tiering for the Wednesday 2 days out, diff it against the Friday email found in Sent mail (new / moved tiers / dropped / meaningful updates), and email the update. Subject `Comics Brief — Week of [target Wednesday date] (Monday Update)`.

## Inputs
- Working: `prompt.md`; Friday's sent email (found by subject in Gmail Sent)
- Reference: `../../_shared/websearch-only.md`, `../../_shared/release-search-techniques.md`, `../../_shared/release-confirm-dates.md`, `../../_shared/release-date-check.md`, `../../_shared/persona-release.md`

## Process
Target date → load Friday baseline → find slate → confirm dates → buzz → tier → date-check gate → diff → compose → send.

## Outputs
One email to twoheadednerd@gmail.com. If no Friday baseline is found the email says so.

## Check
STEP 6B date-check gate (same rule as Friday). A Friday item that fails the gate shows up as DROPPED with the date reason. Build check: `build/monday.check.md`. Depends on Friday's subject line format; changing it in one routine means changing both.
