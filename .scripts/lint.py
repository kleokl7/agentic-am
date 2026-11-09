#!/usr/bin/env python3
"""Mechanical lint checks for the vault (System/Schemas.md "Lint vault").

Prints markdown sections; with `--write` it replaces /System/Vault hygiene.md with
them itself, and the lint step adds the judgment-only checks on top. Deterministic:
every section emits `0 offenders` or an offender list — no soft assertions.
Lint never edits any other file.

Usage: python3 .scripts/lint.py [--date YYYY-MM-DD] [--write]
  --date runs the date-based checks as of that day (the shipped scaffold is frozen at
  2026-06-24: `--date 2026-06-24`). Git and file-age checks still use the real clock.
  --write puts the sections in /System/Vault hygiene.md under a `last_lint:` line and
  prints one summary line (`lint: N checks · N clean · N with offenders`). The Log
  entry quotes that line; a typed "lint ✓" is a soft assertion.
Covers: frontmatter drift, stale verification (entities linked to on-book clients),
broken wiki-links, timeline order, duplicate Timeline sections, missing Source
lines, Inbox age (unprocessed bullets), Index refresh age, Surfaces registry
staleness, the secondary task app's pull age (only when System/Task app.md says
`status: on`), unswept [x], overdue tasks (raw list for triage), rotation-overdue,
file size, roster completeness + threshold cells, frontmatter value catalogues,
run-commit presence, relative-time phrases, stale dated facts, trajectory stale,
delivery-log gap, Log order, unlogged runs, write-claim mismatch (paired by
timestamp), timestamp drift, dead local paths, archived clients left at the vault
root, Watchboard tuning staleness, state-cell bloat, the Index contract (open items
only), un-triaged surfaces older than 14 days, trial rule files past their review
date, the Brief contract (line count and line length), Spend blocks + advice-ledger
integrity.
Excluded by design: the personal-boundary paths (CONFIG), dot-folders.

Set the CONFIG block once for your vault; everything else is schema. The testable
rules live in .scripts/lint_rules.py (tests: .scripts/tests/test_lint_rules.py).
"""
import argparse
import datetime
import glob
import io
import os
import re
import subprocess
import sys

# ---- CONFIG — the only vault-specific values in this file ---------------------
# Personal boundary: paths never read or link-resolved (folder names end with "/").
# Keep them in step with System/CLAUDE.md §2 and .gitignore.
PRIVATE_PATHS = ("Private/", "Quick note.md")
# The internal account: its roster name (System/ClientRoster.md) → its Tasks.md
# heading. It takes no client folder, Deliverables.md or Spend block.
INTERNAL_ACCOUNTS = {"Agency internal": "[Agency internal]"}
# Local folders the rules name that are offline by record: dead-path lint lists
# them as info, not as offenders. Example: ("~/Documents/old-team-brain",).
KNOWN_OFFLINE_PATHS = ()
# The secondary task app (System/Task app.md, optional): a pull older than this,
# while the module is `status: on`, is an offender.
TASK_APP_PULL_MAX_HOURS = 48
# Frontmatter value catalogues (mirror the System/Templates.md schemas).
COMPANY_TYPES = {"client", "prospect", "partner", "competitor", "internal", "tool", "product", "parent"}
COMPANY_STATUS = {"active", "light", "archived", "prospect"}
DELIV_STATUS = {"active", "light", "archived"}
MAX_LIST = 20             # offenders listed per section before "…plus N more"
CELL_CAP = 200            # state-table cells (Schemas "Lint vault")
BRIEF_MAX_LINES = 15
BRIEF_MAX_CARDS = 2
BRIEF_MAX_LINE_CHARS = 280
HYGIENE = "System/Vault hygiene.md"
WINDOW_DAYS = 45          # delivery-log gap trailing window
# -------------------------------------------------------------------------------

VAULT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(VAULT, ".scripts"))
import lint_rules  # noqa: E402

TODAY = datetime.date.today()
NOW = datetime.datetime.now()
DATE_RE = re.compile(r"\d{4}-\d{2}(?:-\d{2})?")
THR_RE = re.compile(r"^(\d+|off)\s*/\s*(\d+|off)\s*/\s*(\d+|off)$", re.I)

REL_STATE = re.compile(
    r"(days?\s+since|\b\d+\s*(?:d|days?|weeks?|months?)\s+ago\b|\bago\b"
    r"|\blast\s+(?:week|month)\b|\brecently\b|\bcurrently\b|\bas of now\b"
    r"|\bthis week\b|\bnext week\b|\bin a few\b|\bsame-day\b)", re.I)
REL_LOG = re.compile(r"(days?\s+since|\b\d+\s*(?:d|days?|weeks?|months?)\s+ago\b)", re.I)
DATED_BLOCKS = ("Health", "Trajectory", "Notes")

FUTURE_WORDS = re.compile(
    r"\b(ends?|ending|expires?|expiry|expiring|due|deadline|exits?|exiting|"
    r"go[- ]?live|goes live|renewal|until|through(?:\s+to)?|by|targeting|"
    r"slated for|scheduled for|effective|starts?|starting)\s*(?:on|at|:|~|about)?\s*$", re.I)
STALE_BLOCKS = ("Scope", "Contract & terms", "Notes", "Trajectory", "Health")
MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
SPELLED = re.compile(
    r"\b(jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})\b", re.I)

STATE_FILES = ("System/ClientRoster.md", "System/Surfaces.md", "System/Watchboard.md", "System/BrainSync.md")


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def read_or_empty(p):
    """A missing surface is reported by the check that owns it — never a crash."""
    return read(p) if os.path.exists(p) else ""


def is_private(path):
    return path.startswith(".") or any(
        path.startswith(pp) if pp.endswith("/") else path == pp for pp in PRIVATE_PATHS)


def fm_field(text, field):
    m = re.search(rf"^{field}:\s*(.+)$", text, re.M)
    return m.group(1).strip().strip('"') if m else None


def plain(name):
    """A roster or heading name without bold or bracket decoration."""
    return name.strip().strip("*").strip().strip("[]").strip()


def is_internal(name, status=""):
    return plain(name) in INTERNAL_ACCOUNTS or "internal" in status


def board_heading(name):
    """The Tasks.md `## …` heading a roster name maps to."""
    return INTERNAL_ACCOUNTS.get(plain(name), name)


def entity_files():
    """Entity pages — `_TEMPLATE.md` and other `_`-prefixed files are schema, not entities."""
    return sorted(f for f in glob.glob("People/*.md") + glob.glob("Companies/*.md")
                  if not os.path.basename(f).startswith("_"))


def timeline_blocks(text):
    """Return list of (key_date, first_line) per timeline entry."""
    m = re.search(r"^#{2,3} Timeline\s*$", text, re.M)
    if not m:
        return []
    section = text[m.end():]
    nxt = re.search(r"^#{1,3} ", section, re.M)
    if nxt:
        section = section[:nxt.start()]
    out = []
    for ln in section.splitlines():
        if ln.startswith("- "):
            # A Timeline entry's date is the one it OPENS with; dates further into the
            # line belong to the prose (a contract end, a target). Taking max() over the
            # whole line fires false `Frontmatter drift` offenders.
            lead = re.match(r"-\s+\**\s*(\d{4}-\d{2}(?:-\d{2})?)", ln)
            if lead:
                d = lead.group(1)
                key = d if len(d) == 10 else d + "-01"
            else:
                dates = DATE_RE.findall(ln)
                key = min((d if len(d) == 10 else d + "-01") for d in dates) if dates else None
            out.append((key, ln[:100]))
    return out


def emit(title, offenders, note=""):
    print(f"## {title}\n")
    if note:
        print(note + "\n")
    if not offenders:
        print("0 offenders.\n")
    else:
        for o in offenders[:MAX_LIST]:
            print(f"- {o}")
        if len(offenders) > MAX_LIST:
            print(f"- …plus {len(offenders) - MAX_LIST} more (rerun with a higher cap or fix in bulk)")
        print()


def blocks(text, names):
    """Yield (block_name, line_no, line) for each line inside the named ## blocks."""
    cur = None
    for i, ln in enumerate(text.splitlines()):
        m = re.match(r"^##\s+(.+?)\s*$", ln)
        if m:
            cur = m.group(1).strip()
            continue
        if cur in names and ln.strip():
            yield cur, i + 1, ln


def dates_in(line):
    """Yield (position, iso_date) for ISO and spelled dates on a line."""
    for m in re.finditer(r"\d{4}-\d{2}-\d{2}", line):
        yield m.start(), m.group(0)
    for m in SPELLED.finditer(line):
        mon = MONTHS[m.group(1)[:3].lower()]
        day = int(m.group(2))
        if not 1 <= day <= 31:
            continue
        try:
            d = datetime.date(TODAY.year, mon, day)
        except ValueError:
            continue
        if (TODAY - d).days > 183:  # a spelled date >6 months back most likely means next year
            try:
                d = datetime.date(TODAY.year + 1, mon, day)
            except ValueError:
                pass
        yield m.start(), d.isoformat()


def parse_utc(value):
    """An ISO timestamp (`Z` allowed) as an aware datetime, or None."""
    try:
        at = datetime.datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
    except ValueError:
        return None
    return at if at.tzinfo else at.replace(tzinfo=datetime.timezone.utc)


def main(argv=None):
    global TODAY
    parser = argparse.ArgumentParser(
        description="Mechanical lint for the vault (System/Schemas.md \"Lint vault\"). "
                    "Prints markdown sections; --write puts them in /System/Vault hygiene.md.")
    parser.add_argument("--date", help="run the date-based checks as of YYYY-MM-DD (default: today)")
    parser.add_argument("--write", action="store_true",
                        help="replace /System/Vault hygiene.md with the sections and print one summary line")
    args = parser.parse_args(argv)
    if args.date:
        try:
            TODAY = datetime.date.fromisoformat(args.date)
        except ValueError:
            print("lint: --date must be YYYY-MM-DD", file=sys.stderr)
            return 2
    os.chdir(VAULT)
    real_stdout = sys.stdout
    if args.write:
        sys.stdout = io.StringIO()   # every emit() below lands in the buffer, then in the file
    try:
        return _run(args, real_stdout)
    finally:
        sys.stdout = real_stdout


def _run(args, real_stdout):
    # ---- roster (parsed once; several checks key off it) --------------------------
    # Column order in ClientRoster.md "## Active clients": Client | Status | thresholds | …
    roster_text = read_or_empty("System/ClientRoster.md")
    roster = {}          # client name -> status cell (lower-cased)
    thresholds = {}      # client name -> raw thresholds cell
    roster_off = []
    in_active_table = False
    for ln in roster_text.splitlines():
        if ln.startswith("## "):
            in_active_table = ln.strip() == "## Active clients"
        m = re.match(r"\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|", ln)
        if in_active_table and m:
            name = m.group(1).strip().strip("*").strip()
            if name and name != "Client" and not set(name) <= {"-", ":", " "}:
                roster[name] = m.group(2).strip().lstrip("*").lower()
                thresholds[name] = m.group(3).strip()
    if not roster:
        roster_off.append("`System/ClientRoster.md` — Active-clients table missing or not parseable (check format)")
    on_book = {n for n, s in roster.items() if s.startswith(("active", "light"))}
    active = {n for n, s in roster.items() if s.startswith("active")}
    clients = {n for n in on_book if not is_internal(n, roster[n])}
    archived_clients = set(lint_rules.archived_client_names(roster_text))

    if not os.path.exists("Tasks.md"):
        roster_off.append("`Tasks.md` missing — the board is the task tracking location")
    tasks = read_or_empty("Tasks.md")

    # ---- 1. frontmatter drift + 2. stale verification (active-linked only) ---------
    # The 90-day bar applies to entities linked to on-book clients: the client pages
    # themselves, and everything wiki-linked from Tasks.md, those Companies pages and
    # their Deliverables files. Archived-client entities are exempt (a weekly "N pages
    # past 90 days" line with no exit is noise).
    linked = set(plain(n).lower() for n in on_book)
    link_sources = ["Tasks.md"] + [f"Companies/{n}.md" for n in on_book] + \
                   [f"{n}/Deliverables/Deliverables.md" for n in on_book]
    for src in link_sources:
        if os.path.exists(src):
            for link in re.findall(r"\[\[([^\]\[]+?)\]\]", read(src)):
                linked.add(link.split("|")[0].split("#")[0].strip().lower())

    # Archived = a Companies page with `status: archived`, or a roster-archived client;
    # a person whose `company:` links one is exempt too.
    archived_names = {n.lower() for n in archived_clients}
    for f in entity_files():
        if not f.startswith("Companies/"):
            continue
        ct = read(f)
        if (fm_field(ct, "status") or "").lower() == "archived":
            archived_names.add(os.path.splitext(os.path.basename(f))[0].lower())
            archived_names.add((fm_field(ct, "name") or "").lower())

    drift, stale_ver = [], []
    for f in entity_files():
        t = read(f)
        lu = fm_field(t, "last_updated")
        lv = fm_field(t, "last_verified")
        tl = [k for k, _ in timeline_blocks(t) if k]
        if lu and tl and max(tl) > lu:
            drift.append(f"`{f}` — last_updated {lu} < newest Timeline entry {max(tl)}")
        base = os.path.splitext(os.path.basename(f))[0].lower()
        nm = (fm_field(t, "name") or "").lower()
        if lv and (base in linked or nm in linked) and not lint_rules.verification_exempt(t, archived_names):
            try:
                d = datetime.date.fromisoformat(lv)
                if (TODAY - d).days > 90:
                    stale_ver.append(f"`{f}` — last_verified {lv} ({(TODAY - d).days}d)")
            except ValueError:
                stale_ver.append(f"`{f}` — unparseable last_verified: {lv}")

    emit("Frontmatter drift (`last_updated` older than newest Timeline entry)", drift)
    emit("Stale verification (`last_verified` > 90 days, entities linked to on-book clients)", stale_ver)

    # ---- 3. broken wiki-links --------------------------------------------------------
    targets = set()
    for path in glob.glob("**/*.md", recursive=True):
        if is_private(path):
            continue
        targets.add(os.path.splitext(os.path.basename(path))[0].lower())
        targets.add(os.path.splitext(path)[0].lower())  # path-style links: [[Folder/Name]]
    for f in entity_files():
        m = re.search(r"^aliases:\s*\[(.*?)\]", read(f), re.M)
        if m:
            for a in m.group(1).split(","):
                targets.add(a.strip().strip('"').strip("'").lower())

    scan = (entity_files() + [p for p in ("Tasks.md", "System/Index.md") if os.path.exists(p)]
            + sorted(glob.glob("*/Deliverables/Deliverables.md")))
    broken = []
    for f in scan:
        for link in re.findall(r"\[\[([^\]\[]+?)\]\]", read(f)):
            name = link.split("|")[0].split("#")[0].strip()
            if name and name.lower() not in targets:
                broken.append(f"`{f}` → `[[{name}]]` — no matching file/alias")
    emit("Broken wiki-links (scope: People, Companies, Tasks.md, System/Index.md, Deliverables)",
         sorted(set(broken)))

    # ---- 4. timeline order + 5. duplicate Timeline sections --------------------------
    order_bad, dup_tl = [], []
    for f in entity_files():
        t = read(f)
        n_tl = len(re.findall(r"^#{2,3} Timeline\s*$", t, re.M))
        if n_tl > 1:
            dup_tl.append(f"`{f}` — {n_tl} Timeline sections")
        keys = [k for k, _ in timeline_blocks(t) if k]
        if any(keys[i] < keys[i + 1] for i in range(len(keys) - 1)):
            order_bad.append(f"`{f}` — out of newest-first order (fix: `python3 .scripts/resort_timeline.py \"{f}\"`)")
    emit("Timeline order (newest-first violated)", order_bad)
    emit("Duplicate Timeline sections (structural drift)", dup_tl)

    # ---- 6. missing Source lines -----------------------------------------------------
    no_src = []
    if os.path.exists("Archive/Tasks Archive.md"):
        block = None
        for ln in read("Archive/Tasks Archive.md").splitlines() + ["- [x] EOF"]:
            if ln.startswith("- [x]"):
                if block and "source" not in block.lower():
                    no_src.append(f"`Archive/Tasks Archive.md` — {block.splitlines()[0][:80]}")
                block = ln
            elif block is not None:
                block += "\n" + ln
    emit("Tasks Archive entries missing a Source line", no_src)

    # ---- 7. Inbox age (unprocessed bullets only) --------------------------------------
    # A bullet marked `✅ ADDED` is processed; `clear inbox` removes processed bullets.
    # HTML comments (the shipped example) are not bullets.
    inbox_off = []
    if os.path.exists("Inbox.md"):
        text = re.sub(r"<!--.*?-->", "", read("Inbox.md"), flags=re.S)
        body = [l for l in text.splitlines()
                if l.strip() and not l.startswith("#") and not l.startswith(">")
                and "✅ ADDED" not in l]
        # The intro paragraph under the H1 is not capture; only bullets count.
        body = [l for l in body if l.lstrip().startswith(("-", "*", "+"))]
        if body:
            age_h = (NOW.timestamp() - os.path.getmtime("Inbox.md")) / 3600
            state = f"{len(body)} unprocessed lines, file untouched {age_h:.0f}h"
            if age_h > 48:
                inbox_off.append(f"`Inbox.md` unprocessed ≥48h — {state} → process inbox")
            else:
                inbox_off.append(f"(info) `Inbox.md` has {state} — not yet 48h")
    emit("Inbox unprocessed ≥48h", inbox_off)

    # ---- 8. Index refresh + 9. Surfaces registry ---------------------------------------
    idx = []
    itxt = read_or_empty("System/Index.md")
    lr = fm_field(itxt, "last_refreshed")
    if not lr:
        m = re.search(r"last_refreshed:\s*(\d{4}-\d{2}-\d{2})", itxt)
        lr = m.group(1) if m else None
    try:
        lr_age = (TODAY - datetime.date.fromisoformat(lr)).days if lr else None
    except ValueError:
        lr_age = None
    if lr_age is None or lr_age > 1:
        idx.append(f"`System/Index.md` last_refreshed {lr or 'missing'} (>24h)")
    emit("System/Index.md `last_refreshed` > 24h", idx)

    surf = []
    stxt = read_or_empty("System/Surfaces.md")
    # `last_confirmed` is required; `client_brains_confirmed` only when the optional
    # client-brain module is set up (the key is present).
    for key, required in (("last_confirmed", True), ("client_brains_confirmed", False)):
        m = re.search(rf"{key}:\s*`?(\d{{4}}-\d{{2}}-\d{{2}})", stxt)
        if m:
            days = (TODAY - datetime.date.fromisoformat(m.group(1))).days
            if days > 7:
                surf.append(f"`System/Surfaces.md` {key} {m.group(1)} ({days}d, >7d) → Friday confirmation due")
        elif required or re.search(rf"{key}:", stxt):
            surf.append(f"`System/Surfaces.md` — no parseable {key}")
    emit("Surfaces.md registry staleness (>7d)", surf)

    # ---- 9b. secondary task app (optional module) --------------------------------------
    # System/Task app.md mirrors Tasks.md into a second app when it says `status: on`.
    # `status: off` (or no file) means there is nothing to check.
    ta_off = []
    ta = read_or_empty("System/Task app.md")
    ta_on = (fm_field(ta, "status") or "off").lower() == "on"
    if ta_on:
        pid = fm_field(ta, "project_id") or ""
        if not pid or "[" in pid:
            ta_off.append("`System/Task app.md` — `project_id` not set; the pull cannot read the app")
        lp = fm_field(ta, "last_pull_utc") or ""
        at = parse_utc(lp) if lp else None
        if not lp:
            ta_off.append("`System/Task app.md` — no `last_pull_utc`: the app was never pulled → `pull task app`")
        elif at is None:
            ta_off.append(f"`System/Task app.md` — unparseable `last_pull_utc`: {lp}")
        else:
            age_h = (datetime.datetime.now(datetime.timezone.utc) - at).total_seconds() / 3600
            if age_h > TASK_APP_PULL_MAX_HOURS:
                ta_off.append(f"`System/Task app.md` — last pull {age_h:.0f}h ago (>{TASK_APP_PULL_MAX_HOURS}h): "
                              f"app-side actions are not in Tasks.md yet → `pull task app`")
    emit("Secondary task app pull age (System/Task app.md, only when `status: on`)", ta_off,
         note="" if ta_on else "Module off (`status: off` or no file) — nothing to check.")

    # ---- 10. unswept [x] + raw overdue list ---------------------------------------------
    done = [l.strip()[:90] for l in tasks.splitlines() if l.strip().startswith("- [x]")]
    emit("Unswept `[x]` in Tasks.md (transient until the next sync's done-sweep)",
         [f"(info) {d}" for d in done] if done else [])

    overdue = []
    for l in tasks.splitlines():
        s = l.strip()
        m = re.match(r"- \[( |/|>)\] .*📅 (\d{4}-\d{2}-\d{2})", s)
        if m and m.group(2) < TODAY.isoformat():
            overdue.append(f"(triage) {s[:110]}")
    emit("Overdue tasks — raw list for stale-detection triage (judgment: Claude)", overdue)

    # ---- 11. rotation overdue + 12. file size -------------------------------------------
    log_text = read_or_empty("System/Log.md")
    rot = []
    dates = re.findall(r"^## \[(\d{4}-\d{2}-\d{2})", log_text, re.M)
    old = [d for d in dates if (TODAY - datetime.date.fromisoformat(d)).days > 14]
    if old:
        rot.append(f"`System/Log.md` — {len(old)} entries >14d old → run `python3 .scripts/rotate.py`")
    emit("Rotation overdue (System/Log.md >14d, any run)", rot)

    big = [f"`{f}` — {os.path.getsize(f) // 1024}KB (>500KB)"
           for f in ("System/Log.md", "Tasks.md") if os.path.exists(f) and os.path.getsize(f) > 500_000]
    emit("File-size warnings", big)

    # ---- 13. roster completeness + threshold cells + frontmatter value catalogues --------
    # Every on-book roster client has a Tasks.md section + folder + Deliverables.md
    # (the internal account takes no folder or Deliverables.md), every active client
    # entity has a roster row, and every on-book row carries parseable thresholds (or
    # its conditions can never trip).
    val_off, thr_off = [], []
    for name in sorted(on_book):
        heading = board_heading(name)
        if not re.search(rf"^## {re.escape(heading)}\s*$", tasks, re.M):
            roster_off.append(f"`Tasks.md` — no `## {heading}` section for on-book client")
        if name in clients:
            if not os.path.isdir(name):
                roster_off.append(f"folder `/{name}/` missing for on-book client {name}")
            if not os.path.exists(f"{name}/Deliverables/Deliverables.md"):
                roster_off.append(f"`{name}/Deliverables/Deliverables.md` missing for on-book client")
        if not THR_RE.match(thresholds.get(name, "")):
            thr_off.append(f"`System/ClientRoster.md` — **{name}** has no parseable thresholds cell "
                           f"(`silence / blocker / reply`); its conditions can never trip")

    for f in entity_files():
        if not f.startswith("Companies/"):
            continue
        t = read(f)
        if fm_field(t, "type") == "client" and fm_field(t, "status") in ("active", "light"):
            if fm_field(t, "book"):  # other-AM accounts (book: other-am) are exempt
                continue
            nm = fm_field(t, "name") or os.path.splitext(os.path.basename(f))[0]
            if nm not in roster:
                roster_off.append(f"`{f}` — on-book client entity with no ClientRoster row (onboard, archive, or mark `book: other-am`)")
    emit("Roster completeness (on-book client ↔ Tasks section + folder + Deliverables + roster row)",
         roster_off)
    emit("Threshold cells (every on-book roster row carries `silence / blocker / reply`)", thr_off)

    for f in glob.glob("Companies/*.md"):
        if os.path.basename(f).startswith("_"):
            continue
        t = read(f)
        ty, st = fm_field(t, "type"), fm_field(t, "status")
        if ty and ty not in COMPANY_TYPES:
            val_off.append(f"`{f}` — type `{ty}` not in catalogue {sorted(COMPANY_TYPES)}")
        if st and st not in COMPANY_STATUS:
            val_off.append(f"`{f}` — status `{st}` not in catalogue {sorted(COMPANY_STATUS)}")
    for f in glob.glob("*/Deliverables/Deliverables.md"):
        st = fm_field(read(f), "status")
        if st and st not in DELIV_STATUS:
            val_off.append(f"`{f}` — status `{st}` not in catalogue {sorted(DELIV_STATUS)}")
    emit("Frontmatter value drift (off-catalogue type/status)", val_off)

    # ---- 14. run-commit presence ---------------------------------------------------------
    rc = []
    try:
        last = subprocess.run(["git", "log", "-1", "--format=%ci %s"],
                              capture_output=True, text=True, check=True).stdout.strip()
        top = re.search(r"^## \[(\d{4}-\d{2}-\d{2} \d{2}:\d{2})\]", log_text, re.M)
        if top and last[:16] < top.group(1):
            rc.append(f"last commit ({last[:60]}) predates the top System/Log.md entry ({top.group(1)}) → run-commit missing")
    except Exception as e:  # noqa: BLE001
        rc.append(f"git unavailable or no repo: {e}")
    emit("Run-commit presence (git baseline for the between-run diff)", rc)

    # ---- 15. relative-time phrases in Deliverables blocks ---------------------------------
    rel_off = []
    for f in sorted(glob.glob("*/Deliverables/Deliverables.md")):
        for blk, no, ln in blocks(read(f), DATED_BLOCKS):
            probe = re.sub(r'[“”"]([^“”"]{0,400})[“”"]', ' ', ln)  # quotes are exempt
            m = (REL_LOG if blk == "Notes" else REL_STATE).search(probe)
            if m:
                rel_off.append(f"`{f}`:{no} `## {blk}` — relative time `{m.group(0)}` → store `YYYY-MM-DD`: {ln.strip()[:80]}")
    emit("Relative-time phrases in Deliverables Health/Trajectory/Notes (frozen-counter risk)",
         rel_off,
         note="Absolute dates only (CLAUDE.md §8). Age is computed at read time, never stored.")

    # ---- 16. stale dated facts ------------------------------------------------------------
    stale_facts = []
    for f in sorted(glob.glob("*/Deliverables/Deliverables.md")):
        for blk, no, ln in blocks(read(f), STALE_BLOCKS):
            if "[confirm:" in ln.lower() or "[unconfirmed since" in ln.lower():
                continue  # an open or retired marker already names the unresolved fact
            if lint_rules.is_dated_entry(ln):
                # A dated log bullet is history as of its own date, not an assertion; its
                # later dates would otherwise bury the live field lines in triage noise.
                continue
            for pos, iso in sorted(dates_in(ln)):
                if iso > TODAY.isoformat():
                    continue
                lead = re.sub(r"[\s*_`(\[]+$", " ", ln[max(0, pos - 40):pos])
                if FUTURE_WORDS.search(lead):
                    stale_facts.append(
                        f"(triage) `{f}`:{no} `## {blk}` — `{iso}` has passed: {ln.strip()[:90]}")
                    break
    emit("Stale dated facts (passed date still written forward; §8 stale-fact guard)",
         stale_facts,
         note="Resolve each: happened / moved / silently overdue. Unresolvable → `[confirm: …]` + a `Decide:` task.")

    # ---- 16b. trajectory stale -------------------------------------------------------------
    scoped = lint_rules.message_scoped_clients(roster_text)
    if scoped is None:
        traj_off = ["`System/ClientRoster.md` — no `Msgs` column in the Active-clients table, "
                    "so the trajectory check cannot run"]
    else:
        traj = {}
        for name in scoped:
            if name in active and name in clients:
                dp = f"{name}/Deliverables/Deliverables.md"
                traj[name] = read(dp) if os.path.exists(dp) else None
        traj_off = lint_rules.trajectory_offenders(traj, TODAY)
    emit("Trajectory stale (message-scoped client: no `## Trajectory`, or `as-of` > 30 days)", traj_off)

    # ---- 17. delivery-log gap --------------------------------------------------------------
    cut = (TODAY - datetime.timedelta(days=WINDOW_DAYS)).isoformat()
    archive_done = {}
    if os.path.exists("Archive/Tasks Archive.md"):
        client = None
        for ln in read("Archive/Tasks Archive.md").splitlines():
            h = re.match(r"^#\s+(.+?)\s*$", ln)
            if h:
                client = h.group(1).strip()
            m = re.match(r"^-\s*\[x\]\s*(.+?)\s*✅\s*(\d{4}-\d{2}-\d{2})", ln)
            # An own task (ask, chase, confirm, …) is never a delivery and owes no row.
            if m and client and m.group(2) >= cut and not lint_rules.is_own_task(m.group(1)):
                archive_done.setdefault(client, []).append((m.group(2), m.group(1)))

    deliv_dates = {}
    for f in sorted(glob.glob("*/Deliverables/Deliverables.md")):
        name = f.split("/")[0]
        t = read(f)
        m = re.search(r"^##\s+Delivery log\s*$", t, re.M)
        if not m:
            continue
        sec = t[m.end():]
        nxt = re.search(r"^##\s+", sec, re.M)
        if nxt:
            sec = sec[:nxt.start()]
        deliv_dates[name] = set(re.findall(r"\d{4}-\d{2}-\d{2}", sec))

    gap = []
    for client, items in sorted(archive_done.items()):
        if client not in deliv_dates:
            continue  # no Deliverables.md (the internal account) — not a gap
        logged = deliv_dates[client]
        near = []
        for d, title in items:
            dd = datetime.date.fromisoformat(d)
            window = {(dd + datetime.timedelta(days=k)).isoformat() for k in range(-3, 4)}
            if not (window & logged):
                near.append((d, title))
        if len(items) >= 3 and not logged:
            gap.append(f"**{client}** — {len(items)} Done in {WINDOW_DAYS}d, Delivery log EMPTY → backfill")
        for d, title in near[:5]:
            gap.append(f"(triage) **{client}** — Done {d} `{title[:70]}` has no Delivery log row within ±3d")
    emit(f"Delivery-log gap (archived Done vs Delivery log, trailing {WINDOW_DAYS}d)",
         gap,
         note="Deliveries get a row at sweep time (§4). Internal admin does not — Claude judges each triage line.")

    # ---- 18. System/Log.md newest-first order -----------------------------------------------
    log_order = []
    stamps = re.findall(r"^##\s+\[(\d{4}-\d{2}-\d{2})(?:\s+(\d{2}:\d{2}))?", log_text, re.M)
    for i in range(len(stamps) - 1):
        (d1, t1), (d2, t2) = stamps[i], stamps[i + 1]
        if d1 < d2 or (d1 == d2 and t1 and t2 and t1 < t2):
            log_order.append(f"`System/Log.md` — entry {d1} {t1} sits above newer entry {d2} {t2}")
    emit("System/Log.md order (newest-first violated — corrupts every later `last_run_ts`)", log_order)

    # ---- 19. unlogged runs + 20. write-claim mismatch (paired by timestamp) ------------------
    # One commit per run. The top entry pairs with the `run:` commit whose subject carries
    # the same `YYYY-MM-DD HH:MM` (the shell-clock rule makes them identical), falling
    # back to the nearest `run:` commit within 5 minutes of the header. A vault with no
    # `run:` commits yet (a fresh clone) has nothing to pair.
    unlogged, claim = [], []
    try:
        out = subprocess.run(
            ["git", "log", "--since=45.days", "--format=%H\t%cs\t%ai\t%s"],
            capture_output=True, text=True, check=True).stdout.strip().splitlines()
        archived = "".join(read(f) for f in sorted(glob.glob("Archive/Log archive/*.md")))
        logged_dates = set(re.findall(r"^##\s+\[(\d{4}-\d{2}-\d{2})", log_text + archived, re.M))
        commits = [l.split("\t", 3) for l in out if l.count("\t") >= 3]
        run_commits = [c for c in commits if c[3].startswith("run:")]
        for h, cdate, adate, subj in run_commits:
            if cdate not in logged_dates:
                unlogged.append(f"commit `{h[:8]}` {cdate} `{subj[:60]}` — no `/System/Log.md` entry for that date")

        top = re.search(r"^##\s+\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2})[^\]]*\](.*?)(?=^##\s+\[|\Z)",
                        log_text, re.M | re.S)
        if top and run_commits:
            stamp = top.group(1)
            w = re.search(r"^\s*[-*]?\s*\*{0,2}writes\*{0,2}\s*(?:\([^)]*\))?\s*:\s*(.+)$", top.group(2), re.M | re.I)
            paired = [c for c in run_commits if c[3].rstrip().endswith(stamp)]
            if not paired:
                want = datetime.datetime.fromisoformat(stamp.replace(" ", "T"))
                near = []
                for c in run_commits:
                    at = datetime.datetime.fromisoformat(c[2][:19])
                    if abs((at - want).total_seconds()) <= 300:
                        near.append(c)
                paired = near[:1]
            if not w:
                claim.append(f"(info) top Log entry [{stamp}] has no `Writes:` list — every entry carries one")
            elif not paired:
                claim.append(f"top Log entry [{stamp}] has no `run:` commit within 5 minutes of its header → run-commit missing or timestamp drift")
            elif "none" not in w.group(1).strip().lower()[:6]:
                head = paired[0][0]
                files = [f for f in subprocess.run(
                    ["git", "show", "--name-only", "--format=", "-z", head],
                    capture_output=True, text=True, check=True).stdout.split("\0") if f.strip()]
                for path in re.findall(r"`([^`]+\.(?:md|css|json|py|html))`", w.group(1)):
                    if not any(path.strip("/") in f for f in files):
                        claim.append(f"write-claim mismatch — `{path}` claimed in Log [{stamp}] but absent from commit `{head[:8]}`")
    except Exception as e:  # noqa: BLE001
        unlogged.append(f"git unavailable: {e}")
    emit("Unlogged runs (git `run:` commit with no /System/Log.md entry)", unlogged)
    emit("Write-claim mismatch (top Log `Writes:` vs its `run:` commit, paired by timestamp)", claim)

    # ---- 21. timestamp drift ------------------------------------------------------------------
    # CLAUDE.md §3: entry timestamps come from `date` in the shell, never typed. The
    # run-commit subject carries the same value. Trailing window only: a drifted commit
    # older than the window cannot be fixed.
    tdrift = []
    try:
        out = subprocess.run(["git", "log", f"--since={lint_rules.DRIFT_WINDOW_DAYS + 1}.days",
                              "--format=%h\t%ai\t%s"],
                             capture_output=True, text=True, check=True).stdout.strip().splitlines()
        tdrift = lint_rules.drift_offenders(out, TODAY)
    except Exception as e:  # noqa: BLE001
        tdrift.append(f"git unavailable: {e}")
    emit(f"Timestamp drift (`run:` subject time vs commit author time, >5 min, trailing "
         f"{lint_rules.DRIFT_WINDOW_DAYS} days)", tdrift)

    # ---- 21b. dead local paths ------------------------------------------------------------------
    # Rule files and Claude's memory that name a local repo or folder that no longer
    # exists send runs down dead paths. Log and Vault hygiene are history/output, not
    # rules, and are not scanned.
    memory = lint_rules.memory_dir(VAULT, os.environ, os.path.expanduser("~"))
    named = {}
    for f in sorted(glob.glob("System/*.md")):
        if os.path.basename(f) not in ("Log.md", "Vault hygiene.md"):
            named[f] = read(f)
    for f in sorted(glob.glob(os.path.join(memory, "*.md"))):
        named["memory/" + os.path.basename(f)] = read(f)
    dead, dead_info = lint_rules.dead_paths(named, os.path.exists, os.path.expanduser("~"), KNOWN_OFFLINE_PATHS,
                                               os.listdir)
    emit("Dead local paths (System/ rule files + Claude memory)", dead + dead_info)

    # ---- 21c. archived clients left at the vault root ---------------------------------------------
    # An archived client's root folder keeps raising delivery-log and stale-fact triage
    # lines; archiving moves it under /Archive/.
    arch_root = lint_rules.archived_root_folders(sorted(archived_clients), os.path.isdir)
    emit("Archived clients still at the vault root (move to /Archive/)", arch_root)

    # ---- 22. Watchboard tuning staleness -------------------------------------------------------
    wb = "System/Watchboard.md"
    wb_off = []
    if not os.path.exists(wb):
        wb_off.append(f"`{wb}` missing — the sync has no rulebook to read")
    else:
        tuned = re.search(r"last_tuned:\s*`?(\d{4}-\d{2}-\d{2})", read(wb))
        if not tuned:
            wb_off.append(f"`{wb}` — no `last_tuned` date")
        else:
            age = (TODAY - datetime.date.fromisoformat(tuned.group(1))).days
            if age > 14:
                wb_off.append(f"`{wb}` — thresholds untuned for {age} days (last {tuned.group(1)}); the Friday pass has been skipped")
    emit("Watchboard tuning staleness (>14d)", wb_off)

    # ---- 23. state-cell bloat --------------------------------------------------------------------
    # State files hold state. A cell of thousands of characters is run history in
    # disguise; history belongs in the Log or a Timeline.
    cell_off = []
    for f in STATE_FILES:
        if not os.path.exists(f):
            continue
        for no, ln in enumerate(read(f).splitlines(), 1):
            if not ln.startswith("|"):
                continue
            for cell in ln.strip().strip("|").split("|"):
                c = cell.strip()
                if len(c) > CELL_CAP:
                    cell_off.append(f"`{f}`:{no} — cell is {len(c)} chars (cap {CELL_CAP}): {c[:60]}…")
    emit(f"State-cell bloat (table cells over {CELL_CAP} chars in roster / Surfaces / Watchboard / BrainSync)", cell_off)

    # ---- 23b. the Index contract ---------------------------------------------------------------
    # The Index is a dashboard of open cross-client items. Paid invoices and run
    # history belong in their canonical homes, which already hold them.
    emit(f"Index contract (open items only · cells ≤ {lint_rules.INDEX_CELL_CAP} chars · bullets ≤ "
         f"{lint_rules.INDEX_BULLET_CAP} chars · no resolved rows)",
         lint_rules.index_offenders(read_or_empty("System/Index.md")))

    # ---- 23c. un-triaged surfaces older than 14 days -------------------------------------------
    emit("Un-triaged surfaces older than 14 days (decide at the Friday pass)",
         lint_rules.untriaged_aging(read_or_empty("System/Surfaces.md"), TODAY))

    # ---- 23d. trial rule files past their review date ------------------------------------------
    emit("Trial reviews overdue (`status: trial` with a passed `review:` date)",
         lint_rules.overdue_reviews({f: read(f) for f in sorted(glob.glob("System/*.md"))}, TODAY))

    # ---- 24. the Brief contract ------------------------------------------------------------------
    # The Brief is the `> [!brief]` callout above the first `## Client` heading in Tasks.md
    # (optionally under a `## Brief` heading so it folds in Obsidian), replaced on the
    # day's first sync. ≤ 15 lines of ≤ 280 characters, ≤ 2 💡 lines each citing a ledger id,
    # coverage line last.
    brief_off = []
    card_ids = []
    brief_lines = []
    for ln in tasks.splitlines():
        if ln.strip() == "## Brief":
            continue
        if ln.startswith("## "):
            break
        if ln.startswith(">"):
            brief_lines.append(ln)
    if not brief_lines:
        brief_off.append("(info) no `> [!brief]` callout at the top of Tasks.md — the next sync writes it")
    else:
        if not brief_lines[0].lower().startswith("> [!brief]"):
            brief_off.append(f"`Tasks.md` — top callout is not `> [!brief]`: {brief_lines[0][:60]}")
        if len(brief_lines) > BRIEF_MAX_LINES:
            brief_off.append(f"`Tasks.md` — Brief is {len(brief_lines)} lines (max {BRIEF_MAX_LINES})")
        cards = [l for l in brief_lines if "\U0001f4a1" in l]
        if len(cards) > BRIEF_MAX_CARDS:
            brief_off.append(f"`Tasks.md` — Brief carries {len(cards)} \U0001f4a1 lines (max {BRIEF_MAX_CARDS})")
        for c in cards:
            idm = re.search(r"\*\(#(\d+)\)\*", c)
            if idm:
                card_ids.append(int(idm.group(1)))
            else:
                brief_off.append(f"`Tasks.md` — \U0001f4a1 line with no ledger id `*(#N)*`: {c.strip()[:70]}…")
        brief_off += lint_rules.brief_long_lines(brief_lines[1:], BRIEF_MAX_LINE_CHARS)
        if not re.search(r"checked \d+ of \d+", brief_lines[-1], re.I):
            brief_off.append("`Tasks.md` — the Brief's last line is not the coverage line (`Checked N of M clients, …`)")
    emit(f"Brief contract (≤ {BRIEF_MAX_LINES} lines of ≤ {BRIEF_MAX_LINE_CHARS} chars · ≤ {BRIEF_MAX_CARDS} \U0001f4a1 with ledger ids · "
         f"coverage line last)", brief_off)

    # ---- 25. Spend blocks + advice-ledger integrity --------------------------------------------------
    ledger = "System/Advice ledger.md"
    intel_off = []
    for name in sorted(active & clients):
        dp = f"{name}/Deliverables/Deliverables.md"
        if os.path.exists(dp) and "## Spend" not in read(dp):
            intel_off.append(f"`{dp}` — no `## Spend` block; L9 spend awareness is blind for {name}")
    if not os.path.exists(ledger):
        intel_off.append(f"`{ledger}` missing — 💡 lines cannot dedup; the repetition guard is off")
    else:
        ltext = read(ledger)
        rows = {}
        for lm in re.finditer(r"^\|\s*(\d+)\s*\|\s*(\d{4}-\d{2}-\d{2})\s*\|\s*([^|]*?)\s*\|[^|]*\|[^|]*\|([^|]*)\|.*$",
                              ltext, re.M):
            cell = lm.group(4).strip().strip("*").strip()
            state = cell.split()[0].lower().rstrip(":,;.") if cell else ""
            rows[int(lm.group(1))] = (lm.group(2), state)
            client = lm.group(3).strip("*").strip()
            if len(lm.group(0)) > 200:
                intel_off.append(f"`{ledger}` — row #{lm.group(1)} is {len(lm.group(0))} chars (cap 200) → "
                                 f"ledger row bloat; move the closure detail to the Log entry that closed it")
            if state == "open" and client in archived_clients:
                intel_off.append(f"`{ledger}` — row #{lm.group(1)} open on archived client {client} → expire it")
        for rid, (offered, state) in rows.items():
            if state == "open":
                age = (TODAY - datetime.date.fromisoformat(offered)).days
                if age > 14:
                    intel_off.append(f"`{ledger}` — row #{rid} open {age} days (offered {offered}); "
                                     f"expire it on the next weekly or act on it")
        for cid in card_ids:
            if cid not in rows:
                intel_off.append(f"`Tasks.md` Brief — 💡 cites ledger #{cid}, which does not exist in `{ledger}`")
    emit("Spend blocks + advice-ledger integrity", intel_off)

    print("---\n*Mechanical lint by `.scripts/lint.py` — judgment checks (delivery-log lag, "
          "health early-warning, transcript gates, Index canonical-home audit) run separately by Claude.*")
    if args.write:
        body = sys.stdout.getvalue()
        with open(HYGIENE, "w", encoding="utf-8") as fh:
            fh.write(f"last_lint: {NOW.strftime('%Y-%m-%d %H:%M')}\n\n{body}")
        sections = body.count("\n## ") + body.startswith("## ")
        clean = body.count("0 offenders.")
        print(f"lint: {sections} checks · {clean} clean · {sections - clean} with offenders → {HYGIENE}",
              file=real_stdout)
    return 0


if __name__ == "__main__":
    sys.exit(main())
