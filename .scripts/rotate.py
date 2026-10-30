#!/usr/bin/env python3
"""Rotation for System/Log.md (14 days) — CLAUDE.md §7 "Rotation".

Moves entries older than each surface's window into Archive/<Surface> archive/YYYY-MM.md,
grouped by entry month, order preserved (newest-first within each archive file,
matching the live files). Live files keep their preamble + recent entries.

Usage: python3 .scripts/rotate.py [--dry-run]
Run whenever lint raises rotation-overdue (Log: any sync). Idempotent. A rotation
into an existing archive file merges and re-sorts it newest-first, and a rerun after
a crash between the two writes adds no duplicate.
"""
import argparse
import datetime
import os
import re
import sys

VAULT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DRY = False  # set by main() from --dry-run

SURFACES = [
    # (live file, entry-start regex with date group, archive dir, keep-days)
    ("System/Log.md", re.compile(r"^## \[(\d{4}-\d{2}-\d{2})"), "Archive/Log archive", 14),
]
STAMP_RE = re.compile(r"^## \[(\d{4}-\d{2}-\d{2})(?:[ T](\d{2}:\d{2}))?")


def read_text(path: str) -> str:
    with open(path, encoding="utf-8") as f:
        return f.read()


def split_entries(text: str, pat: re.Pattern):
    """Split a log file into its preamble and (date, block) entries, header line to next header."""
    preamble, entries, cur, cur_date = [], [], None, None
    for ln in text.splitlines(keepends=True):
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
    return preamble, entries


def newest_first(blocks):
    """Sort entry blocks newest-first by their `## [YYYY-MM-DD HH:MM]` stamp; ties keep their order."""
    def key(block):
        m = STAMP_RE.match(block)
        return (m.group(1), m.group(2) or "") if m else ("", "")
    return sorted(blocks, key=key, reverse=True)


def write_atomic(path, text):
    """Write the whole text to a temp file beside `path`, then swap it in: a run that stops
    part way leaves the old file whole (an archive month runs to ~0.5 MB)."""
    tmp = path + ".rotate-tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, path)


def rotate(live: str, pat: re.Pattern, arch_dir: str, keep_days: int):
    cutoff = (datetime.date.today() - datetime.timedelta(days=keep_days)).isoformat()
    path = os.path.join(VAULT, live)
    if not os.path.exists(path):
        print(f"{live}: not found — skipped")
        return
    preamble, entries = split_entries(read_text(path), pat)

    keep = [(d, e) for d, e in entries if d >= cutoff]
    move = [(d, e) for d, e in entries if d < cutoff]
    if not move:
        print(f"{live}: nothing older than {cutoff} ({keep_days}d) — no rotation needed")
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
        if new_file:
            header = (f"# {live} archive — {month}\n\n"
                      f"> Rotated out of /{live} (entries >{keep_days}d old; CLAUDE.md §7 rotation). "
                      f"Newest-first, order as lived. Historical — read only if referenced.\n\n")
            older = []
        else:
            head_lines, old_entries = split_entries(read_text(apath), pat)
            header, older = "".join(head_lines), [e for _, e in old_entries]
        # A run that stopped between the archive write and the Log rewrite moves the same
        # batch again: an entry already in the archive, byte for byte, is kept once.
        merged, seen = [], set()
        for b in blocks + older:
            b = b if b.endswith("\n") else b + "\n"
            if b not in seen:
                seen.add(b)
                merged.append(b)
        write_atomic(apath, header + "".join(newest_first(merged)))
        print(f"  → {arch_dir}/{month}.md ({'new' if new_file else 'merged newest-first'})")

    write_atomic(path, "".join(preamble) + "".join(e for _, e in keep))
    print(f"  {live} rewritten: {len(keep)} entries kept")


def main(argv=None) -> int:
    global DRY
    parser = argparse.ArgumentParser(description="Rotate System/Log.md entries older than 14 days "
                                                 "into Archive/Log archive/YYYY-MM.md.")
    parser.add_argument("--dry-run", action="store_true", help="report what would move; write nothing")
    DRY = parser.parse_args(argv).dry_run
    for live, pat, arch, days in SURFACES:
        rotate(live, pat, arch, days)
    return 0


if __name__ == "__main__":
    sys.exit(main())
