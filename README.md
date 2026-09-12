# MACHO's Weekly New Comic Brief

Automated prep for the Two-Headed Nerd podcast's weekly comic book review
episode. Three scheduled cloud agents crawl comics news/community sites and
email curated briefs to twoheadednerd@gmail.com, written in the voice of
M.A.C.H.O. — the show's fictional synthezoid co-host, who narrates like
David Attenborough and greets the hosts as "Sir Joe" and "Sir Matt".

This repo is a **backup/reference copy** of the agent prompts. The
prompts actually running live in Anthropic's scheduled routine service
(https://claude.ai/code/routines) — editing the files here does not change
the live behavior. To change what the agents actually do, update the routine
itself (via the routine dashboard, or by asking Claude to call the
`RemoteTrigger` update action with the new prompt) and then copy the updated
text back into this repo to keep it in sync.

## Routines

| Routine | Schedule | Purpose |
|---|---|---|
| Comics Brief — Friday | Fridays, 8am Central | Crawls sources for the upcoming Wednesday's releases, sends the initial tiered brief |
| Comics Brief — Monday Update | Mondays, 8am Central | Re-crawls, diffs against Friday's sent email, sends an updated brief |
| Comics & Pop Culture News Brief — Saturday | Saturdays, 8am Central | Crawls the past week's comic-industry/pop-culture **news** (not releases), ranks the 10 biggest stories, sends a brief |

## Sources crawled

**Release briefs (Friday/Monday):**
- League of Comic Geeks (new-comics page — canonical weekly release list)
- CBR.com
- IGN Comics
- The Comics Beat
- Bleeding Cool
- Reddit r/comicbooks

**News brief (Saturday):**
- IGN Comics
- Bleeding Cool
- The Comics Beat
- Reddit r/comicbooks
- AIPT
- Multiversity Comics
- Variety
- The Hollywood Reporter

CBR and Screen Rant are deliberately excluded from the Saturday news brief
per a standing user policy against their AI-generated content — this
exclusion does not apply to the release briefs, which still use CBR for
release-date confirmation.

## How it works

The two release briefs follow the same core process: pull the week's
official release list, gather news/preview/review/community coverage on
those releases, score and tier them (~12-15 total, split into a Top Tier of
strong long-form candidates and a Second Tier of additional notable picks),
then email the result. The Monday routine additionally searches Gmail for
Friday's sent brief and calls out what's new, changed, or dropped since then.

The Saturday news brief instead searches the past week's comics-adjacent
news, ranks stories by cross-source coverage/prominence/significance (no
real engagement metrics are available to the cloud sandbox), and emails the
top 10.

See `friday-prompt.md`, `monday-update-prompt.md`, and
`saturday-news-prompt.md` for the exact prompts.
