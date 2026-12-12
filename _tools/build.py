#!/usr/bin/env python3
"""Assemble each routine's live prompt and check it.

Run from the workspace root:  python3 -I _tools/build.py

For every routines/<name>/prompt.md:
  - resolve `{{include: relative/path.md}}` lines (path is relative to the prompt file)
  - write build/<name>.txt  (the exact text to paste into the live routine)
  - write build/<name>.check.md  (first line `pass` or `fail: <why>`)

Exit code 1 if any routine fails its check. Standard library only.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INCLUDE = re.compile(r"^\{\{include:\s*(.+?)\s*\}\}\s*$")

# Every routine prompt must contain these (regex, label).
REQUIRED = [
    (r"STEP \d+B", "a date-check gate step (STEP nB)"),
    (r"SEND \(not draft\)", "an explicit SEND (not draft) step"),
    (r"twoheadednerd@gmail\.com", "the recipient address"),
    (r"M\.A\.C\.H\.O\.", "the M.A.C.H.O. persona"),
    (r"WebSearch", "the WebSearch-only constraint"),
]
# No assembled prompt may still contain these.
FORBIDDEN = [
    (r"\{\{", "an unresolved {{include}} marker"),
    (r"date not fully confirmed", "the old 'include unconfirmed and mark it' escape"),
    (r"WebFetch\(", "a WebFetch call (blocked in the routine sandbox)"),
]


def assemble(path: Path) -> str:
    out = []
    for line in path.read_text().splitlines():
        m = INCLUDE.match(line)
        if m:
            target = (path.parent / m.group(1)).resolve()
            if not target.is_file():
                raise FileNotFoundError(f"{path}: include not found: {m.group(1)}")
            out.append(target.read_text().rstrip("\n"))
        else:
            out.append(line)
    return "\n".join(out).rstrip("\n") + "\n"


def check(text: str) -> list:
    problems = []
    for pat, label in REQUIRED:
        if not re.search(pat, text):
            problems.append(f"missing {label}")
    for pat, label in FORBIDDEN:
        if re.search(pat, text):
            problems.append(f"contains {label}")
    return problems


def main() -> int:
    (ROOT / "build").mkdir(exist_ok=True)
    failed = 0
    for prompt in sorted((ROOT / "routines").glob("*/prompt.md")):
        name = prompt.parent.name
        try:
            text = assemble(prompt)
            problems = check(text)
        except FileNotFoundError as e:
            text, problems = "", [str(e)]
        (ROOT / "build" / f"{name}.txt").write_text(text)
        verdict = "pass" if not problems else "fail: " + "; ".join(problems)
        (ROOT / "build" / f"{name}.check.md").write_text(
            f"{verdict}\n\nroutine: {name}\nchars: {len(text)}\n"
        )
        print(f"{name:15} {verdict}  ({len(text)} chars)")
        failed += bool(problems)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
