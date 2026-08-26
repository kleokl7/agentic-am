# Schemas

Task format + tags, the validator contract, lint checks, and how rules evolve. Loaded by `review tasks` / `lint vault` and on schema/tag drift. *(The analysis-trigger catalogue lives in `System/Intelligence.md` "Analysis triggers" — one home.)*

## Task format + tags

Active tasks live in `/Tasks.md`; done history in `/Archive/Tasks Archive.md`. Skeleton → `System/Templates.md` "Tasks.md skeleton".

- **Client = `## [Client]` section**, every active account (the `## [Agency internal]` catch-all included), in `System/ClientRoster.md` board order; a section persists showing `No outstanding tasks` until the client goes inactive. Random / archived-client tasks → `## [Agency internal]`.
- **Bucket = `###` subsection:** `Overdue` (`📅` passed on a `[ ]` task) / `Today` (due today + daily-recurring) / `Tomorrow` / `This Week` (week starts Monday) / `Coming Up` (beyond this week) / `Backlog` (no ETA or paused). Omit empty buckets.
- **Ordering is manual** — within a bucket: due-first (oldest-overdue / soonest → undated last), then priority (🔺 → ⏫ → 🔼 → none).
- **State:** `- [ ]` open · `- [/]` in progress, yours · `- [>]` in progress, waiting on someone else (pairs with `#waiting` + a blocker note) · `- [x]` done (transient — swept next report). **`[/]` and `[>]` never sit in Backlog or Overdue** — on Ingest both roll their `📅` to the run date and keep their mark; still rolling after 3+ daily rolls → finish-or-demote.
- **Priority:** zero or one of 🔺 / ⏫ / 🔼. **Due:** `📅 YYYY-MM-DD` (drives bucketing). **New tasks default to `📅` today** unless a real date is known. A hard deadline that is not the surface date goes in the context bullet as `Deadline: YYYY-MM-DD — …`. **Recurring:** `🔁 <rule>`.
- **Bold one phrase** per plain context bullet — the action or the fact that drives priority.
- **Tags:** `#waiting` (Backlog item someone owes, with a note naming who/what) · `#upsell` (grounded upsell) · `#deliverable` (below). Anything else = tag drift → Schema Update. `#backlog` is retired (the bucket replaces it).
- **`#deliverable` — team-owned deliverable trackers.** A deliverable the team (not you) executes on one of your accounts gets a `[ ]` tracker so it never leaves your awareness. Backlog by default, no `📅` (exempt from the today-ETA default and the Overdue/stale pushes); context bullet names the **owner** and, when known, `Client ETA: YYYY-MM-DD`. Ingest appends progress notes; when it ships → `[x]` → sweep + Delivery-log row. A tracker whose Client ETA passed with no delivery shows in the weekly `Blocker` cell with its age and owes a `⚖️` at 14 days — never an Overdue move. Don't duplicate recurring Scope cadences; track in-flight one-offs. *(Worked example: Alex owes Acme Protocol the launch-week teaser thread — `#deliverable`, `Client ETA: 2026-06-30 — promised to Dana`.)*
- **Sub-bullets:** a plain `- context` bullet (Claude's) and a `` - `backtick` `` bullet (your input channel; §10 overrides act there). Wiki-links allowed. **Every appended note is its own indented `    - ` line**, never glued onto an existing bullet (the validator's `JOINED_CONTEXT_BULLET` check exists for that).
- No API, no board engine — the main thread reads and direct-writes the file.

### Tasks.md validator

`python3 .scripts/validate_tasks.py` (`--date YYYY-MM-DD` for reproducible runs; `--json` for machine output). A **read-only post-write gate** — never a task engine or auto-fixer. Run after every `/Tasks.md` write, before the run-commit.

Checks: client headings, allowed buckets, duplicate sections, tasks outside a bucket · canonical states · parseable, non-duplicated date/recurrence metadata · zero-or-one priority marker, approved tags · `[>]` paired with `#waiting` + a blocker-naming bullet · status/date-to-bucket agreement incl. the Today roll · exact and near-duplicate open tasks within a client · notes glued onto an existing line · exactly one open successor for a completed recurring occurrence · `No outstanding tasks` markers correct.

Exit: `0` no structural errors · `1` errors (or any warning with `--strict-warnings`) · `2` invocation/file error. Summary: `Tasks validation: N passed · N warnings · N errors` + line-addressed findings. Structural errors are `protocol-incomplete` until fixed; every warning gets `fixed` / `accepted` / `deferred` + reason. Regression suite: `python3 -m unittest discover -s .scripts/tests -v`.

## Schema evolution

`System/CLAUDE.md` is a living schema; it evolves through observed reality, not invention.

- **Add a rule** when you have used a pattern 3+ times in distinct contexts, a new client/surface/convention emerges, or you say "from now on…".
- **Prune a rule** when it hasn't fired in 90+ days, contradicts current practice, or a simpler rule subsumes it.
- **Process:** Claude proposes in a **Schema Updates** chat block — `**Add §X**: [text]`, `**Trim §Y**: [reason]`, `**Revise §Z**: [diff]`; reply `update all` / individual / `skip`. Triggers: quarterly `review schema`, or ad-hoc on a repeat or contradiction.

## Lint vault

Run by `lint vault` or silently on every `/Daily.md`-writing report (`System/CLAUDE.md` §7 step 4).

**Mechanical checks run scripted:** `python3 .scripts/lint.py` first — it covers the deterministic checks and prints markdown sections; merge its output verbatim into `/System/Vault hygiene.md`, then add the judgment checks the script cannot run (delivery-log lag borderlines, health early-warning, stale-task triage, transcript-diff verification, Index canonical-home mismatches). Script error or missing script = `protocol-incomplete`. The script's `CONFIG` block (top of the file) holds the only vault-specific values: the personal-boundary paths (`Private/`, `Quick note.md` by default) and the internal-account names (`[Agency internal]`) — set them once.

**Mechanical fixes are direct-write:** rule-determined offenders are fixed silently during lint and logged — timeline re-sorts (`.scripts/resort_timeline.py`), alias-typo link fixes per `System/CLAUDE.md` §5, `last_updated` bumps. Judgment fixes (stub-or-drop a link, notability, structural consolidation) route to the digest / proposal blocks. A mechanical offender must not survive two consecutive lints.

### Checks

Entities
- `last_updated` older than the newest Timeline date → **frontmatter drift**; `last_verified` >90 days → propose re-examination.
- Broken wiki-links (source + missing target). Timeline out of newest-first order. More than one Timeline section → **structural drift**. Timeline / Tasks-Archive entries missing a Source line.
- Companies / Deliverables frontmatter `type` / `status` off the Templates.md catalogues → **frontmatter value drift**.

Tasks
- Stale detection per `System/CLAUDE.md` §3 (overdue, stale-active, stuck `[/]` ≥3d, demote-or-decide, `#waiting` ≥7d, bucket lag).
- `[x]` still present after a daily/Monday/Friday ran → **done-sweep lag**; `/Tasks.md` growing unbounded → **active-file hygiene**.
- A run candidate with no disposition → **undisposed-candidate** (silent-drop guard).

Deliverables
- Active client with no Delivery-log entry in 7+ days while Done closures exist → **delivery-log lag**. A delivery-type item in `/Archive/Tasks Archive.md` with no matching Delivery-log row → **delivery-log gap**.
- Relative-time phrase (`days since`, `N days ago`, `weeks ago`, `last week`, `recently`, `currently`, `as of now`, `same-day`) in `## Health` / `## Trajectory` / `## Notes` → **frozen-counter risk**.
- Dated fact ≤ today in Scope / Contract / Notes / Trajectory still in the future tense with no `[confirm:]` → **stale dated fact**.
- `## Health` 🟡/🔴 with `last_assessed` older than the latest report, or a 🔴 across 2+ weekly assessments (no `red-accepted:`) → **cooling-client early-warning**.
- Message-scoped client missing `## Trajectory` or `as-of` >30d → **trajectory stale** (the merge gate should have caught it). Active client missing `## Spend` → L9 blind.
- Same Deliverables item unresolved across 2+ Friday passes → discipline pattern.

Registries + coverage
- `System/Surfaces.md` `last_confirmed` >7d → **registry stale**. Channel ID mention-harvested in a recent Log manifest but absent from Surfaces.md → **unregistered channel**.
- Active roster client missing its `## [Client]` Tasks section, `/[Client]/` folder or `Deliverables.md`, or an active client entity with no roster row → **roster completeness**.
- Active client with no `System/Watchboard.md` threshold row → **watchboard gap** (its conditions can never trip). `last_tuned` >14d → **thresholds untuned**.
- A meeting note with `### Transcript` whose run manifest lacks `diff run: yes` → **transcript not diffed**.

Reports + log
- `/Daily.md` entry heading not top-level `## YYYY-MM-DD` → **entry nesting** (the coverage footer appearing twice inside one entry = a deleted header). Entry with no coverage footer (`*Checked …*`) → **unreadable silence**. Sentence-length / ≤4-card contract breaches.
- A `💡` card citing a ledger id that does not exist; a ledger row `open` >14d → expire or act.
- `/System/Log.md` entries out of newest-first order → **log order drift**. A `run:` commit with no Log entry → **unlogged run**. No run-commit for the latest file-writing run → **run-commit missing**. A Log entry claiming a write the run-commit lacks → **write-claim mismatch**.
- `/System/Index.md` `last_refreshed` >24h; an Index line whose linked canonical home does not hold the fact → routing error.
- `/Inbox.md` non-empty ≥48h → **inbox aging**.
- `/Daily.md` or `/System/Log.md` holding entries >35 days old, or >500KB → **rotation-overdue** (run `.scripts/rotate.py`).

### Output contract

Writes `/System/Vault hygiene.md` — **replace contents**; `last_lint: <YYYY-MM-DD HH:MM>` at top; each check emits `0 offenders` or a bulleted list of files + targets. Soft assertions ("looks fine") = `protocol-incomplete`. Monday/Friday embed a **decisions-only digest** (≤5 offender lines needing your decision, quoted verbatim, + a link); lint runs before the report writes its subsection.
