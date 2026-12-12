# Changelog — routine changes, newest first

One line per change. Format: date · routine · what · why.

- 2026-12-12 · all three · moved prompts into this ICM workspace (shared fragments, build + check script) · prompts were copy-pasted across three files and the same date-rule bug had to be fixed three times.
- 2026-12-12 · friday, monday · strict ship-date rule: unconfirmed or conflicting dates are excluded (no "mark and include"); added STEP 5B / 6B date-check gate; no-buzz solicitation-only items dropped from tiers · 12/11 brief listed Wonder Woman #40 despite DC's own listing showing 12/23.
- 2026-12-12 · saturday-news · strict dated-event window (WINDOW START via `date -d "7 days ago"`), STEP 3B gate, no solicitation roundups, no "could not confirm" items · 12/12 email carried a stale WBD–Paramount merger item.
- 2026-09-12 · saturday-news · created; same day: tightened search budget (test run used ~65 searches), loosened recency to editorial judgment (later reversed 2026-12-12), added Central-hour-aware greeting with Alfred-Pennyworth-style morning variant.
- 2026-09-01 · all · egress test confirmed blanket allowlist (see `_shared/sandbox-constraints.md`); throwaway test routine `trig_01G1mpVL35RnsCuzhzAWNYrF` is disabled and safe to delete from the routines page.
- 2026-08-28 · friday, monday · created. Same day: removed `WebFetch` from allowed tools, added a ~10-20 search budget, required exact ship-date confirmation. Verified: a test run finished in ~3 minutes with a 9-item brief and excluded 4 titles that solicited for September but ship other Wednesdays.
