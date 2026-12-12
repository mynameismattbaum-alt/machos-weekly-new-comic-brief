---
routine: Comics Brief — Friday
trigger_id: trig_01H7tPorsbfmBLEo7GUk2xgf
cron: "0 13 * * 5"   # Fri 8am Central
live_synced: 2026-12-12
status: live
---
# Friday — release preview

Job: pick ~12-15 releases for the UPCOMING Wednesday (Friday + 5 days), tiered into Top Tier (long-form candidates) and Second Tier (short-form candidates), and email it. Subject must be `Comics Brief — Week of [target Wednesday date] (Friday Preview)`; Monday's routine searches Sent mail for exactly that subject.

## Inputs
- Working: `prompt.md`
- Reference: `../../_shared/websearch-only.md`, `../../_shared/release-search-techniques.md`, `../../_shared/release-confirm-dates.md`, `../../_shared/release-date-check.md`, `../../_shared/persona-release.md`

## Process
Target date → find slate (WebSearch only) → confirm exact ship dates → gather buzz → tier → date-check gate → compose → send.

## Outputs
One email to twoheadednerd@gmail.com. Source list: League of Comic Geeks, CBR, IGN Comics, Comics Beat, Bleeding Cool, r/comicbooks (snippets only).

## Check
STEP 5B date-check gate inside the prompt: every release needs a ship date the agent saw, equal to the target Wednesday; unconfirmed releases are dropped, never labelled. Build check: `build/friday.check.md`.
