# Routine lifecycle — edit, build, check, push, log

The unit of work is one routine change. Every change walks these stages in order; nothing moves on until the stage's check passes.

## Inputs
- Working: `routines/<name>/prompt.md` (the routine being changed)
- Reference: `_shared/*.md` fragments it includes; `_shared/date-rules.md` for the rules a change must respect

## Process
1. Edit `routines/<name>/prompt.md` or the shared fragment. Fixing a shared fragment changes every routine that includes it.
2. Run `python3 -I _tools/build.py` from the workspace root. It writes `build/<name>.txt` and `build/<name>.check.md`.
3. Open `build/<name>.check.md`. First line must be `pass`. On `fail: ...` fix the prompt and rebuild.
4. Push: `RemoteTrigger update` with `body.job_config.ccr.events[0].data.message.content` set to the full text of `build/<name>.txt` (send the whole `job_config.ccr` structure that `get` returns, with only that text changed). Confirm in the response that `derived_state.prompt` shows the new text.
5. Append one line to `history/changelog.md` and set `live_synced:` in the routine's `CONTEXT.md`.
6. Commit and push this repo.

## Outputs
`build/<name>.txt` (paste-ready prompt) and `build/<name>.check.md` (verdict).

## Check
`build/<name>.check.md` first line is `pass`; after step 4, `get` returns the same text as the build file. Next scheduled run is the first real test: read it with `RemoteTrigger list_runs` / `get_run_log` and the sent email in Gmail.
