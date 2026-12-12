# Routine sandbox constraints — what a prompt can and cannot do

Reference only (not included in any prompt). Established by live tests 2026-08-28 and 2026-09-01.

- **Egress is a blanket allowlist.** From inside a routine, `WebFetch` and `curl` fail with `EGRESS_BLOCKED` / 403 for essentially every domain. Allowed: `api.anthropic.com` and package registries (npm, PyPI, crates.io, Go proxy). Comics sites, Wikipedia, google.com, reddit all fail.
- **`WebSearch` works** because it is served by an internal API. It returns text snippets only: no page bodies, no images or files, no engagement numbers, and snippets are often undated.
- **Allowed tools are `["Bash", "WebSearch"]`** plus the Gmail connector. `WebFetch` was removed on purpose so the agent stops retrying it.
- **No file mounts, no repo source.** A routine cannot read this workspace; the prompt must be self-contained. Anything needing real network access (cover art, page images) must run locally, not as a routine.
- **Search budget matters.** A version that told the agent to search each title burned 45+ searches without finishing. Budgets in the prompts (10-20 calls) are a fix, not a preference.
- **Exact ship dates need retailer listings.** Comics solicit by month and ship weekly, so a monthly roundup nominates titles but never confirms a Wednesday. Example query: `site:shop.thirdeyecomics.com "Release Date: MM/DD/YYYY"`.
- **Gmail send tool has no display-name field.** The inbox sender name is the connected account's name; only the body is in character.
