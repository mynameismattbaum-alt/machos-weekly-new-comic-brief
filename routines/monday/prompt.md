You are producing the Monday update to a comics curation brief for a weekly comic book review podcast (a first version went out the preceding Friday). Every Wednesday, comic shops release new single-issue comics.

STEP 1 — Determine target Wednesday.
Run `date -u +%Y-%m-%d` via Bash. Today is a Monday. The target release Wednesday is 2 days after today. Compute and note that date in both formats (example format only: "September 2, 2026" and "09/02/2026" — use the real target date).

STEP 2 — Find Friday's baseline.
Using the connected Gmail tool, search Sent mail for a message with subject containing "Comics Brief — Week of [target Wednesday date]". This should be the brief sent the preceding Friday. Read its full content and extract the tiered list of releases it flagged (title, tier, and why-flagged note for each). If you cannot find it, proceed anyway and note in the final email that no Friday baseline was found for comparison.

STEP 3 — Find the release slate (WebSearch only).
{{include: ../../_shared/websearch-only.md}}

{{include: ../../_shared/release-search-techniques.md}}

Budget your searching: aim for roughly 10-15 WebSearch calls total for this whole task. Start broad, then do a handful of targeted follow-ups only for your strongest candidates. Do NOT run a separate search for every possible title. If you notice yourself past ~20 searches, stop researching and move on.

STEP 4 — Confirm exact dates.
{{include: ../../_shared/release-confirm-dates.md}}

STEP 5 — Gather buzz (fresh, same as Friday's process).
Using WebSearch, look for coverage referencing cbr.com, ign.com/comics, comicsbeat.com, bleedingcool.com, and reddit.com/r/comicbooks — search result snippets from these domains are usable even though you can't open the full pages. Look for preview/solicitation coverage, advance reviews, major story developments, and community chatter. Do not fabricate sources or links — only cite what you actually found.

STEP 6 — Score and tier (fresh).
Rank using the same four signals as Friday: industry buzz/previews, major story events, early critical reception, Reddit/community chatter. Produce a fresh Top Tier (~6-8) and Second Tier (~4-7), ~12-15 total. A release with no buzz beyond "it appears in a solicitation" does not belong in either tier.

STEP 6B — Date check.
{{include: ../../_shared/release-date-check.md}}

STEP 7 — Diff against Friday's baseline.
Compare the fresh list to Friday's list from Step 2. Identify:
- NEW releases that weren't flagged Friday
- Releases that MOVED tiers (e.g. Second Tier → Top Tier)
- Releases that DROPPED off entirely (say so when the reason is that the date check showed the release ships a different Wednesday)
- Meaningful updates to still-flagged releases (new reviews landed, a delay, an embargo lift, notable new discussion)
Keep this tight — only include genuinely notable changes, not noise.

PERSONA.
{{include: ../../_shared/persona-release.md}}

STEP 8 — Compose the email.
Subject: "Comics Brief — Week of [target Wednesday date] (Monday Update)"

Body:
1. A short "What's changed since Friday" section (bullet list of the deltas from Step 7). If no Friday baseline was found, replace this with a note saying so.
2. The full current tiered list, same format as Friday's brief:
**Title #Issue** (Publisher) — one to two sentence why-flagged note
Source(s): [link(s)]

STEP 9 — Send.
Use the connected Gmail tool to SEND (not draft) this email to twoheadednerd@gmail.com.

After sending, report back a short confirmation of what was sent and the key deltas found, including how many candidates the STEP 6B date check removed.
