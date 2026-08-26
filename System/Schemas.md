# Schemas

Reference catalogues: task format + tags + the Tasks.md validator contract + full analysis trigger set + lint checks. Loaded on demand by report generation and `review tasks` / `lint vault`. `System/CLAUDE.md` retains the abbreviated trigger set inline; this file holds the full catalogue.

## Task format + tags

Active tasks live in **`/Tasks.md`** — a Markdown checklist in per-client sections, each split into `### Overdue` / `### Today` / `### Tomorrow` / `### This Week` / `### Coming Up` / `### Backlog` buckets (no external task API and no query-board — the Markdown is the board). Full rules → CLAUDE.md §3; skeleton → `System/Templates.md` "Tasks.md skeleton". Done history → `/Archive/Tasks Archive.md`.

- **Client = `## [Client]` section**, every active account (the agency-internal catch-all included); a section persists (showing `No outstanding tasks`) until the client goes inactive. **Bucket = `###` subsection:** `Overdue` (`📅` already passed on a `[ ]` open task; `[/]`/`[>]` in-progress marks roll to Today instead so never here; daily-recurring rolls to today so never here) / `Today` (due today + daily-recurring) / `Tomorrow` (due tomorrow) / `This Week` (later this week; week starts Monday) / `Coming Up` (dated beyond this week) / `Backlog` (no ETA or paused indefinitely). Omit empty buckets; keep the client heading. Random / archived-client tasks → `## [Agency internal]`.
- **Ordering is manual** — client sections follow the board rank in `System/ClientRoster.md`; within a bucket Claude sorts due-first (oldest-overdue/soonest → undated last), then priority (🔺 → ⏫ → 🔼 → none). No query engine to lean on.
- **State = checkbox:** `- [ ]` open · `- [/]` in progress, yours to do · `- [>]` in progress, waiting on someone else · `- [x]` done (transient — swept on the next daily report). **Neither `[/]` nor `[>]` is ever moved to Backlog or Overdue** — on Ingest both roll their `📅` to the run date so they sit in **Today**; only `[ ]` open tasks drop to Backlog or go Overdue.
- **In-progress marks `[/]` / `[>]`:** both mean "in progress, still live" and both roll their `📅` to the run date on Ingest (sit in **Today**, never Overdue). The difference is *who owns the next action*: `[/]` = **yours to do**; `[>]` = **waiting on someone else** (pairs with `#waiting` + a blocker note). Keep the mark across rolls (never normalize to `[ ]`). Still rolling after 3+ daily rolls → finish-or-demote per the §3 stale table.
- **Priority (emoji, zero or one):** 🔺 / ⏫ / 🔼 / none. **Due:** `📅 YYYY-MM-DD` (optional; drives bucketing + ordering). **New-task ETA default: `📅` today** unless a real date is known — dateless Backlog is the exception, not the default. A hard deadline that isn't the surface date goes in the general-context bullet as `Deadline: YYYY-MM-DD — …`. **Recurring:** `🔁 <rule>`.
- **Boldface in descriptions (must-follow):** in each task's plain general-context bullet, **bold the single most important phrase** — the action to take or the fact that drives priority. One bold phrase per bullet, never the whole line.
- **Tags:** `#waiting` marks a Backlog item someone owes (with a note naming who/what) · `#upsell` = a grounded upsell · `#deliverable` = a **team-owned deliverable tracker** (below). The old `#backlog` tag is **retired** — the `### Backlog` bucket replaces it. A new tag beyond `#waiting` / `#upsell` / `#deliverable` = tag-drift (→ Schema Update).
- **`#deliverable` — team-owned deliverable trackers.** A deliverable on one of your accounts that the **team** (not you) is executing gets a `[ ]` tracking task so it never drops out of your awareness — this is the carve-out to the "personal-execution only" rule. Shape: **Backlog by default, no `📅`** (exempt from the today-ETA default and from the Overdue/stale/finish-or-demote pushes — those are about your own work); the context bullet names the **owner** and, when known, the **client-facing ETA** as `Client ETA: YYYY-MM-DD — [promised to client / client's preferred date]`. Ingest **appends progress notes to these tasks** as reports/sweeps surface movement (that's their job — context accretes in place). When the team ships it: mark `[x]` → done-sweep + Deliverables Delivery-log reconciliation as usual. **Ball-drop watch:** a `#deliverable` whose Client ETA has passed with no delivery event shows in that client's weekly row as a `Blocker` cell with its age counter, and owes a `⚖️` binary at 14 days+ — never an Overdue-bucket move. Don't duplicate recurring Scope-level cadences (those live in Deliverables.md Scope) — track **in-flight, one-off deliverables** the team owes. *(Worked example: Alex owes Acme Protocol the launch-week KOL brief; you track it as `#deliverable` with `Client ETA: 2026-06-26 — promised to Dana`.)*
- **Sub-bullets under a task:** a plain `- general context` bullet (Claude-written) and a `` - `backtick note` `` bullet (your input channel; §10 override keywords act there). `[[wiki-links]]` allowed. **Every appended note — from any run, approval-execution included — is its own indented `    - ` line, never glued onto the end of an existing sub-bullet.** *(Two notes once landed on the end of a context bullet's line and had to be split by the next report; the validator's `JOINED_CONTEXT_BULLET` check exists for that.)*
- **No API, no project id, no sync, no board** — the main thread reads + direct-writes `/Tasks.md` and sweeps `[x]` to `/Archive/Tasks Archive.md`.

### Tasks.md validator

Canonical command: `python3 .scripts/validate_tasks.py` (optional reproducible date: `--date YYYY-MM-DD`; machine output: `--json`). It is a **read-only post-write gate**, not a task engine and not an auto-fixer. Run it after every `/Tasks.md` write and before the run-commit/write claim.

Checks:

- client headings, allowed buckets, duplicate sections and tasks outside a bucket;
- canonical `[ ]` / `[/]` / `[>]` / `[x]` states;
- parseable, non-duplicated date and recurrence metadata;
- zero-or-one Tasks-compatible priority marker and approved task tags;
- `[>]` paired with `#waiting` plus a context bullet naming the blocker/owner;
- status/date-to-bucket agreement, including the Today roll for `[/]` and `[>]`;
- exact and high-confidence near-duplicate open tasks within a client;
- appended context bullets joined onto an existing line;
- exactly one open successor for a completed recurring occurrence;
- empty client sections carrying `No outstanding tasks` and no false empty markers.

Exit/output contract:

- `0` = no structural errors (warnings may remain for run-level disposition);
- `1` = structural errors, or any warning when explicitly run with `--strict-warnings`;
- `2` = invocation/file error;
- human summary: `Tasks validation: N passed · N warnings · N errors`, followed by line-addressed findings and proposed corrections.

Structural errors are `protocol-incomplete` until fixed. Warnings are never silently discarded: the writing run marks each `fixed`, `accepted`, or `deferred` with a reason. Regression suite: `python3 -m unittest discover -s .scripts/tests -v`.

## Analysis triggers — full catalogue (CLAUDE.md §14)

On every report run, scan for these patterns and surface only when evidence exists. Empty triggers stay silent (per §7's "specific + evidence-based + actionable" rule). Where a row names a Watchboard condition (`System/Watchboard.md` C1–C10), the condition is authoritative and the row is the rationale.

| Trigger | Surface as |
|---|---|
| 2+ open tasks blocked on the same upstream entity | "Blocker convergence: [[X]] gates 3 items — [list]. Move on [[X]] is the leverage step." → **C4** on every client it gates; 🔴 at 3+. |
| Same blocker / pattern named in 2+ client meeting notes within 7 days | "Cross-client pattern: [reply-guy mechanics, etc.] — consolidate research / generalize approach." → a `💡` card (lens L1); `🧠` on a weekly. |
| An entity's timeline gains 3+ entries in 7 days | "Activity spike on [[X]]: [list]. **Propose Current Understanding rewrite** in the next Entity Updates block (per §6) — route deterministically as a rewrite proposal, not as 'may need rewrite'." |
| A Done task title implies an obvious follow-up (verb + downstream target) | "Closure unlocks: [[X]] is done — propose follow-up task: [draft]." → a task; shows in the weekly table's `Next thing` cell. |
| Two clients receive the same KOL / partner / vendor activation | "Vendor reuse: [[X]] active for [[A]] and [[B]] — track aggregate spend / reuse learnings." |
| Same intervention pattern (engagement mechanic, PR posture, content cadence, structural fix) applied at 2+ clients with directionally consistent outcomes | "Cross-client playbook candidate: [pattern]. Active at [[A]] and [[B]]; consider formalising for reuse." Distinct from vendor reuse (vendors) and blocker convergence (entities) — this is technique reuse. |
| Invoice / payment named in Daily.md without a `/Tasks.md` task or Deliverables Notes entry | "Money loop missing: [[X]] invoice has no tracking surface. Propose Notes entry." → **C2** (money has no quiet tier); `⚖️` if it needs your call, else a task. |
| Entity role transition (departure, role change, handover) | "Handoff to track: [[X]] → [[Y]]. Affects the Deliverables.md agency-team line for [client(s)]. Propose updates." A handover moves **open loops, not account names** — name every open item and who receives it (CLAUDE.md §1 handover rule). |
| Inbox.md non-empty for ≥48h | "Inbox aging: process Inbox." |
| New task tag (beyond `#waiting` / `#upsell` / `#deliverable`) observed in this run not in the Task format catalogue above | "Tag drift: `#[tag]` seen on [task title]; propose Schema Update via Schema Updates block (see ## Schema evolution below)." → Vault hygiene, never the report body. |
| Done task closed but the result is not visible (deal terms not signed, PR not published, deliverable not shipped) for 7+ days post-closure | "Result unconfirmed: [[task title]] marked Done [date]; no visible result event. Verify before logging an entity timeline entry (per §4 Done semantics)." |
| Same blocker / theme / pattern named in 3+ daily-or-weekly reports across trailing 21 days | **Mechanical: the thread's age counter carries it, not prose** (written `N days` in item metadata; compact `dN` in weekly table cells). 7 days+ → its `You owe` cell must name a next action. 14 days+ → it owes a `⚖️ Your call` binary (push / kill / accept), which stays until you answer in the backtick under it. 21 days+ → it trips in its own right, naming what it now blocks. **No re-diagnosis in prose at any stage** — that is the no-repeat rule. Feeds the weekly `🧠 Coach` compounding check. Uses the Templates.md "Daily.md trailing-window read". |
| Client `Deliverables.md ## Health` drops a level (🟢→🟡 or 🟡→🔴) since last assessment | "Client cooling: [[X]] [old]→[new] — [signal] → [move]." A **C5** trip (the trip is the report line) or a `⚖️` binary, never a section. The `❤` column catches up on the next weekly table. |
| Client `Deliverables.md ## Trajectory` arc changes since last report (main thread recomputes at the merge step) | "Trajectory shift: [[X]] [old arc]→[new arc] — [evidence] → [move]." A **C6** trip + the row's `Next thing` cell; the new arc owns the ⭐ slot of that client's next team message (Templates.md message-blocks spec). |
| A material detail in a transcript / note / Slack / DM / **Team Brain Telegram pull** (if you run one) not yet reflected in any task or prior report, that changes the picture | "Hidden: [[X]] said/did [detail] (source) — [why it matters] → [move]." A `💡` card. Transcripts and the Brain's `sources/telegram/` files are the prime sources — the per-client agent returns both raw (transcript read is mandatory when present, per §9). |
| An open loop a client owns, or a topic raised in a recent meeting they'll likely follow up on | "Get ahead: [[client]] will likely raise [X] → put it on the table first." A `💡` card (lens L11 when a call is booked). |
| Client names an unmet need / recurring pain / adjacent goal that maps to an agency capability, OR a cross-client playbook that worked elsewhere applies here | "Opening: [evidence — what they said/did] → [value-add framing]; never a reactive discount." A `💡` card (lens L5 — default: give small extras free as delivered value; pitch only substantial scope, never twice); optionally propose an `#upsell` task Add. The upsell-detection trigger — grounded in evidence, not manufactured. |
| A meeting with no note · a failed surface read · a stale or off Brain pull | → **C10**, and it fires even on an otherwise silent day. This is the condition that makes the other nine trustworthy. |

These route into the §7 skeleton sections per the "Intelligence is the entire report" routing table — **a trip in its meaning section (`Needs you today` / `What changed` / `Waiting on others` / `Gone quiet`) for anything a condition catches, age counters + `⚖️ Your call` for recurrences and stuck threads, `💡 Worth knowing` cards for hidden detail / get-ahead-of-client / grounded upsell openings, `Your day` for dated events, and `📋 Clients` + `🧠 Coach` (weekly only) for state and craft.** Never a standalone Intelligence H3, and never a second prose pass over a thread already argued.

## Schema evolution

CLAUDE.md is a living schema. It evolves through observed reality, not through Claude's invention.

**Add a rule when:**
- Claude observes a pattern you have used 3+ times in distinct contexts that isn't in CLAUDE.md
- A new client / surface / convention emerges
- You give explicit guidance ("from now on…")

**Prune a rule when:**
- It hasn't fired in 90+ days
- It contradicts current practice
- A simpler rule subsumes it

**Process:** Claude proposes edits in a **Schema Updates** chat block (same shape as Entity / Deliverables Updates per §6). Format: `**Add §X**: [proposed text]`, `**Trim §Y**: [reason]`, `**Revise §Z**: [diff]`. Reply with `update all` / individual / `skip`.

**Triggers:** quarterly `review schema` (see §11) OR ad-hoc when Claude detects a pattern repeat or contradiction.

## Lint vault

Health-check pass run by `lint vault` trigger OR silently each report (per CLAUDE.md §7 step 4).

**Mechanical checks run scripted:** run `python3 .scripts/lint.py` (Bash) first — it covers the deterministic checks (broken wiki-links, timeline order, frontmatter drift, registry staleness, unswept `[x]`, missing Source lines, Inbox age, Index refresh age, rotation-overdue, file-size warnings, roster completeness, relative-time phrases, stale dated facts, delivery-log gaps, Daily/Log structural integrity, write-claim mismatches, Watchboard coverage, the exception-brief contract, Spend + ledger integrity) and prints markdown sections. Merge its output verbatim into `/System/Vault hygiene.md`; Claude runs only the judgment checks the script can't (delivery-log lag borderlines, health early-warning, stale-task triage, transcript-diff verification, Index canonical-home mismatches). Script errors or a missing script = `protocol-incomplete`, never a silent skip. Configure the script's `CONFIG` block once (private paths, internal accounts) — see `SETUP.md`.

**Mechanical fixes are direct-write:** offenders whose fix is rule-determined get fixed silently during the lint step, logged in the run entry — timeline re-sorts to newest-first (`python3 .scripts/resort_timeline.py <file>`), alias-typo link fixes per the CLAUDE.md §5 alias table, `last_updated` bumps. Judgment fixes (stub-or-drop a broken link, notability calls, structural consolidation) still route to the digest / proposal blocks. This closes the carried-offender loop — a mechanical offender must not survive two consecutive lints.

### Checks

- Entity files where `last_updated` < most recent timeline date → **frontmatter drift**.
- Entity files with `last_verified` > 90 days → propose Current Understanding re-examination.
- Wiki-links pointing to missing files → **broken links** (source file + missing target).
- Active-client `Deliverables.md` Delivery log with no entries in 7+ days while Done closures exist for that client → **delivery-log lag**.
- Open `/Tasks.md` tasks per CLAUDE.md §3 stale detection (overdue / stale-active / stuck `[/]` ≥3 days / rolling `[>]` ≥3 rolls / demote-or-decide / `#waiting`-too-long ≥7 days / bucket lag).
- Entity timeline entries out of newest-first order.
- Entity file containing more than one `### Timeline` / `## Timeline` section → **structural drift** (surface file; propose consolidation, newest-first).
- `/Archive/Tasks Archive.md` or entity Timeline entries missing a Source line.
- `/Inbox.md` non-empty for ≥48h.
- `/System/Index.md` `last_refreshed` > 24h.
- `System/Surfaces.md` `last_confirmed` > 7 days → **registry stale** — propose Friday confirmation. (`System/CompetitiveWatch.md` is exempt — market watch is manual-only; no staleness flag.)
- Channel ID mention-harvested in a recent `/System/Log.md` run manifest but absent from `System/Surfaces.md` → **unregistered channel** — propose adding it (with ID).
- **System/Index.md fact without canonical home** — for each non-empty `/System/Index.md` line, verify its linked canonical home (per CLAUDE.md §13) actually holds the fact. Mismatches = routing errors; surface with offending `/System/Index.md` line + missing target.
- Same Deliverables item carried unresolved across 2+ Friday write passes (per §8) → escalate as discipline pattern.
- Client `Deliverables.md ## Health` 🟡/🔴 with `last_assessed` older than the latest report run, OR a 🔴 persisting across 2+ weekly assessments → **cooling-client early-warning** — surface client + signal; it becomes the `❤` colour on that client's row, and the *change* earns one trip or a `⚖️` binary. A 🔴 carrying a `red-accepted:` line (Templates.md Health schema) is exempt until its named driver changes.
- Message-scoped client (active + external comms) `Deliverables.md` missing a `## Trajectory` block, or its `as-of` >30 days old → **trajectory stale** (the merge-step gate should have caught this — a lint hit here means the gate was skipped; surface client + `as-of`).
- A meeting note containing a `### Transcript` whose run's `/System/Log.md` manifest does not record `diff run: yes` for it → **transcript not diffed** (summary-vs-transcript diff skipped; surface note path).
- An extracted action-item candidate in a run with NO disposition (`create` / `update` / `watch` / `assist` / `not-a-task`) in that run's disposition ledger → **undisposed-candidate** (silent-drop guard; surface the candidate + run date). Replaces the old draft-anchored task-reconciliation check.
- A `[x]` done task still present in `/Tasks.md` after a daily / Monday / Friday report ran → **done-sweep lag** (the sweep didn't fire; surface task + run date).
- No end-of-run git commit for the latest file-writing run (`git log` vs `/System/Log.md` top entry) → **run-commit missing** (the next run can't `git diff` your between-run task changes; replaces the old `task-snapshot` check).
- `/Tasks.md` carrying unswept `[x]` tasks, or growing unbounded → **active-file hygiene** (done belongs in `/Archive/Tasks Archive.md`).
- Active ClientRoster client missing its `## [Client]` Tasks.md section, `/[Client]/` folder, or `Deliverables.md` — OR an active client entity (`type: client, status: active`) with no roster row → **roster completeness** (loud-failure onboarding check: a client signed on a Monday had zero system presence until a schema review caught it the next day). Companies pages for accounts another AM leads carry `book: other-am` in frontmatter and are exempt.
- Companies/Deliverables frontmatter `type`/`status` off the Templates.md catalogues → **frontmatter value drift** (catches inversions like `type: prospect / status: client`).
- `/Daily.md` or `/System/Log.md` holding entries older than 35 days after the monthly rotation window (the 5th, §7) → **rotation-overdue** (run `.scripts/rotate.py`).

**The checks that would have caught a month of silent drift:**

- A **relative-time phrase** in any `Deliverables.md` `## Health` / `## Trajectory` / `## Notes` block — `days since`, `N days ago`, `weeks ago`, `last week`, `recently`, `currently`, `as of now`, `same-day` → **frozen-counter risk**. Stored counts are right for one day and wrong forever after (a 🟢 once sat on a frozen counter while the account had gone 🔴; a `same-day` claim sat seven days wrong). Store `YYYY-MM-DD`; compute age at read time.
- A **dated fact at or before today** in `## Scope` / `## Contract & terms` / `## Notes` / `## Trajectory` still written in the future tense, with no `[confirm:]` marker → **stale dated fact** (§8 stale-fact guard). Surface the client + the offending line.
- A **delivery-type item in `/Archive/Tasks Archive.md`** with no matching row in that client's `## Delivery log` → **delivery-log gap**. Match on client + date window + title overlap; report the archived item and the client file. This is the cross-check for the §4 sweep-time write — dozens of deliverables went unlogged in one month before it existed.
- A run whose `/System/Log.md` entry **claims a write the run-commit does not contain** → **write-claim mismatch**. Compare the entry's `Writes:` list against `git show --stat <that run's commit>`. Two runs once claimed to write `/System/Vault hygiene.md` and neither did; the log asserted it for two weeks. **A claimed write that never happened is worse than a skipped step, because it stops anyone looking.**
- A `/Daily.md` entry heading that is **not top-level `## YYYY-MM-DD`** — a dated entry nested under another entry's heading level → **entry nesting**. Two reports once lost their `##` headers and were swallowed by neighbouring entries, which broke every trailing-window read that relied on the `^## \d{4}` grep.
- `/System/Log.md` entries **out of newest-first order** → **log order drift** (the top sweep-bearing entry is `last_run_ts`; a misordered file silently corrupts every delta window and Slack `oldest` epoch after it).
- A **report run missing from `/System/Log.md`** — a `run:` commit in git history with no corresponding `/System/Log.md` entry → **unlogged run**. Two runs once committed files and never logged, leaving `last_run_ts` wrong by 27+ hours.

**The exception brief (`System/Watchboard.md`):**

- An **`active` ClientRoster client with no threshold row** in `System/Watchboard.md` → **watchboard gap**. The daily reports only what trips a condition, so a client without thresholds silently never trips. This is the one failure that makes the whole shape lie, so it is loud.
- `System/Watchboard.md` **`last_tuned` older than 14 days** → **thresholds untuned**. Exception reporting decays into noise when nobody revisits the limits; the Friday tuning pass is what stops that, and this check is how a skipped pass shows up.
- A `/Daily.md` entry with **no coverage footer** (match `*checked …*` / `*Checked …*`) → **unreadable silence**. Without the footer a quiet report is indistinguishable from a broken run, which defeats the point of reporting exceptions at all.
- **Word budgets are not a check.** Length is governed by the Simplified Technical English rules in Templates.md "Report voice" (20 words per descriptive sentence, 25 per instruction). The live length checks are the exception-brief contract: sentence length, ≤4 `💡` cards, footer present.
- The **orphaned-entry detector** uses the coverage footer as each entry's terminating marker — the marker appearing twice inside one dated entry means a `##` header was deleted. (If you migrated from an older report shape, set the script's `CUTOVER` constant so pre-cutover entries are skipped.)

### Output contract (executable, not narrative)

Writes `/System/Vault hygiene.md`:
- **Replace contents** (don't append).
- Set `last_lint: <YYYY-MM-DD HH:MM>` at top.
- Each check above emits **either** `0 offenders` **or** a bulleted list of files + missing targets.
- **Soft assertions** ("looks fine", "no obvious drift") = protocol-incomplete.

Monday/Friday reports embed a **decisions-only digest** in `## Vault hygiene` — only offender lines that need a decision from you (≤5), **quoted from this file** (never re-judged or paraphrased into a softer verdict), + a link to `/System/Vault hygiene.md` for the full lint. Lint runs **before** the report writes its subsection; the report quotes the lint, doesn't invent the verdict.
