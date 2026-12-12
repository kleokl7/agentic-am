#!/usr/bin/env python3
"""Pure rule functions for .scripts/lint.py and .scripts/confirm_ages.py.

The checks that need regression tests live here as plain functions with no
filesystem or git access of their own.
Tests: .scripts/tests/test_lint_rules.py.
"""
import datetime
import os
import re
import urllib.parse

DRIFT_WINDOW_DAYS = 7     # timestamp drift: only recent run-commits can still be fixed
DRIFT_TOLERANCE_MIN = 5

# A local path written in prose. Inside backticks or double quotes the whole span
# counts (spaces allowed, e.g. `~/Downloads/Telegram Desktop/…`); a file:// link is
# URL-decoded; a bare path ends at whitespace.
QUOTED_PATH = re.compile(r"[`\"]((?:~|/Users)/[^`\"]+)[`\"]")
FILE_URL = re.compile(r"file://(/Users/[^\s)\]`'\"<>]+)")
BARE_PATH = re.compile(r"(?<![`\"\w/:])((?:~|/Users)/[^\s`'\"()\[\]<>|,;]+)")
PLACEHOLDER = re.compile(r"[<>\[\]{}*…]|YYYY|\bMM\b|\bDD\b")


def drift_offenders(log_lines, today, window_days=DRIFT_WINDOW_DAYS, tolerance_min=DRIFT_TOLERANCE_MIN):
    """Timestamp drift for `run:` commits inside the trailing window.

    log_lines: `git log --format=%h\\t%ai\\t%s` lines. A commit older than the
    window is history — nothing can fix it, so reporting it every run is noise.
    """
    cut = (today - datetime.timedelta(days=window_days)).isoformat()
    out = []
    for line in log_lines:
        parts = line.split("\t", 2)
        if len(parts) != 3:
            continue
        h, adate, subj = parts
        if not subj.startswith("run:") or adate[:10] < cut:
            continue
        m = re.search(r"(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2})\s*$", subj)
        if not m:
            out.append(f"commit `{h}` — `run:` subject carries no `YYYY-MM-DD HH:MM` stamp: `{subj[:60]}`")
            continue
        stated = datetime.datetime.fromisoformat(f"{m.group(1)}T{m.group(2)}")
        actual = datetime.datetime.fromisoformat(adate[:19])
        gap_min = abs((actual - stated).total_seconds()) / 60
        if gap_min > tolerance_min:
            out.append(f"commit `{h}` — subject says {m.group(1)} {m.group(2)}, author time {adate[:16]} "
                       f"({gap_min:.0f} min apart) → timestamp drift; the header was typed, not read from the shell")
    return out


def local_paths(text):
    """Local paths named in a text; trailing punctuation stripped, placeholders skipped."""
    found = [m.group(1) for m in QUOTED_PATH.finditer(text)]
    found += [urllib.parse.unquote(m.group(1)) for m in FILE_URL.finditer(text)]
    found += [m.group(1) for m in BARE_PATH.finditer(text)]
    out = set()
    for p in found:
        p = re.sub(r":\d+$", "", p.strip()).rstrip(".:/")   # `file.md:42` → `file.md`
        if PLACEHOLDER.search(p) or p in ("~", "/Users"):
            continue
        out.add(p)
    return out


def first_missing(path, exists, home):
    """The shortest ancestor of `path` that does not exist, or None if the path exists.

    `~/Documents/team-brain/clients/x` with no `team-brain` folder reports
    `~/Documents/team-brain`, so one missing repo is one offender, not eighteen.
    """
    full = home + path[1:] if path.startswith("~") else path
    if exists(full):
        return None
    parts = full.split("/")
    for i in range(2, len(parts) + 1):
        cand = "/".join(parts[:i])
        if not exists(cand):
            return "~" + cand[len(home):] if cand.startswith(home + "/") else cand
    return path


def cut_at_space(root, home, listdir):
    """True when a missing root is the front of an existing name that holds a space.

    A bare path ends at whitespace, so `~/Documents/Client Files/notes.md` written
    without backticks reads as `~/Documents/Client`. The folder is alive; the path was
    cut. Without this, such a line sits in every lint as a dead path nobody can fix.
    """
    full = home + root[1:] if root.startswith("~") else root
    parent, _, base = full.rpartition("/")
    try:
        names = listdir(parent)
    except OSError:
        return False
    return any(n.startswith(base + " ") for n in names)


def dead_paths(named, exists, home, known_offline=(), listdir=None):
    """named: {source_file: text}. Returns (offenders, info), one line per missing root.

    A root listed in known_offline (lint CONFIG `KNOWN_OFFLINE_PATHS`: a repo that is
    offline by record) goes to info, not offenders: the outage is already named.
    With `listdir`, a root that is only a path cut at a space is skipped.
    """
    missing = {}
    for src, text in named.items():
        for p in local_paths(text):
            root = first_missing(p, exists, home)
            if root and listdir is not None and cut_at_space(root, home, listdir):
                continue
            if root:
                missing.setdefault(root, set()).add(src)
    offenders, info = [], []
    for root in sorted(missing):
        srcs = sorted(missing[root])
        shown = ", ".join(f"`{s}`" for s in srcs[:4]) + (f" +{len(srcs) - 4} more" if len(srcs) > 4 else "")
        if root in known_offline:
            info.append(f"(info) `{root}` is offline by record (lint CONFIG `KNOWN_OFFLINE_PATHS`) — named in {len(srcs)} files")
        else:
            offenders.append(f"`{root}` does not exist — named in {shown} → fix the path or retire the rule")
    return offenders, info


def classify_marker(age_now, age_prev, limit):
    """C4 edge trigger for one `[confirm:]` marker (System/Watchboard.md).

    age_now / age_prev: days since the marker's git-blame date, today and at the
    last sync. Returns 'retire' (past 3× the limit), 'cross2' / 'cross1' (crossed
    2× / 1× the limit since the last sync: C4 trips), 'carried' (past the limit,
    no crossing) or 'fresh' (inside the limit).
    """
    if age_now > 3 * limit:
        return "retire"
    if age_prev <= 2 * limit < age_now:
        return "cross2"
    if age_prev <= limit < age_now:
        return "cross1"
    return "carried" if age_now > limit else "fresh"


def _plain_name(cell):
    """A roster name cell without bold or wiki-link decoration."""
    return re.sub(r"[*\[\]]", "", cell).strip()


def _active_rows(roster_text):
    """The roster's Active-clients table as lists of cells (header row first), or None."""
    if "## Active clients" not in roster_text:
        return None
    sec = roster_text.split("## Active clients", 1)[1].split("\n## ", 1)[0]
    rows = [[c.strip() for c in ln.strip().strip("|").split("|")]
            for ln in sec.splitlines() if ln.startswith("|")]
    return [r for r in rows if not set(r[0]) <= {"-", ":", " "}] or None


def archived_client_names(roster_text):
    """Client names in the roster's `## Archived` section: each `- **Name** (date) — …` line,
    plus names listed inline as `**Name** (YYYY-MM-DD)` (several clients on one line).
    A name on the Active-clients table is never archived, whatever the prose says."""
    if "## Archived" not in roster_text:
        return []
    active = {_plain_name(r[0]) for r in (_active_rows(roster_text) or [])[1:]}
    sec = roster_text.split("## Archived", 1)[1].split("\n## ", 1)[0]
    names = []
    for m in re.finditer(r"^- \*\*([^*]+)\*\*|\*\*([A-Z][A-Za-z ]+)\*\* \(\d{4}-\d{2}-\d{2}\)", sec, re.M):
        name = (m.group(1) or m.group(2)).strip()
        if name not in names and name not in active:
            names.append(name)
    return names


# A dated log bullet: after the bullet and its bold / italic / emoji decoration, the line
# opens with its own date (optionally "Recomputed" or "Prior one-line read, retained"),
# a time or a parenthesis, then a dash or a colon. Field lines ("term_end: …",
# "Last client-side contact: …", "In flight — …") open with words and do not match.
DATED_ENTRY_RE = re.compile(
    r"^\s*-\s+(?:[^\w\s]|_|\s)*"
    r"(?:(?:Recomputed|Prior one-line read, retained)\s+)?"
    r"\d{4}-\d{2}-\d{2}(?:\s+\d{2}:\d{2})?"
    r"(?:\s*(?:to|→|–|-)\s*\d{4}-\d{2}-\d{2})?"      # a range: `2026-06-16 to 2026-06-18 —`
    r"(?:\s*\([^)]*\))?\s*(?:—|–|:)")
OWN_TASK_VERBS = {"chase", "ask", "nudge", "pay", "invoice", "decide", "test", "brief",
                  "review", "book", "get", "confirm", "follow",
                  "answer", "tell", "reply"}   # comms, never a delivery


def is_dated_entry(line):
    """A dated log bullet is history as of its own date, not a live assertion."""
    return bool(DATED_ENTRY_RE.match(line))


def is_own_task(title):
    """Templates "The Standup": chase, ask, nudge, pay, invoice, decide, test, brief, review,
    book and getting something from someone are own tasks, never deliveries (+ confirm,
    follow up, and plain comms: answer, tell, reply). A done own task needs no
    Delivery-log row."""
    words = re.findall(r"[A-Za-z]+", title)
    return bool(words) and words[0].lower() in OWN_TASK_VERBS


def verification_exempt(page_text, archived):
    """True for an archived-client entity, which the stale-verification bar skips.

    Schemas "Lint vault": `last_verified` >90 days on an entity linked to an active client →
    propose re-examination; archived-client entities are exempt. archived: lower-cased names
    of archived companies. A Companies page with `status: archived`, or a person whose
    `company:` links an archived company, is exempt.
    """
    fm = re.match(r"^---\n(.*?)\n---", page_text, re.S)
    head = fm.group(1) if fm else ""
    status = re.search(r"^status:\s*(\S+)", head, re.M)
    if status and status.group(1).strip("\"'").lower() == "archived":
        return True
    name = re.search(r"^name:\s*(.+)$", head, re.M)
    if name and name.group(1).strip().strip("\"'").lower() in archived:
        return True  # the roster archives it, whatever the page's own status says
    company = re.search(r"^company:\s*\[\[([^\]|#]+)", head, re.M)
    return bool(company and company.group(1).strip().lower() in archived)


def memory_dir(vault, env, home):
    """Claude's memory folder for this vault, in the config dir the sessions actually use.

    CLAUDE_CONFIG_DIR moves the whole config (e.g. ~/.claude-work); without it the
    config is ~/.claude. The project folder is the vault path with every
    non-alphanumeric character turned into `-`.
    """
    config = env.get("CLAUDE_CONFIG_DIR") or "~/.claude"
    if config.startswith("~"):
        config = home + config[1:]
    return f"{config.rstrip('/')}/projects/{re.sub(r'[^A-Za-z0-9]', '-', vault)}/memory"


def message_scoped_clients(roster_text):
    """Roster rows whose `Msgs` cell says yes (`yes`, `**yes**`, `✅ yes`), in table order.

    None when the Active-clients table or its `Msgs` column is missing: the caller must
    report that, because an empty list would read as "0 offenders".
    """
    rows = _active_rows(roster_text)
    header = [_plain_name(c) for c in rows[0]] if rows else []
    if "Msgs" not in header:
        return None
    col = header.index("Msgs")
    return [_plain_name(r[0]) for r in rows[1:]
            if len(r) > col and re.findall(r"[a-z]+", r[col].lower())[:1] == ["yes"]]


def trajectory_offenders(texts, today, max_age=30):
    """texts: {client: Deliverables.md text, or None when the file is missing}.

    Schemas "Lint vault": a message-scoped client missing `## Trajectory`, or with an
    `as-of` older than 30 days → trajectory stale.
    """
    out = []
    for client, text in texts.items():
        if text is None:
            out.append(f"**{client}** — no `Deliverables.md`, so no `## Trajectory` → trajectory stale")
            continue
        m = re.search(r"^## Trajectory\s*$", text, re.M)
        if not m:
            out.append(f"**{client}** — no `## Trajectory` block → trajectory stale")
            continue
        block = re.split(r"^## ", text[m.end():], maxsplit=1, flags=re.M)[0]
        asof = re.search(r"as-of:\s*(\d{4}-\d{2}-\d{2})", block)
        if not asof:
            out.append(f"**{client}** — `## Trajectory` has no `as-of` date → trajectory stale")
            continue
        try:
            age = (today - datetime.date.fromisoformat(asof.group(1))).days
        except ValueError:
            out.append(f"**{client}** — Trajectory `as-of: {asof.group(1)}` is unparseable → trajectory stale")
            continue
        if age > max_age:
            out.append(f"**{client}** — Trajectory `as-of: {asof.group(1)}` is {age}d old (>{max_age}d) "
                       f"→ trajectory stale; recompute it at the next merge step")
    return out


def archived_root_folders(names, isdir):
    """Archived clients whose folder still sits at the vault root instead of /Archive/."""
    return [f"`/{n}/` — {n} is archived on the roster but its folder is not under `/Archive/` "
            f"→ `git mv \"{n}\" \"Archive/{n}\"`"
            for n in names if isdir(n)]


# ---- Checks for holes that sit open without a forcing step -------------------------------------

INDEX_CELL_CAP = 200
INDEX_BULLET_CAP = 300


def index_offenders(text, cell_cap=INDEX_CELL_CAP, bullet_cap=INDEX_BULLET_CAP):
    """`System/Index.md` holds open cross-client items only (CLAUDE.md §15).

    Left alone, the Index grows into a changelog: paid invoices keep their rows, one
    cell tells a month of history, and standing rules pile up as "flags". Three
    offender kinds: a table cell over the cap, a bullet over the cap, and a line that
    marks itself resolved (a check mark): its canonical home keeps the record, the
    Index drops it.
    """
    out = []
    for no, ln in enumerate(text.splitlines(), 1):
        if ln.startswith("|"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if all(set(c) <= {"-", ":", " "} for c in cells):
                continue
            for c in cells:
                if len(c) > cell_cap:
                    out.append(f"`System/Index.md`:{no} — cell is {len(c)} chars (cap {cell_cap}): {c[:60]}…")
            if "\u2705" in ln:
                out.append(f"`System/Index.md`:{no} — resolved row still listed: {cells[0][:70]}")
        elif ln.lstrip().startswith("- "):
            if len(ln) > bullet_cap:
                out.append(f"`System/Index.md`:{no} — bullet is {len(ln)} chars (cap {bullet_cap}): {ln[:60]}…")
            if "\u2705" in ln:
                out.append(f"`System/Index.md`:{no} — resolved item still listed: {ln[:70]}")
    return out


def untriaged_aging(surfaces_text, today, limit=14):
    """Surfaces "Un-triaged" rows older than `limit` days.

    A row that says "register or rule out" with no forcing step waits for months.
    The Friday pass decides each one; this check fails until it does.
    """
    if "## Un-triaged" not in surfaces_text:
        return []
    sec = surfaces_text.split("## Un-triaged", 1)[1].split("\n## ", 1)[0]
    out = []
    for ln in sec.splitlines():
        if not ln.startswith("|"):
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        if not re.match(r"\d{4}-\d{2}-\d{2}$", cells[2]):
            continue
        try:
            found = datetime.date.fromisoformat(cells[2])
        except ValueError:
            continue
        age = (today - found).days
        if age > limit:
            out.append(f"`System/Surfaces.md` Un-triaged — {cells[0]} ({cells[1]}) found {cells[2]}, "
                       f"{age} days → archive it with its reason, ask in the digest, or open one `Decide:` task")
    return out


def overdue_reviews(texts, today):
    """texts: {path: text}. A rule file whose frontmatter says `status: trial` and whose
    `review:` date has passed → the review is owed.

    A trial with a review date and no forcing step runs on past it: the question gets
    asked once in chat, no answer is recorded, and the file still says `trial`.
    """
    out = []
    for path in sorted(texts):
        fm = re.match(r"^---\n(.*?)\n---", texts[path], re.S)
        if not fm:
            continue
        status = re.search(r"^status:\s*(\S+)", fm.group(1), re.M)
        review = re.search(r"^review:\s*(\d{4}-\d{2}-\d{2})", fm.group(1), re.M)
        if not (status and review) or status.group(1).lower() != "trial":
            continue
        try:
            due = datetime.date.fromisoformat(review.group(1))
        except ValueError:
            continue
        if due < today:
            out.append(f"`{path}` — `status: trial`, review due {due.isoformat()} "
                       f"({(today - due).days} days ago) → ask keep or stop in chat and record the answer in the file")
    return out


def brief_long_lines(brief_lines, cap):
    """Brief lines over `cap` characters (the `> ` prefix not counted).

    A line cap alone is met by lines that run to hundreds of characters (a day line
    that holds the whole week's calendar)."""
    out = []
    for ln in brief_lines:
        body = re.sub(r"^>\s?", "", ln)
        if len(body) > cap:
            out.append(f"`Tasks.md` — Brief line is {len(body)} chars (cap {cap}): {body[:60]}…")
    return out


def inbox_items(text):
    """A processed capture includes its indented notes. Independent items start at column zero."""
    return [line for line in text.splitlines() if line.strip() and
            not line.startswith(('#', '>', ' ', '\t')) and "✅ ADDED" not in line]
