#!/usr/bin/env python3
"""Mechanical lint checks for the vault (System/Schemas.md "Lint vault").

Prints markdown sections; the lint step merges this output verbatim into
/System/Vault hygiene.md and adds the judgment-only checks on top. Deterministic:
every section emits `0 offenders` or an offender list — no soft assertions.

Usage: python3 .scripts/lint.py
Covers: frontmatter drift, stale verification, broken wiki-links, timeline
order, duplicate Timeline sections, missing Source lines, Inbox age, Index
refresh age, Surfaces registry staleness, unswept [x], overdue tasks (raw
list for triage), roster completeness (active client ↔ Tasks section +
folder + Deliverables + roster row), frontmatter value catalogues,
rotation-overdue, file-size warnings, run-commit presence, relative-time
phrases, stale dated facts, delivery-log gaps, Daily/Log structural
integrity, unlogged runs, write-claim mismatches, Watchboard coverage, the
exception-brief contract, Spend blocks + advice-ledger integrity.
Excluded by design: the private folder + scratch note (personal boundary —
see CONFIG), dot-folders. CompetitiveWatch.md staleness is exempt (market
watch is manual-only).

Configure the CONFIG block once for your vault; everything else is schema.
"""
import datetime
import glob
import os
import re
import subprocess

# ---- CONFIG — the only vault-specific values in this file ---------------------
# Personal boundary: paths never read or link-resolved (folder names end with "/").
PRIVATE_PATHS = ("Private/", "Quick note.md")
# Tasks.md sections that are NOT client accounts: no folder / Deliverables.md /
# Spend block is expected for them. Must match the `## …` heading exactly.
INTERNAL_ACCOUNTS = ("[Agency internal]",)
# Frontmatter value catalogues (mirror System/Templates.md schemas).
COMPANY_TYPES = {"client", "prospect", "partner", "internal", "tool", "product", "parent"}
COMPANY_STATUS = {"active", "archived", "prospect", "standby", "idle", "blocked-unsigned"}
DELIV_STATUS = {"active", "standby", "archived", "idle", "blocked-unsigned"}
# First Daily.md entry written as an exception brief. Entries before it are skipped
# by the exception-brief contract check. A fresh vault has no older shape — leave it.
CUTOVER = "2000-01-01"
SENT_MAX = 25            # words per instruction sentence; descriptive prose should sit near 20
MAX_LIST = 20            # offenders listed per section before "…plus N more"
WINDOW_DAYS = 45         # delivery-log gap trailing window
# -------------------------------------------------------------------------------

VAULT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(VAULT)
TODAY = datetime.date.today()
NOW = datetime.datetime.now()
DATE_RE = re.compile(r"\d{4}-\d{2}(?:-\d{2})?")


def read(p):
    return open(p, encoding="utf-8").read()


def read_or_empty(p):
    """A missing surface is reported by the check that owns it — never a crash."""
    return read(p) if os.path.exists(p) else ""


def is_private(path):
    return path.startswith(".") or any(
        path.startswith(pp) if pp.endswith("/") else path == pp for pp in PRIVATE_PATHS)


def fm_field(text, field):
    m = re.search(rf"^{field}:\s*(.+)$", text, re.M)
    return m.group(1).strip().strip('"') if m else None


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
            # A Timeline entry's date is the one it OPENS with. Dates further into the
            # line belong to the prose — a contract end, a return-from-leave, a target.
            # Taking max() over the whole line makes every entry that *mentions* a future
            # date look newer than the file's last_updated and fires false
            # `Frontmatter drift` offenders. Same bug class as a write-claim hash
            # matching a hash quoted in prose: anchor to the entry's own field, never
            # to whatever the entry talks about.
            lead = re.match(r"-\s+\**\s*(\d{4}-\d{2}(?:-\d{2})?)", ln)
            if lead:
                d = lead.group(1)
                key = d if len(d) == 10 else d + "-01"
            else:
                # No leading date (older hand-written entries) — fall back to the
                # earliest date on the line, which is far likelier to be the entry's
                # own than the latest is.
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


# ---- 1. frontmatter drift + 2. stale verification -------------------------
drift, stale_ver = [], []
for f in entity_files():
    t = read(f)
    lu = fm_field(t, "last_updated")
    lv = fm_field(t, "last_verified")
    tl = [k for k, _ in timeline_blocks(t) if k]
    if lu and tl and max(tl) > lu:
        drift.append(f"`{f}` — last_updated {lu} < newest Timeline entry {max(tl)}")
    if lv:
        try:
            d = datetime.date.fromisoformat(lv)
            if (TODAY - d).days > 90:
                stale_ver.append(f"`{f}` — last_verified {lv} ({(TODAY - d).days}d)")
        except ValueError:
            stale_ver.append(f"`{f}` — unparseable last_verified: {lv}")

emit("Frontmatter drift (`last_updated` older than newest Timeline entry)", drift)
emit("Stale verification (`last_verified` > 90 days)", stale_ver)

# ---- 3. broken wiki-links --------------------------------------------------
# resolution set: every .md basename in the vault + frontmatter aliases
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

SCAN = [f for f in entity_files() + ["Tasks.md", "System/Index.md"]
        + sorted(glob.glob("*/Deliverables/Deliverables.md")) if os.path.exists(f)]
broken = []
for f in SCAN:
    for link in re.findall(r"\[\[([^\]\[]+?)\]\]", read(f)):
        name = link.split("|")[0].split("#")[0].strip()
        if name and name.lower() not in targets:
            broken.append(f"`{f}` → `[[{name}]]` — no matching file/alias")
emit("Broken wiki-links (scope: People, Companies, Tasks.md, System/Index.md, Deliverables)",
     sorted(set(broken)))

# ---- 4. timeline order + 5. duplicate Timeline sections --------------------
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

# ---- 6. missing Source lines ----------------------------------------------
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

# ---- 7. Inbox age -----------------------------------------------------------
inbox_off = []
if os.path.exists("Inbox.md"):
    # Captures are `# Header` groups + bullets (CLAUDE.md §2). Count the bullets only:
    # HTML comments hold examples, and prose preamble is instructions, not capture.
    inbox_text = re.sub(r"<!--.*?-->", "", read("Inbox.md"), flags=re.S)
    body = [l for l in inbox_text.splitlines() if re.match(r"\s*[-*]\s+\S", l)]
    if body:
        age_h = (NOW.timestamp() - os.path.getmtime("Inbox.md")) / 3600
        state = f"{len(body)} content lines, file untouched {age_h:.0f}h"
        if age_h > 48:
            inbox_off.append(f"`Inbox.md` non-empty ≥48h — {state} → process inbox")
        else:
            inbox_off.append(f"(info) `Inbox.md` has {state} — not yet 48h")
emit("Inbox non-empty ≥48h", inbox_off)

# ---- 8. Index refresh + 9. Surfaces registry -------------------------------
idx = []
_itxt = read_or_empty("System/Index.md")
# Index.md may carry `last_refreshed:` as frontmatter or as a backticked line — accept both,
# or this check reports "missing" on every run and a genuinely stale Index goes unnoticed.
lr = fm_field(_itxt, "last_refreshed")
if not lr or not re.match(r"\d{4}-\d{2}-\d{2}", lr):
    _m = re.search(r"last_refreshed:\s*(\d{4}-\d{2}-\d{2})", _itxt)
    lr = _m.group(1) if _m else None
if not lr or (TODAY - datetime.date.fromisoformat(lr)).days > 1:
    idx.append(f"`System/Index.md` last_refreshed {lr or 'missing'} (>24h)")
emit("System/Index.md `last_refreshed` > 24h", idx)

surf = []
m = re.search(r"last_confirmed:\s*(\d{4}-\d{2}-\d{2})", read_or_empty("System/Surfaces.md"))
if m:
    days = (TODAY - datetime.date.fromisoformat(m.group(1))).days
    if days > 7:
        surf.append(f"`System/Surfaces.md` last_confirmed {m.group(1)} ({days}d, >7d) → Friday confirmation due")
else:
    surf.append("`System/Surfaces.md` — no parseable last_confirmed")
emit("Surfaces.md registry staleness (>7d; CompetitiveWatch exempt — manual-only)", surf)

# ---- 10. unswept [x] + raw overdue list -------------------------------------
tasks = read_or_empty("Tasks.md")
done = [l.strip()[:90] for l in tasks.splitlines() if l.strip().startswith("- [x]")]
emit("Unswept `[x]` in Tasks.md (transient until the next report's done-sweep)",
     [f"(info) {d}" for d in done] if done else [])

overdue = []
for l in tasks.splitlines():
    s = l.strip()
    m = re.match(r"- \[( |/|>)\] .*📅 (\d{4}-\d{2}-\d{2})", s)
    if m and m.group(2) < TODAY.isoformat():
        overdue.append(f"(triage) {s[:110]}")
emit("Overdue tasks — raw list for stale-detection triage (judgment: Claude)", overdue)

# ---- 11. rotation overdue + 12. file size ----------------------------------
rot = []
for live, pat in [("Daily.md", r"^## (\d{4}-\d{2}-\d{2})"), ("System/Log.md", r"^## \[(\d{4}-\d{2}-\d{2})")]:
    dates = re.findall(pat, read_or_empty(live), re.M)
    old = [d for d in dates if (TODAY - datetime.date.fromisoformat(d)).days > 35]
    if old and TODAY.day >= 5:
        rot.append(f"`{live}` — {len(old)} entries >35d old past the monthly window → run `python3 .scripts/rotate.py`")
emit("Rotation overdue (Daily.md / System/Log.md, monthly on the 5th)", rot)

big = [f"`{f}` — {os.path.getsize(f) // 1024}KB (>500KB)"
       for f in ("Daily.md", "System/Log.md") if os.path.exists(f) and os.path.getsize(f) > 500_000]
emit("File-size warnings", big)

# ---- 13. roster completeness + frontmatter value catalogues ------------------
# Loud-failure onboarding check: every active ClientRoster client has a Tasks.md
# section + folder + Deliverables.md (internal accounts exempt from the latter two),
# and every active client entity has a roster row. Born from a real gap: a client
# signed on a Monday had zero system presence until a schema review the next day.
roster_off, val_off = [], []
roster = {}  # client name -> raw status cell
in_active_table = False
for ln in read_or_empty("System/ClientRoster.md").splitlines():
    if ln.startswith("## "):
        in_active_table = ln.strip() == "## Active clients"
    m = re.match(r"\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|", ln)
    if in_active_table and m:
        name = m.group(1).strip().strip("*").strip()
        if name and name != "Client" and not set(name) <= {"-", ":", " "}:
            roster[name] = m.group(2).strip().lstrip("*").lower()

if not roster:
    roster_off.append("`System/ClientRoster.md` — Active-clients table not parseable (check format)")
for name, status in roster.items():
    if not status.startswith("active"):
        continue
    if not re.search(rf"^## {re.escape(name)}\s*$", tasks, re.M):
        roster_off.append(f"`Tasks.md` — no `## {name}` section for active client")
    if name not in INTERNAL_ACCOUNTS:
        if not os.path.isdir(name):
            roster_off.append(f"folder `/{name}/` missing for active client {name}")
        if not os.path.exists(f"{name}/Deliverables/Deliverables.md"):
            roster_off.append(f"`{name}/Deliverables/Deliverables.md` missing for active client")

for f in glob.glob("Companies/*.md"):
    t = read(f)
    if fm_field(t, "type") == "client" and fm_field(t, "status") == "active":
        if fm_field(t, "book"):  # accounts another AM leads (book: other-am) are exempt — not your roster
            continue
        nm = fm_field(t, "name") or os.path.splitext(os.path.basename(f))[0]
        if nm not in roster:
            roster_off.append(f"`{f}` — active client entity with no ClientRoster row (onboard, archive, or mark `book: other-am`)")
emit("Roster completeness (active client ↔ Tasks section + folder + Deliverables + roster row)",
     roster_off)

# Value catalogues per Templates.md schemas (Companies + Deliverables frontmatter).
for f in glob.glob("Companies/*.md"):
    if os.path.basename(f).startswith("_"):
        continue  # _TEMPLATE.md carries the catalogue itself, not a value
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
emit("Frontmatter value drift (off-catalogue type/status — e.g. a `type: prospect / status: client` inversion)",
     val_off)

# ---- 14. run-commit presence -------------------------------------------------
rc = []
try:
    last = subprocess.run(["git", "log", "-1", "--format=%ci %s"],
                          capture_output=True, text=True, check=True).stdout.strip()
    top = re.search(r"^## \[(\d{4}-\d{2}-\d{2} \d{2}:\d{2})\]", read_or_empty("System/Log.md"), re.M)
    if top and last[:16] < top.group(1):
        rc.append(f"last commit ({last[:60]}) predates the top System/Log.md entry ({top.group(1)}) → run-commit missing")
except Exception as e:  # noqa: BLE001
    rc.append(f"git unavailable or no repo: {e}")
emit("Run-commit presence (git baseline for the between-run diff)", rc)

# ---- 15. relative-time phrases in Deliverables blocks -------------------------
# Stored counts/relative phrases freeze and then lie: a 🟢 once sat on a frozen
# "days since contact" counter while the account had already gone 🔴.
# Health + Trajectory are STATE blocks — they must read true today, so any
# relative phrase is a defect. Notes is a dated historical log, where "this
# week" inside a past narrative is fine; there, only stored counters lie.
REL_STATE = re.compile(
    r"(days?\s+since|\b\d+\s*(?:d|days?|weeks?|months?)\s+ago\b|\bago\b"
    r"|\blast\s+(?:week|month)\b|\brecently\b|\bcurrently\b|\bas of now\b"
    r"|\bthis week\b|\bnext week\b|\bin a few\b|\bsame-day\b)", re.I)  # hyphenated same-day is a frozen claim; narrative "the same day" is not
REL_LOG = re.compile(r"(days?\s+since|\b\d+\s*(?:d|days?|weeks?|months?)\s+ago\b)", re.I)
DATED_BLOCKS = ("Health", "Trajectory", "Notes")


def blocks(text, names):
    """Yield (block_name, line_no, line) for each line inside the named ## blocks."""
    cur = None
    lines = text.splitlines()
    for i, ln in enumerate(lines):
        m = re.match(r"^##\s+(.+?)\s*$", ln)
        if m:
            cur = m.group(1).strip()
            continue
        if cur in names and ln.strip():
            yield cur, i + 1, ln


rel_off = []
for f in sorted(glob.glob("*/Deliverables/Deliverables.md")):
    for blk, no, ln in blocks(read(f), DATED_BLOCKS):
        # strip quoted speech first — a client's "we currently…" is a verbatim
        # quote, not a stored relative time. Quoting someone is not drift.
        # NB: a straight apostrophe is NOT a delimiter — "let's" would break pairing.
        probe = re.sub(r'[“”"]([^“”"]{0,400})[“”"]', ' ', ln)
        m = (REL_LOG if blk == "Notes" else REL_STATE).search(probe)
        if m:
            rel_off.append(f"`{f}`:{no} `## {blk}` — relative time `{m.group(0)}` → store `YYYY-MM-DD`: {ln.strip()[:80]}")
emit("Relative-time phrases in Deliverables Health/Trajectory/Notes (frozen-counter risk)",
     rel_off,
     note="Absolute dates only (CLAUDE.md §8). Age is computed at read time, never stored.")

# ---- 16. stale dated facts -----------------------------------------------------
# A future-tense line whose date has passed keeps asserting a future that
# already happened. Mechanical filter; Claude judges each hit.
# Only a STRONG deadline word immediately BEFORE the date counts — a dated log
# bullet ("- **2026-07-14** — invoice paid") is history, not a stale assertion.
FUTURE_WORDS = re.compile(
    r"\b(ends?|ending|expires?|expiry|expiring|due|deadline|exits?|exiting|"
    r"go[- ]?live|goes live|renewal|until|through(?:\s+to)?|by|targeting|"
    r"slated for|scheduled for|effective|starts?|starting)\s*(?:on|at|:|~|about)?\s*$", re.I)
STALE_BLOCKS = ("Scope", "Contract & terms", "Notes", "Trajectory", "Health")
MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
# Trajectory + Health write dates in prose ("ends Aug 14") per the Report voice
# rule, so an ISO-only scan would miss exactly the lines that matter most.
SPELLED = re.compile(
    r"\b(jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})\b", re.I)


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
        # a spelled date >6 months back most likely means next year
        if (TODAY - d).days > 183:
            try:
                d = datetime.date(TODAY.year + 1, mon, day)
            except ValueError:
                pass
        yield m.start(), d.isoformat()


stale_facts = []
for f in sorted(glob.glob("*/Deliverables/Deliverables.md")):
    for blk, no, ln in blocks(read(f), STALE_BLOCKS):
        if "[confirm:" in ln.lower():
            continue
        for pos, iso in sorted(dates_in(ln)):
            if iso > TODAY.isoformat():
                continue
            if pos < 16:
                continue  # a dated log bullet — history, not an assertion
            lead = re.sub(r"[\s*_`(\[]+$", " ", ln[max(0, pos - 40):pos])
            if FUTURE_WORDS.search(lead):
                stale_facts.append(
                    f"(triage) `{f}`:{no} `## {blk}` — `{iso}` has passed: {ln.strip()[:90]}")
                break
emit("Stale dated facts (passed date still written forward; §8 stale-fact guard)",
     stale_facts,
     note="Resolve each: happened / moved / silently overdue. Unresolvable → `[confirm: …]` + a ⚖️ line.")

# ---- 17. delivery-log gap -------------------------------------------------------
# Every archived delivery should have a Delivery log row. Dozens of deliverables
# went unlogged in one month before this check existed.
cut = (TODAY - datetime.timedelta(days=WINDOW_DAYS)).isoformat()
archive_done = {}  # client -> [(date, title)]
if os.path.exists("Archive/Tasks Archive.md"):
    client = None
    for ln in read("Archive/Tasks Archive.md").splitlines():
        h = re.match(r"^#\s+(.+?)\s*$", ln)
        if h:
            client = h.group(1).strip()
        m = re.match(r"^-\s*\[x\]\s*(.+?)\s*✅\s*(\d{4}-\d{2}-\d{2})", ln)
        if m and client and m.group(2) >= cut:
            archive_done.setdefault(client, []).append((m.group(2), m.group(1)))

deliv_dates = {}  # client -> set of dates in the Delivery log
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
        continue  # no Deliverables.md (internal account) — not a gap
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

# ---- 18. Daily.md orphaned entry bodies --------------------------------------
# A run once deleted a `## YYYY-MM-DD — Daily` header but left its body, so a
# whole report sat inside a neighbouring entry, invisible to every `^## \d{4}`
# trailing-window read. Detector: a report's terminating marker (the coverage
# footer) appearing more than once inside a single dated entry means a header
# was deleted. `### 🎯` is kept as a second marker for vaults migrated from an
# older report shape whose lede section that was.
LEDE = re.compile(r"^###\s+🎯|^\*(?:re-)?checked \d+ of \d+\b", re.M | re.I)
nest, gaps = [], []
if os.path.exists("Daily.md"):
    dtext = read("Daily.md")
    heads = [(m.start(), m.group(1), dtext[:m.start()].count("\n") + 1)
             for m in re.finditer(r"^##\s+(\d{4}-\d{2}-\d{2})[^\n]*$", dtext, re.M)]
    for k, (pos, date, lineno) in enumerate(heads):
        end = heads[k + 1][0] if k + 1 < len(heads) else len(dtext)
        body = dtext[pos:end]
        n = len(LEDE.findall(body))
        if n > 1:
            nest.append(f"`Daily.md`:{lineno} — entry `## {date}` contains {n} report ledes → "
                        f"{n - 1} orphaned entry body/bodies (a `##` header was deleted)")
    # a missing weekday entry between two dated entries is worth seeing too
    ds = [datetime.date.fromisoformat(d) for _, d, _ in heads]
    for a, b in zip(ds, ds[1:]):
        span = (a - b).days
        if span > 1:
            missing = [(b + datetime.timedelta(days=k)).isoformat() for k in range(1, span)]
            wd = [m for m in missing if datetime.date.fromisoformat(m).weekday() < 5]
            if wd:
                gaps.append(f"(info) no `/Daily.md` entry for {', '.join(wd)} (between {b} and {a})")
emit("Daily.md orphaned entry bodies (a report whose `##` header was deleted)", nest)
emit("Daily.md weekday gaps (info — a skipped day is normal; a lost entry is not)", gaps)

# ---- 19. System/Log.md newest-first order --------------------------------------
# Compare dates first; only compare times when both stamps carry one, so a
# date-only entry above a timed same-day entry isn't a false positive.
log_order = []
if os.path.exists("System/Log.md"):
    stamps = re.findall(r"^##\s+\[(\d{4}-\d{2}-\d{2})(?:\s+(\d{2}:\d{2}))?", read("System/Log.md"), re.M)
    for i in range(len(stamps) - 1):
        (d1, t1), (d2, t2) = stamps[i], stamps[i + 1]
        bad = d1 < d2 or (d1 == d2 and t1 and t2 and t1 < t2)
        if bad:
            log_order.append(f"`System/Log.md` — entry {d1} {t1} sits above newer entry {d2} {t2}")
emit("System/Log.md order (newest-first violated — corrupts every later `last_run_ts`)", log_order)

# ---- 20. unlogged runs + 21. write-claim mismatch -----------------------------
# Two runs once committed files and never logged; two others claimed a
# /System/Vault hygiene.md write that never happened. Both went unnoticed for weeks.
unlogged, claim = [], []
try:
    out = subprocess.run(
        ["git", "log", "--since=45.days", "--format=%H\t%cs\t%s"],
        capture_output=True, text=True, check=True).stdout.strip().splitlines()
    log_text = read_or_empty("System/Log.md")
    # rotated entries still count as logged — check the archive too, or every
    # rotation would resurrect months of false "unlogged run" offenders.
    archived = "".join(read(f) for f in sorted(glob.glob("Archive/Log archive/*.md")))
    logged_dates = set(re.findall(r"^##\s+\[(\d{4}-\d{2}-\d{2})", log_text + archived, re.M))
    run_commits = [l.split("\t") for l in out if l.split("\t")[-1].startswith("run:")]
    for h, cdate, subj in run_commits:
        if cdate not in logged_dates:
            unlogged.append(f"commit `{h[:8]}` {cdate} `{subj[:60]}` — no `/System/Log.md` entry for that date")

    # write-claim: top Log entry's `Writes:` list vs the newest run-commit's files
    top = re.search(r"^##\s+\[(\d{4}-\d{2}-\d{2}[^\]]*)\](.*?)(?=^##\s+\[|\Z)",
                    log_text, re.M | re.S)
    if top and run_commits:
        w = re.search(r"^\s*[-*]?\s*\*{0,2}writes\*{0,2}\s*(?:\([^)]*\))?\s*:\s*(.+)$", top.group(2), re.M | re.I)
        if not w:
            claim.append(f"(info) top Log entry [{top.group(1)}] has no `Writes:` list — required on every file-writing run")
        else:
            # The entry must name its own commit (CLAUDE.md §11: "Amend the
            # /System/Log.md entry with the verified list + the commit hash").
            # Guessing from timestamps is unreliable — several runs land on one day.
            # Must be the entry's OWN commit line ("- **commit: `hash`**"), not any
            # hash mentioned in prose (a hash quoted from another repo once made this
            # check try to `git show` a commit that did not exist here).
            hm = re.search(r"(?m)^\s*[-*]\s*\*{0,2}commit\*{0,2}\s*:\s*`?([0-9a-f]{7,40})`?",
                           top.group(2), re.I)
            if not hm:
                claim.append(f"(info) top Log entry [{top.group(1)}] names no commit hash — "
                             f"§11 requires one so the writes list can be verified")
                raise StopIteration
            head = hm.group(1)
            # split on NUL, NOT whitespace — vault paths contain spaces
            # ("Archive/Tasks Archive.md"), and -z keeps them intact.
            files = [f for f in subprocess.run(
                ["git", "show", "--name-only", "--format=", "-z", head],
                capture_output=True, text=True, check=True).stdout.split("\0") if f.strip()]
            for path in re.findall(r"`([^`]+\.(?:md|css|json|py))`", w.group(1)):
                if not any(path.strip("/") in f for f in files):
                    claim.append(f"write-claim mismatch — `{path}` claimed in Log [{top.group(1)}] but absent from commit `{head[:8]}`")
except StopIteration:
    pass
except Exception as e:  # noqa: BLE001
    unlogged.append(f"git unavailable: {e}")
emit("Unlogged runs (git `run:` commit with no /System/Log.md entry)", unlogged)
emit("Write-claim mismatch (Log `Writes:` vs the run-commit's files)", claim)

# ---- 22. Watchboard coverage + 23. tuning staleness ------------------------------
# The exception brief reports only what trips a condition, so a client with no
# threshold row silently never trips — the precise failure this design exists to
# prevent. And thresholds nobody revisits turn exception reporting back into the
# noise it replaced, so staleness is an offender too, not a nag.
WB = "System/Watchboard.md"
wb_off = []
if not os.path.exists(WB):
    wb_off.append(f"`{WB}` missing — the daily brief has no rulebook to read")
else:
    wb = read(WB)
    parts = wb.split("## Per-client thresholds", 1)
    if len(parts) < 2:
        wb_off.append(f"`{WB}` — no `## Per-client thresholds` table (cannot verify coverage)")
    else:
        tbl = parts[1].split("\n## ", 1)[0]
        wb_clients = {re.sub(r"[*\[\]]", "", m).strip()
                      for m in re.findall(r"^\|\s*([^|]+?)\s*\|", tbl, re.M)}
        for name, status in roster.items():
            if status.startswith("active") and re.sub(r"[*\[\]]", "", name).strip() not in wb_clients:
                wb_off.append(f"`{WB}` — no threshold row for active client **{name}**; "
                              f"its conditions can never trip")
    tuned = re.search(r"last_tuned:\s*(\d{4}-\d{2}-\d{2})", wb)
    if not tuned:
        wb_off.append(f"`{WB}` — no `last_tuned` date")
    else:
        age = (datetime.date.today() - datetime.date.fromisoformat(tuned.group(1))).days
        if age > 14:
            wb_off.append(f"`{WB}` — thresholds untuned for {age} days (last {tuned.group(1)}); "
                          f"the Friday pass has been skipped")
emit("Watchboard coverage + tuning staleness", wb_off)

# ---- 24. exception-brief contract: sentences + cards + footer -------------------
# Word budgets are deliberately NOT a check. A cap measures the wrong thing: it
# binds hardest on the days the book needs the most reporting and forces real
# evidence out of an entry. What replaces it is ASD-STE100 sentence discipline
# — 20 words descriptive, 25 for an instruction, one idea each.
brief_off = []
card_ids = []            # (entry_date, id) -- cross-checked against the ledger in 25

def sentences(line):
    """Split a markdown line into sentences, ignoring quoted client speech."""
    s = re.sub(r"`[^`]*`", " ", line)                       # code spans
    s = re.sub(r"[“”\"]([^“”\"]{0,400})[“”\"]", " ", s)  # quotes are exempt
    s = re.sub(r"\*+|^\s*[-*>]\s*|^#+\s*|→", " ", s)   # md syntax, arrows
    s = re.sub(r"\[\[([^\]|]+)(\|[^\]]+)?\]\]", r"\1", s)   # wiki-links -> their text
    out = []
    for part in re.split(r"(?<=[.!?])\s+(?=[A-Z“\"])|\s+·\s+", s):
        w = part.split()
        if w:
            out.append((len(w), " ".join(w)))
    return out

if os.path.exists("Daily.md"):
    dtext = read("Daily.md")
    for m in re.finditer(r"^## (\d{4}-\d{2}-\d{2}) — (\w+)(.*?)(?=^## \d{4}-\d{2}-\d{2} — |\Z)",
                         dtext, re.M | re.S):
        date, kind, body = m.group(1), m.group(2), m.group(3)
        if date < CUTOVER:
            continue
        cut = re.split(r"^## (?:Vault hygiene|Messages)", body, flags=re.M)[0]
        lines = cut.splitlines()
        cards = [ln for ln in lines if ln.strip().startswith("\U0001f4a1")]

        # sentence discipline -- the rule that replaced the word budget
        for ln in lines:
            st = ln.strip()
            if not st or st.startswith(("|", "*checked ", "#", "```")):
                continue
            for n, frag in sentences(ln):
                if n > SENT_MAX:
                    brief_off.append(f"`Daily.md` [{date} {kind}] -- {n}-word sentence "
                                     f"(limit {SENT_MAX}): “{frag[:80]}…”")

        if kind.lower() == "daily" and len(cards) > 4:
            brief_off.append(f"`Daily.md` [{date} {kind}] -- {len(cards)} \U0001f4a1 cards (max 4); "
                             f"rank by leverage, hold the rest")
        for c in cards:
            idm = re.search(r"\*\(#(\d+)\)\*", c)
            if idm:
                card_ids.append((date, int(idm.group(1))))
            else:
                brief_off.append(f"`Daily.md` [{date} {kind}] -- card with no ledger id "
                                 f"`*(#N)*`: {c.strip()[:70]}… (a card without a ledger "
                                 f"row does not exist)")
        if not re.search(r"^\*(re-)?checked \d+ of \d+\b", body, re.M | re.I):
            brief_off.append(f"`Daily.md` [{date} {kind}] -- no coverage footer "
                             f"(`*checked N of M clients, …*`); a quiet report cannot be "
                             f"told apart from a broken run")
emit("Exception-brief contract (sentence length + cards + coverage footer)", brief_off)

# ---- 25. Spend blocks + advice-ledger integrity ------------------------------------
# The intelligence layer's two data stores. A missing Spend block silently
# blinds L9; a ledger drift silently re-enables the repetition the cards
# design exists to kill.
LEDGER = "System/Advice ledger.md"
intel_off = []
for name, status in roster.items():
    if status.startswith("active") and name not in INTERNAL_ACCOUNTS:
        dp = f"{name}/Deliverables/Deliverables.md"
        if os.path.exists(dp) and "## Spend" not in read(dp):
            intel_off.append(f"`{dp}` — no `## Spend` block; L9 spend awareness is blind "
                             f"for {name}")
if not os.path.exists(LEDGER):
    intel_off.append(f"`{LEDGER}` missing — cards cannot dedup; the repetition guard is off")
else:
    ltext = read(LEDGER)
    rows = {}
    for lm in re.finditer(r"^\|\s*(\d+)\s*\|\s*(\d{4}-\d{2}-\d{2})\s*\|[^|]*\|[^|]*\|[^|]*\|\s*\*{0,2}(\w+)\*{0,2}\s*\|",
                          ltext, re.M):
        rows[int(lm.group(1))] = (lm.group(2), lm.group(3))
    for rid, (offered, state) in rows.items():
        if state == "open":
            age = (TODAY - datetime.date.fromisoformat(offered)).days
            if age > 14:
                intel_off.append(f"`{LEDGER}` — row #{rid} open {age} days (offered {offered}); "
                                 f"expire it on the next weekly or act on it")
    for date, cid in card_ids:
        if cid not in rows:
            intel_off.append(f"`Daily.md` [{date}] — card cites ledger #{cid}, which does "
                             f"not exist in `{LEDGER}`")
emit("Spend blocks + advice-ledger integrity", intel_off)

print("---\n*Mechanical lint by `.scripts/lint.py` — judgment checks (delivery-log lag, "
      "health early-warning, transcript gates, Index canonical-home audit) run separately by Claude.*")
