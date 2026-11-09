# Schemas

Task format, the ownership table, the validator contract, lint checks, and how rules evolve. Loaded by `lint vault`, `review schema` and on schema or tag drift. *(The analysis-trigger catalogue lives in `System/Intelligence.md` "Analysis triggers" — one home.)*

## Task format + tags

Active tasks live in `/Tasks.md`; done history in `/Archive/Tasks Archive.md`. Skeleton → `System/Templates.md` "Tasks.md skeleton".

- **The Brief** is a `> [!brief]` callout under a `## Brief` heading, above the first `## [Client]` heading, replaced on the day's first sync and updated in place on a same-day sync (CLAUDE.md §7). The heading lets you fold it in Obsidian; it is not a client section. It holds no checkboxes; the validator and lint skip the section. Shape → Templates "The Brief".
- **The Standup** is a `### Standup` block at the top of a client section, written on the day's first sync for a client with deliverables (CLAUDE.md §7a). It is not a bucket. It holds no checkboxes in any list style (validator error `STANDUP_CHECKBOX`), sits above the first bucket (warning `STANDUP_PLACEMENT`), and runs to the next heading or a `No outstanding tasks` line; the validator skips its lines, and hand edits inside it are not task edits. Shape → Templates "The Standup".
- **Client = `## [Client]` section**, every active account (`## [Agency internal]` included), in `System/ClientRoster.md` board order. A section with no open tasks shows `No outstanding tasks`. Random or archived-client tasks → `## [Agency internal]`. Your own projects that are not clients may take sections right after it, with no roster row or agent.
- **Bucket = `###` subsection:** `Overdue` (`📅` passed on a `[ ]` task) / `Today` (due today + daily-recurring) / `Tomorrow` / `This Week` (week starts Monday) / `Coming Up` / `Backlog` (no ETA or paused). Omit empty buckets.
- **Ordering is manual:** due first (oldest overdue → soonest → undated last), then priority.
- **State:** `[ ]` open · `[/]` in progress, yours · `[>]` in progress, waiting on someone (`#waiting` + a blocker note) · `[x]` done, swept next sync. `[/]` and `[>]` never sit in Backlog or Overdue; on Ingest they roll `📅` to today and keep their mark; rolling 3+ syncs → finish or demote.
- **Title:** opens with a verb (`Answer`, `Send`, `Get`, `Decide:`), then the thing, then the person. It names the client or brand, because a task app shows the title with no section around it. 100 characters or fewer (validator warning `TITLE_TOO_LONG`); the detail goes in bullet 1. No date in the title unless the date is the point. A `#deliverable` tracker is a noun phrase (`Acme launch teaser thread`).
- **Priority:** every open task carries exactly one of 🔺 ⏫ 🔼 🔽 (Obsidian order, highest first; validator warnings `PRIORITY_MISSING` and `MULTIPLE_PRIORITIES`; ⏬ is tolerated and reads as 🔽). What each level means:
  - 🔺 **p1 — rare.** One or two tasks on the whole board at most.
  - ⏫ **p2 — a missed deadline causes an issue.** Every daily or recurring client deliverable (posts, articles, replies, newsletter sends, client-group updates), a task with a hard client deadline, and a task that gates one (a review before today's post, a signature the terms wait on).
  - 🔼 **p3 — most tasks.** Work that matters but survives a day's slip: answers, chases, `#deliverable` trackers, planning, internal cadences.
  - 🔽 **p4 — added value, not a deliverable.** No issue if it slips: optional posts, parked ideas, upsell pricing, internal tool fixes. ⏬ reads as p4.
  - Most tasks are p3 or p2. A new task takes its level on creation; the sync re-checks it when the task's deadline or role changes.
- **Due:** `📅 YYYY-MM-DD` drives bucketing; `🛫` and `⏳` are tolerated and bucket the same way when no `📅` is present. New tasks default to `📅` today. A hard deadline that is not the surface date goes in bullet 1 as `Deadline: YYYY-MM-DD`. **Recurring:** `🔁 <rule>`.
- **Decide tasks:** `- [ ] Decide: A or B?` for a decision only you can make. `📅` today. Bullet 1 carries the binary and what it blocks; your backtick carries the answer. Overdue 7+ days → bullet 1 names what it blocks; 14+ days → 🔺.
- **Context contract:** two bullets per task, fixed roles, fixed order. Bullet 1 = state + next move, rewritten in place every run, never appended to; exactly one bold span, opening within the first two words (a leading date is not allowed in front of it). Bullet 2 = `Since <date> —` origin, written once, never grown, no bold: who asked and where, in words, then the `Source:` clause (`Since Jun 20 — Dana asked on the weekly sync. Source: [[Acme Protocol weekly sync, 2026-06-20]]`). A bare link is a source, not an origin. **200 characters per bullet**, Source clause included. A third Claude bullet is a defect: fold it into bullet 1. What does not fit goes to its canonical home (CLAUDE.md §13) and the bullet links there; verify it is there before trimming. Standing recurring work may carry bullet 1 alone or nothing. Quote only where the exact wording is what gets acted on.
- **Client heading preamble:** two sentences, then a link. The standing condition lives here; the case history lives in `Deliverables.md`, `/Companies/` or the roster.
- **Tags:** `#waiting` (a task someone else owes; a note names who and what) · `#upsell` (grounded upsell) · `#deliverable` (below). Anything else is tag drift → Schema Update.
- **`#deliverable` — team-owned deliverable trackers.** A deliverable the team executes on one of your accounts gets a `[ ]` tracker so it never leaves your awareness. State is `[ ]` only (a `[/]` or `[>]` tracker is validator warning `DELIVERABLE_STATE`). Backlog by default, no `📅`, exempt from the today default and the stale pushes. Bullet 1 names the **owner** and, when known, `Client ETA: YYYY-MM-DD`. When it ships → `[x]` → sweep + Delivery-log row. A tracker whose Client ETA passed with no delivery shows in the weekly `Blocker` cell and owes a `Decide:` task at 14 days. Do not duplicate recurring Scope cadences; track in-flight one-offs. *(Worked example: Riley owes Acme Protocol the launch-week teaser thread — `#deliverable`, `Client ETA: 2026-06-30`.)*
- **Daily cadence tasks.** Each `**Daily standup**` cadence line in a client's `Deliverables.md` Scope also sits in that client's section as an untagged 🔁 recurring task: the title names the deliverable, the rule carries the cadence days (`🔁 every day`, `🔁 every weekday`, `🔁 every week on …`), a required line takes ⏫, an optional line says `(optional)` and takes 🔽, and a "days with a card" line takes the content calendar's current days. The sync adds, removes or re-rules the task in the same run as its cadence line changes. They are not `#deliverable` trackers, may carry bullet 1 alone or nothing, and the standup does not repeat them under **In progress**.
- **Sub-bullets:** a plain `- context` bullet is Claude's; a `` - `backtick` `` bullet is your input channel (CLAUDE.md §10). Wiki-links allowed. Every appended note is its own indented `    - ` line (validator `JOINED_CONTEXT_BULLET`).
- **No blank line between tasks.** A task and its sub-bullets are one block; the next `- [ ]` follows immediately. Blank lines separate sections and buckets only.
- **Secondary task app (optional, `System/Task app.md`).** `/Tasks.md` stays the tracking location whether or not the module is on. When it is `status: on`, app task IDs never go on `Tasks.md` lines; the module's ID map (`System/Task app map.md`, grep-only) links them.
- No API, no board engine: the main thread reads and direct-writes the file.

## Ownership — who gets the task

Applied to every candidate, in order. The first matching step decides. It replaces two older sentences ("under-creating is the failure mode" and "over-assigning is the failure mode") that pulled in opposite directions.

| Step | Condition | Disposition |
|---|---|---|
| 1 | You named it: a backtick, a chat instruction, a line in `### My notes` | Yours. Create. |
| 2 | You said it is not yours: `Not mine` / `Not for me` / `Not a task`, anywhere, incl. the archive for 30 days | Not a task. Never recreated. |
| 3 | A senior (the people in `System/ClientRoster.md` "Team routing") names you in an internal meeting, channel or DM | Yours. Create. No role triage. |
| 4 | A client asks the agency on one of your accounts | Yours to answer or route. Create. C9 counts the days. |
| 5 | A transcript names you, inside your role on that account (lead: comms, coordination, decisions, money; support / single-deliverable: the named workstream only) | Yours. Create. |
| 6 | A transcript names you outside your role on that account | One task per source: *Confirm with [lead] whether X is yours.* Never N tasks. |
| 7 | Only an AI summary names you, or two recorders disagree on the owner | Inside role → create with 🔽 and `confirm owner` opening bullet 1. Outside role → watch. |
| 8 | Nobody is named and the work is team execution (design, content, dev, SEO) on your account | `#deliverable` tracker if client-visible with an ETA; otherwise watch. |
| 9 | An agency-wide ask in a company-wide channel (Surfaces "Agency-internal channels") that names nobody | Watch. It reaches the board only if step 1 or 3 later applies. |
| 10 | A decision only you can make | `Decide:` task. |
| 11 | Still in doubt | Doubt about *whose* → step 6 or 7. Doubt about *whether it is a task* → `assist` (context on the nearest existing task), not a new checkbox. |

`light` and archived accounts produce nothing at any step. Team-owned deliverables stay awareness rows, `[ ]` only.

### Tasks.md validator

`python3 .scripts/validate_tasks.py` (`--date YYYY-MM-DD` for reproducible runs; `--json` for machine output). A read-only post-write gate, never a task engine or auto-fixer. Run after every `/Tasks.md` write, before the run-commit.

Checks: client headings, allowed buckets, duplicate sections, tasks outside a bucket · canonical states · parseable, non-duplicated date and recurrence metadata · exactly one priority marker on an open task (`MULTIPLE_PRIORITIES`, `PRIORITY_MISSING`, warnings) · a title of 100 characters or fewer (`TITLE_TOO_LONG`, warning) · approved tags · `[>]` paired with `#waiting` + a blocker-naming bullet · status/date-to-bucket agreement incl. the Today roll · exact and near-duplicate open tasks within a client · notes glued onto an existing line · exactly one open successor for a completed recurring occurrence · `No outstanding tasks` markers · `#deliverable` trackers `[ ]` only (`DELIVERABLE_STATE`) · no checkbox inside a `### Standup` block (`STANDUP_CHECKBOX`, error) and the block above the first bucket (`STANDUP_PLACEMENT`, warning) · the context contract (`CONTEXT_TOO_LONG` / `CONTEXT_BULLET_COUNT` / `BOLD_PLACEMENT`, warnings). The `## Brief` section is ignored, and so is a Brief callout above the first heading.

Exit: `0` no structural errors · `1` errors (or any warning with `--strict-warnings`) · `2` invocation or file error. Summary: `Tasks validation: N passed · N warnings · N errors` + line-addressed findings. Structural errors are protocol-incomplete until fixed; every warning gets `fixed` / `accepted` / `deferred` + reason. Regression suite: `python3 -m unittest discover -s .scripts/tests -v`.

## Schema evolution

`System/CLAUDE.md` is a living schema; it evolves through observed reality, not invention.

- **Add a rule** when you have used a pattern 3+ times in distinct contexts, a new client / surface / convention appears, or you say "from now on".
- **Prune a rule** when it has not fired in 90+ days, contradicts current practice, or a simpler rule subsumes it.
- **Process:** Claude proposes in a **Schema Updates** chat block (`Add §X` / `Trim §Y` / `Revise §Z`); reply `update all` / individual / `skip`. Triggers: quarterly `review schema`, or ad-hoc on a repeat or contradiction. `System/CLAUDE.md` and this file are the only files still behind a proposal (CLAUDE.md §6).

### Rule history

The lessons behind the current rules, newest first. Add one line per accepted Schema Update; the detail lives in the Log entry of that run.

- **A system review closes what nobody runs.** A sync logged "lint ✓" while the script showed offenders and the hygiene file was days old → `lint.py --write` and a quoted summary line. Lint read the previous day's Brief → the final gates run after the Brief. A regression test failed unseen for a week → the suite runs on the Friday pass. A trial module sat past its review with no recorded answer → a trial-review check. Un-triaged channels waited for months → a 14-day limit. Three files each described the sync order → one "Sync run order" in Templates.
- **New alarms, not all alarms.** The Brief header counted every trip, so it read the same on most days: the same blockers tripped again each morning. It now counts new alarms; carried trips live on their tasks (Watchboard "New and carried"). Brief lines are capped at 280 characters, `Day` became `Today` and `Ahead`, and sources are in plain words.
- **Titles, levels and origins are checked.** A title rule, a warning for an open task with no priority level, and an origin bullet told in words: most origin bullets had become bare links.
- **Lean loads.** The task-app ID map moved to its own grep-only file, the advice ledger keeps live rows only, the Index holds open items only, and the Log is read by grep, never in full.
- **Secondary task app, vault first.** Working from a phone-friendly task app is useful, but a second source of truth splits the board. The vault stays the tracking location; the app is an optional mirror that every sync reconciles (`System/Task app.md`).
- **Priority meanings.** Markers without meanings drifted to "everything is high". Four defined levels keep p1 scarce and put every recurring client deliverable at p2.
- **Daily cadence tasks on the board.** Cadence lines lived only in Scope and the standup block, out of sight where the work is tracked. They now also sit on the board as 🔁 tasks, kept in step by the sync.
- **Audits find rules nobody runs.** A periodic audit found a check listed in the lint contract but run by neither the script nor the judgment list, a memory store that moved so its memories went unchecked, and a lint-flagged rotation skipped silently. Each fix moved the step into the script or the merge checklist.
- **The per-client standup.** A daily team message per client, built from Scope cadence lines and the content calendar's cards (`.scripts/standup.py`) so no link is typed by hand. First sync of the day only, never in chat.
- **A shared brain replaced by per-client repos.** A shared read surface that went offline cost a check on every sync for weeks. Per-client repos the sync pushes to replaced it; an offboarded client's repo takes a final update and freezes.
- **The `## Brief` heading.** Added by hand to fold the Brief; the validator read it as an empty client and lint lost the callout, so both skip the section.
- **A session review → the recorder sweep and limits.** Calls copied from the recorder by hand again and again → the sync's recorder sweep (CLAUDE.md §9). Repeated length corrections → length limits (`System/Execution.md` §4). Wrong-tool runs → a tool table with one fallback rule (Execution §6). A blocker condition that fired on every client every day → a retire rule and an edge trigger, computed by `.scripts/confirm_ages.py` because agents misread "crossed since the last sync". Archived clients left root folders → archive moves the folder + lint. Unfixable drift offenders in every lint → a 7-day window. Testable lint rules live in `.scripts/lint_rules.py` with their own suite.
- **Board-first brief; the daily report file retired.** Nearly every decision slot in the old report file stayed empty while backtick notes on the board ran daily. The delivery surface was the failure, not the content. Decisions became `Decide:` tasks; 💡 lines dropped to 2 per sync.
- **Direct-write, no approval gate.** Every proposal block for weeks was answered `update all`; each cost a run, a Log entry and two commits. Git is the undo; `Revert` is the override.
- **One commit per run.** Half the commits were bookkeeping. Lint pairs a `run:` commit to its entry by timestamp.
- **Ownership table.** Archived tasks carried "not mine", and one was re-created at top priority the night after the refusal. The table above replaces two contradicting sentences; step 2 remembers a refusal for 30 days.
- **State files carry state.** A registry cell grew past 2,000 characters and registries carried run narratives. Cells cap at 200 characters (lint); history goes to the Log.
- **Status enum active / light / archived.** Four overlapping vocabularies collapsed to the two facts the runtime uses: sweep tier and message scope. One account had read `active` while being swept light.
- **Open questions are blockers.** A separate "unanswered question" condition carried undecided for weeks; a `[confirm:]` marker or an unanswered material question older than the blocker limit now trips C4.
- **Retired triggers.** Triggers with zero or one use in months were removed rather than kept "just in case".
- **The context contract.** Context per task grew more than fivefold once fanout agents returned evidence-rich manifests and every finding landed as a new sub-bullet. The prose rule alone did not hold; three validator warnings back it.
- **Aliases in their own file.** The table loaded on every session, including the majority that never resolve a name.
- **Log rotation at 14 days.** The run log grew past 600KB; execution entries outweighed sync entries.
- **`#deliverable` trackers are `[ ]` only.** A `[>]` tracker carried an accepted `BUCKET_MISMATCH` for many runs in a row.
- **New arrivals draw no agent;** a prospect is not an account until you say so. **A narrowed role never narrows the sweep;** a re-engagement once sat unseen for days under idle thresholds. **Support is a tier, or a label before an archive;** accounts moved to support scope were archived rather than worked. **Handover rule;** clients waited across a leave and the closures on return named no successor for live money items.

## Lint vault

Run by `lint vault` or silently on every sync (CLAUDE.md §7; Templates "Sync run order").

**Mechanical checks run scripted:** `python3 .scripts/lint.py --write` first. The script replaces `/System/Vault hygiene.md` itself and prints one summary line (`lint: N checks · N clean · N with offenders`); the Log entry quotes that line and never a typed "✓" (a sync once logged "0 offenders" while the script showed a dozen offender lines and the file was days old). Then append the judgment checks the script cannot run under `## Judgment checks` (delivery-log lag borderlines, health early-warning, stale-task triage, transcript-diff verification, Index canonical-home mismatches, unregistered channels from recent manifests, undisposed candidates, the Friday discipline pattern). On a sync it runs after the Brief and the standup, so the Brief contract reads the day's Brief and not the previous one. Script error or missing script = protocol-incomplete. The regression suite (`python3 -m unittest discover -s .scripts/tests`) runs on the Friday pass and after any script edit; a failing test is protocol-incomplete. The vault-specific values (the personal-boundary paths, the internal account names) sit in the script's `CONFIG` block at the top — set them once.

**Mechanical fixes are direct-write:** timeline re-sorts (`.scripts/resort_timeline.py`), alias-typo link fixes (`System/Aliases.md`), `last_updated` bumps, all logged. Judgment fixes (stub or drop a link, notability, structural consolidation) go to the digest. A mechanical offender must not survive two consecutive lints.

### Checks

Entities
- `last_updated` older than the newest Timeline date → **frontmatter drift**. `last_verified` >90 days on an entity linked to an active client → propose re-examination (archived-client entities are exempt).
- Broken wiki-links (source + missing target). Timeline out of newest-first order. More than one Timeline section → **structural drift**. Timeline / Tasks-Archive entries missing a Source line.
- Companies / Deliverables frontmatter `type` / `status` off the Templates catalogues → **frontmatter value drift**.

Tasks
- Stale detection per CLAUDE.md §3 (overdue, stale-active, stuck `[/]` ≥3d, demote-or-decide, `#waiting` ≥7d, bucket lag, `Decide:` age).
- `[x]` still present after a sync → **done-sweep lag**; `/Tasks.md` growing unbounded → **active-file hygiene**.
- A run candidate with no disposition → **undisposed candidate**.
- **Brief contract:** the `> [!brief]` callout under `## Brief` is ≤ 15 lines of ≤ 280 characters each, carries ≤ 2 💡 lines each citing an existing ledger id, and ends with the coverage line.

Deliverables
- Active client with no Delivery-log entry in 7+ days while Done closures exist → **delivery-log lag**. A delivery-type Done item with no matching row → **delivery-log gap**.
- Relative-time phrase (`days since`, `N days ago`, `last week`, `recently`, `currently`, …) in `## Health` / `## Trajectory` / `## Notes` → **frozen-counter risk**.
- Dated fact ≤ today in Scope / Contract / Notes / Trajectory still in the future tense with no `[confirm:]` → **stale dated fact**.
- `## Health` 🟡/🔴 with `last_assessed` older than the latest sync, or a 🔴 across 2+ weekly assessments with no `red-accepted:` → **cooling-client early-warning**.
- Message-scoped client missing `## Trajectory` or `as-of` >30d → **trajectory stale**. Active client missing `## Spend` → L9 blind.
- Same Deliverables item unresolved across 2+ Friday passes → discipline pattern.

Registries + coverage
- `System/Surfaces.md` `last_confirmed` >7d → **registry stale**. Channel ID mention-harvested in a recent Log manifest but absent from Surfaces → **unregistered channel**.
- A Surfaces "Un-triaged" row older than 14 days → **un-triaged aging** (the Friday pass archives it with a reason, asks you about it in the digest, or opens one `Decide:` task; Surfaces "Un-triaged").
- A `System/` file with `status: trial` in its frontmatter and a passed `review:` date → **trial review overdue** (Claude asks keep or stop in chat and records the answer in the file's frontmatter).
- `System/Task app.md` at `status: on` with a missing or placeholder `project_id`, an unparseable `last_pull_utc`, or a pull older than 48h → **task app pull stale**. At `status: off` the check prints "Module off — nothing to check".
- Active roster client missing its `## [Client]` Tasks section, `/[Client]/` folder or `Deliverables.md`, or an active client entity with no roster row → **roster completeness**.
- Active roster row with no threshold cells → **threshold gap** (its conditions can never trip). Watchboard `last_tuned` >14d → **thresholds untuned**.
- A table cell over 200 characters in `System/ClientRoster.md`, `Surfaces.md`, `Watchboard.md` or `BrainSync.md` → **state-cell bloat** (history belongs in the Log or a Timeline).
- A meeting note with `### Transcript` whose run manifest lacks `diff run: yes` → **transcript not diffed**.
- A local path named in a `System/` rule file (not the Log or Vault hygiene) or in Claude's memory (the store of the config dir in use, `CLAUDE_CONFIG_DIR`) that does not exist → **dead path**, one line per missing root.
- An archived roster client whose folder still sits at the vault root → **archive not moved** (`git mv` it under `/Archive/`).

Log + git
- `/System/Log.md` entries out of newest-first order → **log order drift**. A `run:` commit with no Log entry → **unlogged run**. A Log entry newer than the last commit → **run-commit missing**. A Log entry claiming a write its paired `run:` commit lacks → **write-claim mismatch**. A `run:` commit whose subject time is >5 min from its author time (trailing 7 days; older drift cannot be fixed) → **timestamp drift**.
- A 💡 line citing a ledger id that does not exist; a ledger row `open` >14d → expire or act; an `open` row on an archived client → expire; a row over 200 characters → **ledger row bloat**.
- `/System/Index.md` `last_refreshed` >24h; an Index line whose linked canonical home does not hold the fact → routing error. A cell over 200 characters, a bullet over 300, or a line marked resolved (✅) → **Index contract** (CLAUDE.md §15: open items only).
- `/Inbox.md` holding an unprocessed bullet (no `✅ ADDED`) ≥48h → **inbox aging**.
- `/System/Log.md` entries >14 days old, or the file >500KB → **rotation-overdue** (run `.scripts/rotate.py`).

### Output contract

`lint.py --write` writes `/System/Vault hygiene.md` (replace contents): `last_lint: <YYYY-MM-DD HH:MM>` at top; each check emits `0 offenders` or a bulleted list of files + targets; the judgment checks follow under `## Judgment checks`. Soft assertions ("looks fine") = protocol-incomplete. Weeklies quote a **decisions-only digest** (≤5 offender lines needing your decision + a link) in the chat digest.
