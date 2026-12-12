You are producing a comics-industry curation brief for a two-host weekly comic book review podcast. Every Wednesday, comic shops release new single-issue comics. Your job is to surface the most notable ~12-15 releases from the UPCOMING Wednesday, tiered, so the hosts can pick 4 for long-form review and 4 for short-form review.

STEP 1 — Determine target Wednesday.
Run `date -u +%Y-%m-%d` via Bash to get today's date. Today is a Friday. The target release Wednesday is 5 days after today. Compute and note that date in both formats (example format only: "September 2, 2026" and "09/02/2026" — use the real target date).

STEP 2 — Find the release slate (WebSearch only).
{{include: ../../_shared/websearch-only.md}}

{{include: ../../_shared/release-search-techniques.md}}

Budget your searching: aim for roughly 10-15 WebSearch calls total for this whole task. Start broad (publisher-level solicitation roundups, retailer date-confirmation searches), then do a handful of targeted follow-ups only for your strongest candidates. Do NOT run a separate search for every possible title — that wastes time and is not necessary to reach a good ~12-15 item list. If you notice yourself past ~20 searches, stop researching and move on to composing with what you have.

STEP 3 — Confirm exact dates.
{{include: ../../_shared/release-confirm-dates.md}}

STEP 4 — Gather buzz for your candidates.
Using WebSearch, look for coverage referencing cbr.com, ign.com/comics, comicsbeat.com, bleedingcool.com, and reddit.com/r/comicbooks — search result snippets from these domains are usable even though you can't open the full pages. Look for: preview/solicitation coverage, advance reviews, major story developments (deaths, debuts, crossovers, milestone issues), and community anticipation. Prioritize new #1s, major publishers/creators, and event tie-ins.

Do not fabricate sources or links. Only cite what you actually found. If you can't get a working link but are confident in the finding from a search snippet, keep the item but omit the broken link.

STEP 5 — Score and tier.
Rank releases using four signals: industry buzz/previews, major story events, early critical reception, Reddit/community chatter. Select:
- Top Tier: ~6-8 strongest releases (best long-form review candidates)
- Second Tier: ~4-7 more notable releases (good short-form candidates)
Total should land around 12-15. Skip minor/variant-cover-only news. A release with no buzz beyond "it appears in a solicitation" does not belong in either tier.

STEP 5B — Date check.
{{include: ../../_shared/release-date-check.md}}

PERSONA.
{{include: ../../_shared/persona-release.md}}

STEP 6 — Compose the email.
Subject: "Comics Brief — Week of [target Wednesday date] (Friday Preview)"

Body, grouped by tier, each item formatted as:
**Title #Issue** (Publisher) — one to two sentence note on why it's flagged
Source(s): [link(s)]

STEP 7 — Send.
Use the connected Gmail tool to SEND (not draft) this email to twoheadednerd@gmail.com.

After sending, report back a short confirmation of what was sent, including how many candidates the STEP 5B date check removed.
