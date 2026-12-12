#!/usr/bin/env python3
"""Re-sort an entity file's Timeline section newest-first (stable) + bump last_updated.

Usage: python3 .scripts/resort_timeline.py <file.md> [<file.md> ...]
Mechanical fix per Schemas.md "Lint vault" (direct-write class). Date key per entry:
the leading date or earliest fallback in the entry's first line (handles "X to Y" ranges);
month-only dates (YYYY-MM) sort as the 1st. Stable: same-key entries keep order.
"""
import re
import sys
import datetime

TODAY = datetime.date.today().isoformat()
DATE_RE = re.compile(r"\d{4}-\d{2}(?:-\d{2})?")
HEADING_RE = re.compile(r"^(#{2,3} Timeline\s*)$", re.M)


LEAD_RE = re.compile(r"-\s+\**\s*(\d{4}-\d{2}(?:-\d{2})?)")


def entry_key(block: str):
    first_line = block.splitlines()[0]
    # A Timeline entry's date is the one it OPENS with. Dates further into the line
    # belong to the prose — a contract end, a return-from-leave, a target. Taking
    # max() over the whole line lets an incidentally-mentioned future date hijack
    # the sort key, so this script would declare files "already sorted" that
    # lint.py had just flagged as out of order — and the mechanical-fix class could
    # never converge. Keep this key logic identical to lint.py's timeline_blocks().
    lead = LEAD_RE.match(first_line)
    if lead:
        d = lead.group(1)
        return d if len(d) == 10 else d + "-01"
    dates = DATE_RE.findall(first_line)
    if not dates:
        return None
    return min(d if len(d) == 10 else d + "-01" for d in dates)


def resort(path: str) -> bool:
    with open(path, encoding="utf-8") as f:
        text = f.read()
    m = HEADING_RE.search(text)
    if not m:
        print(f"  !! no Timeline heading in {path}")
        return False
    start = m.end()
    next_heading = re.search(r"^#{1,3} ", text[start:], re.M)
    end = start + next_heading.start() if next_heading else len(text)
    section = text[start:end]

    # split into preamble + entry blocks (entry = line starting "- " to next such line)
    lines = section.splitlines(keepends=True)
    preamble, blocks, cur = [], [], None
    for ln in lines:
        if ln.startswith("- "):
            if cur is not None:
                blocks.append(cur)
            cur = ln
        elif cur is None:
            preamble.append(ln)
        else:
            cur += ln
    if cur is not None:
        blocks.append(cur)

    keyed = [(entry_key(b), i, b) for i, b in enumerate(blocks)]
    undated = [b for k, _, b in keyed if k is None]
    dated = [(k, i, b) for k, i, b in keyed if k is not None]
    ordered = [b for _, _, b in sorted(dated, key=lambda t: (t[0], -t[1]), reverse=True)]
    ordered += undated  # undated entries sink to the bottom, original order

    if ordered == blocks:
        print(f"  ok (already sorted): {path}")
        return False

    new_section = "".join(preamble) + "".join(ordered)
    new_text = text[:start] + new_section + text[end:]
    new_text = re.sub(r"^last_updated: .*$", f"last_updated: {TODAY}", new_text, count=1, flags=re.M)
    with open(path, "w", encoding="utf-8") as f:
        f.write(new_text)
    print(f"  re-sorted: {path}")
    return True


def main(argv=None) -> int:
    import argparse
    parser = argparse.ArgumentParser(description="Re-sort each file's Timeline newest-first "
                                                 "and bump its last_updated (writes the files).")
    parser.add_argument("files", nargs="+", help="entity pages (People/*.md, Companies/*.md)")
    for p in parser.parse_args(argv).files:
        resort(p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
