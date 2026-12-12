# Date rules — how each routine decides what is in scope

Rule of record. The prompts apply it; when it changes, change it here first, then the prompts, then log it in `history/changelog.md`.

## Release briefs (Friday, Monday)
Scope is one specific Wednesday (Friday + 5 days, Monday + 2 days).
1. A release qualifies only if a source the agent actually saw places its ship date on that Wednesday.
2. A monthly solicitation roundup nominates; it never confirms.
3. Conflicting dates (for example a publisher listing showing the next Wednesday) mean unconfirmed, which means excluded. There is no "include and mark unconfirmed" path.
4. A gate (`release-date-check.md`) makes the agent tabulate title | date seen | source | equals target? and delete every "no" before composing. Short lists are correct.

## News brief (Saturday)
Scope is a rolling 7-day window computed by `date -d "7 days ago"`.
1. A story qualifies only with a dated event on or after WINDOW START that the agent saw.
2. An older saga qualifies only through a NEW dated development inside the window (ruling, filing, official statement, cast/crew change, cancellation, a named person's new on-record reaction).
3. "Remains a cloud over...", analysis recycling old facts, undated rumors, and solicitation-derived "creative team returns" items do not qualify.
4. The STEP 3B gate tabulates story | event | date | on/after WINDOW START and deletes every "no".

## Why these are strict
The 2026-09-12 Saturday prompt allowed "still being discussed this week" on editorial judgment. On 2026-12-12 it sent an undated Warner Bros. Discovery–Paramount merger item that the agent itself described as unconfirmed for the week. The Friday prompt had the mirror-image flaw: "exclude if unconfirmed" in one step and "include and mark unconfirmed" in another, which let a Wonder Woman #40 listing with a conflicting 12/23 date into the 12/16 brief.
