#!/usr/bin/env python3
"""Monthly rotation for Daily.md + System/Log.md (CLAUDE.md §7 "Monthly add").

Moves entries older than 30 days into Archive/<Surface> archive/YYYY-MM.md,
grouped by entry month, order preserved (newest-first within each archive file,
matching the live files). Live files keep their preamble + recent entries.

Usage: python3 .scripts/rotate.py [--dry-run]
Run on the first report run on/after the 5th of each month, and whenever
`lint vault` raises `rotation-overdue`. Idempotent.
"""
import datetime
import os
import re
import sys

VAULT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CUTOFF = (datetime.date.today() - datetime.timedelta(days=30)).isoformat()
DRY = "--dry-run" in sys.argv

SURFACES = [
    # (live file, entry-start regex with date group, archive dir)
    ("Daily.md", re.compile(r"^## (\d{4}-\d{2}-\d{2})"), "Archive/Daily archive"),
    ("System/Log.md", re.compile(r"^## \[(\d{4}-\d{2}-\d{2})"), "Archive/Log archive"),
]


def rotate(live: str, pat: re.Pattern, arch_dir: str):
    path = os.path.join(VAULT, live)
    if not os.path.exists(path):
        print(f"{live}: not found — skipped")
        return
    lines = open(path, encoding="utf-8").read().splitlines(keepends=True)

    # split into preamble + entries (entry = header line to next header)
    preamble, entries, cur, cur_date = [], [], None, None
    for ln in lines:
        m = pat.match(ln)
        if m:
            if cur is not None:
                entries.append((cur_date, cur))
            cur, cur_date = ln, m.group(1)
        elif cur is None:
            preamble.append(ln)
        else:
            cur += ln
    if cur is not None:
        entries.append((cur_date, cur))

    keep = [(d, e) for d, e in entries if d >= CUTOFF]
    move = [(d, e) for d, e in entries if d < CUTOFF]
    if not move:
        print(f"{live}: nothing older than {CUTOFF} — no rotation needed")
        return

    by_month = {}
    for d, e in move:
        by_month.setdefault(d[:7], []).append(e)

    print(f"{live}: keeping {len(keep)}, moving {len(move)} entries "
          f"({', '.join(f'{m}: {len(v)}' for m, v in sorted(by_month.items()))})")
    if DRY:
        return

    os.makedirs(os.path.join(VAULT, arch_dir), exist_ok=True)
    for month, blocks in sorted(by_month.items()):
        apath = os.path.join(VAULT, arch_dir, f"{month}.md")
        new_file = not os.path.exists(apath)
        with open(apath, "a", encoding="utf-8") as f:
            if new_file:
                f.write(f"# {live} archive — {month}\n\n"
                        f"> Rotated out of /{live} (entries >30d old; CLAUDE.md §7 monthly rotation). "
                        f"Newest-first, order as lived. Historical — read only if referenced.\n\n")
            f.write("".join(blocks))
        print(f"  → {arch_dir}/{month}.md ({'new' if new_file else 'appended'})")

    with open(path, "w", encoding="utf-8") as f:
        f.write("".join(preamble) + "".join(e for _, e in keep))
    print(f"  {live} rewritten: {len(keep)} entries kept")


if __name__ == "__main__":
    for live, pat, arch in SURFACES:
        rotate(live, pat, arch)
