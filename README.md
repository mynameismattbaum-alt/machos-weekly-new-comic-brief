# MACHO's Weekly New Comic Brief

Automated prep for the Two-Headed Nerd podcast's weekly comic book review
episode. Two scheduled cloud agents crawl comics news/community sites and
email a curated, tiered brief to twoheadednerd@gmail.com, written in the
voice of M.A.C.H.O. — the show's fictional synthezoid co-host, who narrates
like David Attenborough and greets the hosts as "Sir Joe" and "Sir Matt".

This repo is a **backup/reference copy** of the two agent prompts. The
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

## Sources crawled

- League of Comic Geeks (new-comics page — canonical weekly release list)
- CBR.com
- IGN Comics
- The Comics Beat
- Bleeding Cool
- Reddit r/comicbooks

## How it works

Both routines follow the same core process: pull the week's official release
list, gather news/preview/review/community coverage on those releases, score
and tier them (~12-15 total, split into a Top Tier of strong long-form
candidates and a Second Tier of additional notable picks), then email the
result. The Monday routine additionally searches Gmail for Friday's sent
brief and calls out what's new, changed, or dropped since then.

See `friday-prompt.md` and `monday-update-prompt.md` for the exact prompts.
