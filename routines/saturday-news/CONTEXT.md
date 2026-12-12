---
routine: Comics & Pop Culture News Brief — Saturday
trigger_id: trig_01UsEMnhWBnemiRXMsZw2Lw7
cron: "0 13 * * 6"   # Sat 8am Central
live_synced: 2026-12-12
status: live
---
# Saturday — comics and pop-culture NEWS (not releases)

Job: the 10 biggest comic-industry / adjacent pop-culture news stories with a dated event in the last 7 days, ranked, emailed. Never lists single-issue releases (that is Friday/Monday's job).

## Inputs
- Working: `prompt.md` (self-contained, no includes)
- Reference: `../../_shared/date-rules.md` (rule of record for the dated-event window)

## Process
Compute WINDOW START and the Central hour → research (15-20 WebSearch calls max, no CBR/Screen Rant) → rank qualifying stories → STEP 3B date-check gate → compose → time-of-day greeting → send.

## Outputs
One email to twoheadednerd@gmail.com. A short list is correct on a quiet week.

## Check
STEP 3B gate: each story needs an event date on or after WINDOW START that the agent saw. Build check: `build/saturday-news.check.md`.

## Broken invariant (on purpose)
This prompt includes no shared fragments. Its persona adds the Alfred-Pennyworth morning greeting and its sandbox sentence is worded differently, so sharing would change live behavior. Revisit if the release briefs get the morning greeting too.
