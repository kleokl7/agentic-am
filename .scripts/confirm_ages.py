#!/usr/bin/env python3
"""C4 edge trigger for `[confirm:]` markers, computed mechanically (System/Watchboard.md).

Retrieval agents tend to read "crossed since the last sync" as "older than the
limit", so the main thread computes this instead of the agents.

Usage: python3 .scripts/confirm_ages.py --since YYYY-MM-DD [--today YYYY-MM-DD]
  --since = the date of the last sweep-bearing sync (last_run_ts).
Prints, per active client with a Deliverables.md: markers that crossed 1× or 2×
the blocker limit since --since (C4 trips), the carried count, and the markers
past 3× (retire candidates → `[unconfirmed since …]` + one Decide: task).
A marker's age is the git-blame date of its line, so the vault must be a git repo;
a Deliverables.md not yet committed is reported, not aged. Read-only.
"""
import argparse
import datetime
import os
import re
import subprocess
import sys

VAULT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(VAULT, ".scripts"))
import lint_rules  # noqa: E402


def blocker_limits():
    """{client: blocker limit in days} for active roster rows with a number."""
    out, in_table = {}, False
    for ln in open(os.path.join(VAULT, "System/ClientRoster.md"), encoding="utf-8"):
        if ln.startswith("## "):
            in_table = ln.strip() == "## Active clients"
        m = re.match(r"\|\s*([^|]+?)\s*\|\s*active[^|]*\|\s*(\w+)\s*/\s*(\w+)\s*/\s*(\w+)\s*\|", ln)
        if in_table and m and m.group(3).isdigit():
            out[re.sub(r"[*\[\]]", "", m.group(1)).strip()] = int(m.group(3))
    return out


def blamed_lines(path):
    raw = subprocess.run(["git", "blame", "--line-porcelain", path], cwd=VAULT,
                         capture_output=True, text=True, check=True).stdout
    rows, cur = [], None
    for ln in raw.splitlines():
        if ln.startswith("author-time "):
            cur = datetime.date.fromtimestamp(int(ln.split()[1]))
        elif ln.startswith("\t"):
            rows.append((cur, ln[1:]))
    return rows


def main():
    ap = argparse.ArgumentParser(description="C4 edge trigger for `[confirm:]` markers in each "
                                             "active client's Deliverables.md (read-only).")
    ap.add_argument("--since", required=True, help="date of the last sweep-bearing sync (last_run_ts), YYYY-MM-DD")
    ap.add_argument("--today", default=datetime.date.today().isoformat(), help="YYYY-MM-DD; default today")
    a = ap.parse_args()
    since, today = datetime.date.fromisoformat(a.since), datetime.date.fromisoformat(a.today)
    for client, limit in sorted(blocker_limits().items()):
        path = f"{client}/Deliverables/Deliverables.md"
        if not os.path.exists(os.path.join(VAULT, path)):
            continue
        buckets = {"cross1": [], "cross2": [], "carried": [], "retire": [], "fresh": []}
        try:
            rows = blamed_lines(path)
        except (subprocess.CalledProcessError, OSError):
            print(f"## {client} — `{path}` is not in git yet: no marker ages (commit the run first)\n")
            continue
        for no, (d, line) in enumerate(rows, 1):
            for m in re.finditer(r"\[confirm:([^\]]*)", line):
                kind = lint_rules.classify_marker((today - d).days, (since - d).days, limit)
                buckets[kind].append(f"L{no} ({(today - d).days}d): {m.group(1).strip()[:90]}")
        print(f"## {client} — blocker limit {limit}d")
        print(f"- C4 trips: crossed 1× {len(buckets['cross1'])} · crossed 2× {len(buckets['cross2'])}")
        for k in ("cross1", "cross2"):
            for item in buckets[k]:
                print(f"  - {k}: {item}")
        print(f"- carried open questions: {len(buckets['carried'])} · inside the limit: {len(buckets['fresh'])}")
        print(f"- retire candidates (> {3 * limit}d): {len(buckets['retire'])}")
        for item in buckets["retire"]:
            print(f"  - {item}")
        print()


if __name__ == "__main__":
    main()
