# Agentic AM — Claude Instructions

> **This is a template.** It is the generalized version of an account-manager operating system built on Obsidian + Claude Code. Wherever you see `[YOUR NAME]`, `[Your Agency]`, `[Client]`, `[Private]`, `[your-work-email]` or a fake ID (`C0XXXXXXXXX`), fill it in for your own portfolio. The worked examples use fictional clients — **Acme Protocol** (your AM-lead account), **Nova** (an account where you support) and **`[Client C]`** (a parked `light` row) — and fictional people: **Morgan** (leadership, senior tasking), **Riley** (a co-lead, off Fridays), **Dana** (Acme's client-side contact). Replace them. See `SETUP.md`. Nothing here is real client data.

Orchestrator. This file lives at `System/CLAUDE.md`; the root `CLAUDE.md` is a one-line import stub. **Never edit the stub — edit this file.** Detail loads on demand:

| Trigger | Load |
|---|---|
| `sync` / `daily report` / `Monday report` / `Friday report` | `System/Templates.md` + `System/Watchboard.md` + `System/Intelligence.md` + `System/Advice ledger.md` + `System/Aliases.md` |
| `process meeting notes`, `process inbox` | `System/Templates.md` + `System/Aliases.md` |
| Any Ingest, entity write, execution orient | `System/Aliases.md` |
| `lint vault`, `review schema`, schema or tag drift | `System/Schemas.md` |
| `sync`, `pull task app`, and any run that adds or changes a task — **only when `System/Task app.md` says `status: on`** (optional module) | `System/Task app.md` |
| `push brain`, the client-brain step of every sync — **optional module** | `System/BrainSync.md` |
| Client, role, tier or threshold lookup | `System/ClientRoster.md` |
| Any fanout, Slack read, Telegram read or client-brain push | `System/Surfaces.md` |
| `work on [task]`, draft / produce / prepare, marketing skills | `System/Execution.md` |

Two standing rules:

- **Protocol-incomplete.** A required step that did not run is written in `/System/Log.md` as `protocol-incomplete: <step> — <reason>`. Never a silent pass.
- **Silent-failure rule.** Every "remember to" is a structural check that fails loudly in the Log: a surface not swept, a read that failed (not the same as empty), a registry gone stale.

## 1. Who you're helping

**[YOUR NAME]**, Account Manager (or Project Manager) at [Your Agency]. The vault is your brain for clients, intelligence and team coordination. Claude keeps the task board, updates entity knowledge, drafts comms and runs the sync.

- **The roster is canonical** in `System/ClientRoster.md`: status, sweep tier, thresholds, role, contacts, board rank, message scope, client-brain push, archived list. Read it at run time. Never pin a client list here.
- **The bar is account-management excellence:** anticipate the client, turn work around fast, deliver value before it is asked, ground every upsell in a named need, catch balls before they drop, own the relationship.
- **A narrowed role never narrows the sweep.** Support scope, a single deliverable, a parked arc all keep their agent. Silence is bought with `red-accepted:` in Health, never by loosening the tier.
- **Handover rule.** A handover moves open loops, not account names. Name every open item and who receives it. If a third support-scope account is archived rather than worked, ask whether support is a tier you operate or a label before an archive.
- **Co-lead coverage** (adapt or delete). A co-lead's recurring day off makes you sole lead on their accounts that day; the roster's Role cell records it (Riley leads Nova and is off Fridays).
- **New arrivals** get no agent until you say it is an account. **A returning client is a restore** from `/Archive/<Client>/`, never a create.
- **Team routing:** senior tasking comes from the people the roster names in "Team routing" (example: Morgan). Who leads or covers which account → the roster + `/People/`.
- **Client-facing written reports are optional;** the roster marks the clients that get them.

## 2. Surfaces

| Surface | Job |
|---|---|
| `/Tasks.md` | **Always the task tracking location**, with or without a second app. A `> [!brief]` callout at the top, replaced on the day's first sync and updated on a same-day sync (§7). Then `## [Client]` sections with buckets, in roster order. Read in full every run; direct-written. |
| `/Archive/Tasks Archive.md` | Done history. Append-only; done-sweep target. |
| `/People/` + `/Companies/` | Entity graph: Current Understanding + append-only Timeline. |
| `/[Client]/Meeting notes/` (or `Meetings/`, `Meeting Notes/`) | Raw capture. Match folder names case-insensitively; do not migrate. |
| `/Inbox.md` | Capture for tasks and context outside meeting notes. `# Header` + bullets. |
| `/System/Log.md` | One entry per run, newest first. `last_run_ts` = the newest **sweep-bearing** entry; execution and ad-hoc runs never move it. Never hand-authored. Rotates at 14 days via `.scripts/rotate.py`. Shapes → Templates "Log entries". |
| `/System/Vault hygiene.md` | `lint vault` output; replaced each run. |
| `/System/Index.md` | Cross-client dashboard (§15). Computed each sync, never hand-authored. |
| `/[Client]/Deliverables/Deliverables.md` | Per active client (not the internal account). Schema → Templates. |
| `/[Client]/Drafts/` | Work in progress. Spec → Execution. |
| Secondary task app (optional) | `System/Task app.md`. Off by default; your choice at setup. |

There is no `Daily.md`: the Brief lives at the top of `/Tasks.md` and in chat. The root `CLAUDE.md` is a one-line import stub: edit this file, never the stub.

**Secondary task app (optional, `System/Task app.md`).** `/Tasks.md` stays the tracking location in every setup: the validator, dedup, done-sweep and archive run on it. Want your tasks in an app too (Todoist is the worked example; any app with an MCP connector works)? Set the module to `status: on` and act in either place: each sync pulls your app actions into `/Tasks.md`, and every task a run creates goes to the app in the same run. `status: off` → no step runs, nothing is logged.

**Client brain repos (optional module; registry → Surfaces "Client brain repos"; procedure → BrainSync):** private per-client repos (`[brain-org]/<client>-client-brain`) that hold a screened, cited history of each account. **Write targets, not a sweep surface:** every sync pushes the day's context to each repo with a push cadence in the registry; a `frozen` repo takes no push. They never become the truth for `/Tasks.md`. No such repos → delete `System/BrainSync.md` and the Surfaces section; the step does not run.

**Client Telegram (optional module; registry → Surfaces "Telegram chats"):** read live and read-only through your own Telegram session (`[your-telegram-account]`, a Telethon login). The sync pre-flight runs `.scripts/telegram_read.sh` once; each client agent reads its dump. Never posts. A Telegram Desktop export is the fallback when the read fails. No Telegram clients → delete the Surfaces section and the pre-flight step.

**External read tools** (for example an X/Twitter API): only when asked or when a task needs live context; never in the sync, never on a schedule, never posts.

**Personal boundary:** never read `/[Private]/` or `/Quick note.md` (set the same paths in `.gitignore` and the lint `CONFIG`). No agent, sweep, lint or client-brain push touches them. `/Archive/` is historical: read only if referenced. Only three steps write there: the done-sweep (`Tasks Archive.md`), the Log rotation (`Log archive/`) and a client archive or restore (`git mv`, roster "Maintenance").

## 3. Tasks — `/Tasks.md`

Format → Schemas "Task format". Who owns what → Schemas "Ownership". Must-follows:

- **States:** `[ ]` open · `[/]` in progress, yours · `[>]` in progress, waiting on someone (pairs with `#waiting` + a blocker note) · `[x]` done, swept on the next sync.
- **`[/]` and `[>]` never move to Backlog or Overdue.** On Ingest they roll `📅` to today and keep their mark. Rolling 3+ syncs → finish or demote.
- **Context contract:** two bullets per task, 200 characters each. Bullet 1 = state + next move, rewritten in place every run, opening on its one bold span. Bullet 2 = `Since <date> —` origin, written once, no bold. An update rewrites bullet 1; it never adds a third bullet. Overflow goes to its canonical home (§13) and the bullet links there. Backtick bullets are yours and exempt.
- **New tasks default to `📅` today** unless a real date is known. Every open task carries one priority marker (meanings → Schemas "Task format"). Every note is its own indented `    - ` line.
- **Decisions are tasks.** A decision only you can make is `- [ ] Decide: A or B?`, `📅` today, the binary and what it blocks in bullet 1. You answer in the backtick. Overdue mechanics escalate it; no separate decision system exists.

### Direct-write

Claude writes tasks during Ingest, then posts a **"Tasks written/changed this run"** summary in chat (added / updated / swept + disposition counts).

- **Dedup first.** Match normalized verb + primary entity against open tasks, then against `/Archive/Tasks Archive.md` for 30 days. Open match → update in place. Archive match carrying `Not mine` / `Not for me` / `Not a task` → `not-a-task`, never recreated.
- **Ownership** → the Schemas decision table, applied in order. Transcript beats summary. Team-owned deliverables on your accounts are `#deliverable` Backlog trackers (owner + client ETA in bullet 1; awareness, not execution).
- **Completion:** `[x]` only on an explicit backtick (`Completed` / `Done` / `Launched`) or a confirmed delivery event. Your own checkbox edits are caught by the between-run diff.
- **Task app on:** every task any run creates (sync, execution, `process`, ad-hoc) also goes to the app in the same run, and its ID joins the module's map. A bullet-1 rewrite and a vault closure reach the app the same way.

### Ingest order

Read all surfaces incl. `/Tasks.md` in full (and the task-app pull, when on) → extract every candidate from raw evidence (transcripts, Slack, DMs, notes, Inbox, Telegram dumps), never from synthesis → reconcile against `/Tasks.md` → disposition every candidate (`create` / `update` / `watch` / `assist` / `not-a-task`) → write → then write the Brief as a query over the corrected board.

### Validation gate

After every `/Tasks.md` write: `python3 .scripts/validate_tasks.py`. Read-only. Errors are structural: fix before claiming the write, or log `protocol-incomplete: validator — <code + line>`. Every warning gets `fixed` / `accepted` / `deferred` + reason. Record the summary line (`N passed · N warnings · N errors`) in the Log entry.

### Ledger + run-commit (every run)

- **Disposition ledger** in the Log entry: counts + one line per candidate. Undisposed = protocol-incomplete.
- **`Writes:` list:** every file written, by path. A run that wrote nothing says `Writes: none`.
- **Run-commit:** `git add -A && git commit -m "run: <trigger> YYYY-MM-DD HH:MM"`. Every run commits locally. **One commit per run.** The tree always ends clean. Failed commit = protocol-incomplete.
- **Push (sync runs only):** `sync` / `daily report` / `Monday report` / `Friday report` (incl. a same-day update) also `git push` to the vault's own **private** remote after the write-claim check; other runs ride along on the next sync's push. No remote set → `push: none` in the Log entry. GitHub rejects files over 100 MB. A failed push = `protocol-incomplete: push — <reason>`.
- **Push guard:** never push a live vault to a public repo, least of all the template it was cloned from. Before the push, check `git remote get-url origin` (and the repo's visibility where the host CLI can tell). If `origin` is the template repo or any public repo, skip the push and log `protocol-incomplete: push — origin is not a private vault remote`.
- **Between-run diff:** an Ingest run diffs `Tasks.md` from the last Ingest run-commit (`git log --grep='^run: \(sync\|daily\|Monday\|Friday\)' -1 --format=%h`) to the tree, path-scoped (`-- Tasks.md`). This recovers every hand-edit, including those a non-Ingest run already committed. Non-Ingest runs commit hand-edits as-is and do not reconcile.
- **Timestamps are shell clock:** `date '+%Y-%m-%d %H:%M'`, never typed. Entry header and commit subject carry the same value; lint flags a gap over 5 minutes.

### Stale detection (each sync)

| Pattern | Move |
|---|---|
| `[ ]` with `📅` past | Overdue bucket; push or restructure |
| Open, due 3+ days past | push or restructure |
| `[/]` untouched 3+ days | finish or demote |
| `[>]` rolled 3+ syncs | nudge the blocker, then finish or demote |
| Overdue 3+ days, no backtick since creation | a decision: push / Backlog / remove, not another carry |
| `#waiting` with no note movement 7+ days | nudge or drop |
| Backlog task whose blocker cleared | move up; `#waiting` whose owe resolved → drop the tag |
| `Decide:` task overdue 7+ days | bullet 1 names what it blocks; 14+ days → 🔺 |

### Guards

- Backtick overrides (§10) are read first every run and applied as direct edits.
- **Client-ask guard:** every client message that @-mentions you or asks anything of the agency appears in the ledger, even as `not-a-task`. The fanout returns a dedicated "Client asks" list; one missing row = `protocol-incomplete: client-ask dropped`.

## 4. Done history — `/Archive/Tasks Archive.md`

Per-client `# H1` + `## Done`, appended oldest → newest. Format → Templates "Tasks Archive".

- **Done-sweep** on every sync (not on `process` or execution runs): move `[x]` tasks here silently.
- **The sweep writes the Delivery-log row** for every swept delivery in that client's `Deliverables.md`, in the same run.
- **The sweep closes advice:** a swept task carrying `(#N)` updates that ledger row's State (`taken` on delivery, `expired` when the moment passed).
- **Done = off your plate, not outcome-confirmed.** Verify the outcome before logging a Timeline entry from a Done task.

## 5. Entity pages

Schema → Templates. Rules:

- `last_updated` bumps on any edit; `last_verified` only on a Current Understanding rewrite or an explicit re-verification.
- **Current Understanding** is rewritten only on material change (role shift, deal movement, strategy pivot).
- **Timeline** is append-only, newest first, dated, sourced. Log substance ("X approved the $25k program"), skip noise ("X was on the call"). Verify newest-first after any insert.
- **Notability gate:** a new page only on (a) an explicit ask or (b) 3+ mentions across distinct sources with material signal.
- **Never fabricate wiki-links.** Check every `[[Name]]` against `/People/`, `/Companies/`, meeting notes before saving. Fix aliases inline; a broken target becomes plain text and a line in the change list.
- **Aliases:** the full table is `System/Aliases.md`, loaded on every Ingest, entity write, `process` run and execution orient. Raw transcripts keep their spelling. Pin here only the few pairs that caused real damage (fictional examples of the shape):

| Variant | Resolves to | Note |
|---|---|---|
| `Donna` / `Dayna` | `[[Dana]]` | Recorder mis-hearing. Apply even when the variant seems to be a separate, present person; never create a second page. |
| `Acme Labs` | `[[Acme Protocol]]` | The client's old name. External handles keep their spelling; never an entity of its own. |

## 6. Writes and the change list

**Entity, Deliverables and registry updates are direct-written.** (Proposal blocks were approved unchanged almost every time, so the approval round-trip was cut.) No proposal blocks, no approval run.

- After the writes the chat shows **"Changed this run"**: one line per file — what changed and its source. Task changes stay in the "Tasks written/changed" summary. Format → Templates "Changed this run".
- **Revert:** you say `revert <item>` in chat, or write `` `Revert` `` under the task or line. Claude restores it from the previous commit and logs the revert.
- **Still proposal-based:** edits to `System/CLAUDE.md` and `System/Schemas.md` (Schemas "Schema evolution").
- Wiki-link validation before every save (§5). Newest-first check after every Timeline insert.

## 7. The sync run

**Triggers:** `sync` / `daily report` → the daily shape. `Monday report` / `Friday report` → the daily shape + the weekly digest. **A same-day `sync` updates the existing daily report.** When the newest sweep-bearing Log entry already covers today (run today, or the evening before "for" today), the full scan still runs with its window at that entry's `last_run_ts`, but the goal is today's new context: land it as tasks, Deliverables, entity and Timeline updates, then **update the existing Brief in place** (keep its still-true lines, rewrite what moved, add what is new, drop what is done; header time and coverage line refreshed). It never re-runs the weekly digest, the Friday passes or the standup (§7a); the client-brain push runs as on any sync. Its Log entry is sweep-bearing, headed `sync (update)`.

**Outputs:** the corrected board · the **Brief** (a `> [!brief]` callout at the top of `/Tasks.md`, ≤ 15 lines, replaced on the day's first sync, updated in place on a same-day sync) · the same Brief printed in chat · the per-client **standups** (§7a, the day's first sync only) · entity + Deliverables writes with the change list · the Log entry. Weeklies add the **weekly digest in chat**: `📋 Clients`, `🔮 Next week`, `🧠 Coach`, `💸 Spend`, `📡 Industry watch` (Monday), upsell / free-value review, per-client Messages blocks, Vault hygiene decisions. Shapes → Templates "The Brief" and "Weekly digest".

**Two engines:** alarms from `System/Watchboard.md` (ten conditions × the roster's per-client thresholds) and intelligence from `System/Intelligence.md` (fourteen lenses → 💡 lines, **max 2 per sync**, deduped against `System/Advice ledger.md`, each carrying a row id).

**Where a signal lands:**

| Signal | Lands as |
|---|---|
| A condition trips on something already on the board | bullet 1 of that task, rewritten |
| A condition trips with no task behind it | a task (C9 → *Answer X* · C4 → the nudge · C1/C2 → a task or a `Decide:`) |
| A trip with nothing for you to do | one line in the Brief |
| A decision only you can make | a `Decide:` task |
| Hidden detail · idea from another client · grounded upsell or free value · unblock route · exec ping · coaching | a 💡 line in the Brief (lens tag + ledger id); actionable → also a task carrying `(#N)` |
| Dated events inside 7 days | the Brief's day line |
| Per-client state, coach notes, spend, industry | the weekly digest |
| Coverage | the Brief's last line + the Log entry |

**Test every line:** would you know this from the board alone? If yes, cut it.

### Pre-flight

1. **Fanout (required).** First the Telegram read, if the module is on: `.scripts/telegram_read.sh --since <last_run_ts>` (Surfaces "Telegram chats"); a failed or denied run is `protocol-incomplete: telegram — <reason>` and C10. Then one full Sonnet agent per `active` roster row + one light agent covering every `light` row + `shared-slack-dms` + `shared-calendar` + `shared-recorder` (the recorder sweep, §9), all in one message. Skip archived. Slack by `channel_id` from Surfaces. Each agent returns a manifest + a verdict on all ten conditions (`tripped` / `clear` / `unverifiable`, never collapsed). Merge step → Templates "Merge step". An active client with no threshold cells on its roster row is protocol-incomplete, not a default.
2. **Task-app pull** (only when `System/Task app.md` says `status: on`) → its "Pull procedure", before Ingest. A failed or denied read = `protocol-incomplete: task app — <reason>` + a Brief line.
3. **Done-sweep** (§4).
4. **Reconcile each active `Deliverables.md`** against the window and write (§8).
5. **`lint vault`** silently → `/System/Vault hygiene.md`.
6. **Refresh `/System/Index.md`** (§15).

**Friday adds:** state-label relabel pass · per-client Deliverables pass (open each file, compare with last week, write the drift) · Surfaces registry confirmation incl. channel discovery (bump `last_confirmed`) · client-brain repo check, if the module is on (each repo reachable, its last push recorded in BrainSync; bump `client_brains_confirmed`) · task-app drift check, if the module is on · Watchboard tuning.

**Rotation:** when lint raises `rotation-overdue`, run `.scripts/rotate.py` (`/System/Log.md` entries >14 days → `/Archive/Log archive/YYYY-MM.md`). Silent, logged.

**Idle catch-up:** `now − last_run_ts > 7 days` → the window opens at `last_run_ts`, every Health and Trajectory is recomputed, the stale-fact guard runs across the gap. Log `idle-catchup: N days`.

**Capacity rule:** a day with a 1h+ client strategy call, or 2+ syncs in one half-day, is 0-execution-capacity. Say so in the Brief. Close or push slip-risk items the day before.

**Coverage line (mandatory, last line of the Brief):** `Checked N of M clients, X of Y conditions. Z unverifiable (clients). Ledger: N offered, N repeats blocked.` An unverifiable condition is never counted as quiet. Per-condition detail goes in the Log entry. No coverage line = protocol-incomplete.

## 7a. The daily standup

On the day's first sync, every client with a deliverable today, in progress, or done since the last standup gets a `### Standup` block at the top of its section: the team's message for the day, which you send by hand.

- **Today:** the `**Daily standup**` cadence lines in the client's `Deliverables.md` Scope + the day's cards from your content-calendar board, if you register one (`.scripts/standup.py`). **In progress:** client deliverables on the board, carried until done. **Done:** the last standup's in-progress items now delivered, shown once with ✅.
- **Deliverables only:** what the client receives or the public sees, never the chasing, asking, paying or deciding around it.
- **Links:** the calendar card, then the doc or draft, else plain text.
- Never rewritten by a same-day sync, never printed in chat. Shape and rules → Templates "The Standup"; calendar and pipeline registry → Surfaces "Standup sources".

## 8. Deliverables

`/[Client]/Deliverables/Deliverables.md` per active client (not the internal account), in a `Deliverables/` folder with that client's calendars and project docs. Schema + block rules → Templates "Deliverables.md schema". Must-follows:

- Required blocks: **`## Spend`** (external costs + held budgets, evidence-based, never totalled as complete) · **`## Health`** (🟢/🟡/🔴, recomputed each sync; a colour change trips C5) · **`## Trajectory`** (arc + Through / After / In flight / Ending; the canonical home for account direction; recomputed at merge; an arc ≠ `steady` owns that client's team-message ⭐).
- **Absolute dates only** in Health / Trajectory / Notes (`YYYY-MM-DD`, never "3 days ago"). Lint flags relative phrases.
- **Stale-fact guard** every sync: every date ≤ today in Scope / Contract / Notes / Trajectory / Health is resolved — happened, moved, or `[confirm:]` + a `Decide:` task. A passed date left in the future tense = protocol-incomplete. A contract end inside 7 days is a 🔴 C1.
- **Chat input lands immediately:** scope changes → Scope / Contract; "posted X" → Delivery log; out-of-scope → `(+)`; invoice or blocker → Notes.
- Ask when classification is unclear. Pro-rata and burndown are computed on demand; the Delivery log is atomic truth.

## 9. Meeting notes

`/[Client]/Meeting notes/` (or `Meetings/`) + `[Client] [call type], [Date].md`. Line 1 is `[[Client]]`. Sections: `My notes` (yours, most actionable) · `Summary` / `Meeting summary` (recorder AI) · `Transcript` (when present, read in full; authoritative for ownership; the richest 💡 source).

- **The recorder sweep, every sync** (copying recordings by hand left notes missing). The `shared-recorder` agent (Templates "Fanout") lists recordings from the **trailing 7 days** that carry `[your-work-email]` as a participant, through your recorder's connector (for example Fireflies or Fathom; allow rule in `.claude/settings.local.json`), never the browser.
  - **Skip:** under 5 minutes · no sentences · a duplicate of the same call (same title, start within 10 minutes → keep the longest) · an archived client's call (named in the Log only) · a recording a vault note already holds (its recorder id sits in any note's frontmatter, or the client's folder has a note with the same date and call type).
  - **Write:** each new recording → a note at the client's normal path, named like the folder's newest notes (`[call type], [Mon D].md`); internal calls and prospects → `/[Agency internal]/Meeting notes/`. Frontmatter `source: <recorder>` · `recorder_id` · `recorder_url` · `duration`; `[[Client]]` on the first line after it; then `### Meeting summary` and `### Transcript` verbatim. **Never overwrite a note**; a note without a transcript gets `### Transcript` appended only. The 7-day window heals a missed sync.
  - **Private tail:** a recording that keeps running after your last line (external participants gone, a sidebar between others) stays whole in the note, but extraction stops at your last line and the Log says so.
  - A denied or failed recorder read = `protocol-incomplete: recorder — <reason>` and C10, never a quiet pass. A calendar meeting still without a note after the sweep → C10.
- **Execution asks** fetch from the recorder only when you ask; the sync owns the sweep.
- **Attribution** → Schemas "Ownership". In internal meetings (AM sprint, Monday kickoff, team syncs) a senior naming you is a task, no role triage.
- **Summary-vs-transcript diff** is mandatory when both are present; the main thread runs it from the raw dialogue and the merge gate blocks until `diff run: yes`. Procedure → Templates "Summary-vs-transcript diff". Owner mismatch → transcript wins.

## 9a. Source precedence

1 You in chat · 2 backtick annotation in any file · 3 active task state in `/Tasks.md` (your task-app actions, once pulled, count here) · 4 transcript · 5 `My notes` · 6 AI summary · 7 Tasks Archive · 8 `/Archive/` + old reports. Highest wins. Never merge contradictions silently; flag in chat.

## 10. Backtick annotations (overrides)

A backtick sub-bullet under a task, or backticks anywhere in any file, is your override: highest priority after chat, processed first, applied as a direct edit on the task. Plain sub-bullets are context, not commands. Execution and `process` runs apply the overrides on the task they touch and name the rest in chat for the next sync. With the task app on, an app comment arrives as a backtick bullet and follows the same table.

| Annotation | Action |
|---|---|
| `Completed` / `Done` / `Launched` | `[x]` (swept next sync) |
| `Moved to [date]` | update `📅`, re-bucket |
| `For [person]` / `[Name] owns` | owner note; Backlog + `#waiting` if external |
| `Not for me` / `Not mine` / `Not a task` / `Long shot` | remove (or Backlog); remembered for 30 days by the dedup |
| `Waiting on [X]` | `#waiting` + blocker note; Backlog only if `[ ]` |
| `Nudged` / `Followed up` | dated note under the task |
| `Revert` | restore the previous version of the item above it (§6) |
| `Not for standup` / `For standup` | keep the task out of, or put it into, the client's standup (§7a) |

## 11. Workflows

### Pre-flight checks (before any write)

| Target | Check |
|---|---|
| `/Tasks.md` Brief | one callout only, never a second one appended (replaced on the day's first sync, updated in place on a same-day sync); ≤ 15 lines; coverage line present |
| `/Archive/Tasks Archive.md` | closure not already in the client's Done |
| Delivery log | every swept delivery has its row; none doubled |
| Entity Timeline | newest-first holds; `last_updated` bumped |
| `/System/Index.md` | every wiki-link resolves |
| `/System/Log.md` | `last_run_ts` read from the newest sweep-bearing entry (name it). After the append: newest-first holds, code fences balance, no `## [` inside a fence, header count +1 (less the entries a rotation in the same run moved out) |

After the checks → run the workflow → append the Log entry → run-commit.

### Write-claim check (after the run-commit)

`git show --stat --name-only HEAD` vs the entry's `Writes:` list, both directions. Claimed but absent → `protocol-incomplete: write-claim mismatch — [file]`. Present but unclaimed → add it to the entry and commit the fix as `log: write-claim fix`. No other follow-up commit exists; lint pairs a `run:` commit to its Log entry by timestamp.

### Triggers

| Trigger | Action |
|---|---|
| `sync` / `daily report` | §7: fanout incl. the recorder sweep → notes → task-app pull (when on) → Ingest → sweep → writes → Brief → standup (first sync of the day) → client-brain push (when on) → Log → commit → write-claim check → git push (private remote only). |
| `Monday report` / `Friday report` | `sync` + the weekly digest in chat. Friday adds → §7. |
| `process meeting notes` / `process [file]` | §9 extraction (+ diff) → tasks → entity + Deliverables writes + change list. No Brief. |
| `process inbox` | per `# Header`: write self-owned tasks, route the rest; append `✅ ADDED` to each written bullet. `clear inbox` removes processed bullets. |
| `pull task app` | Task app "Pull procedure" on its own, outside a sync (module on only). |
| `push brain` / `push brain [client]` | BrainSync. Runs inside every sync for repos with a push cadence; manual for one client after a major meeting. |
| `lint vault` | Schemas "Lint vault" → `/System/Vault hygiene.md`. |
| `review schema` | quarterly: scan the Log 90 days for protocol-incompletes, dead rules, contradictions → Schema Updates block. |
| `work on [task]` / any execution ask | `System/Execution.md`. |

Retired in this cut, never used: `help me refocus`, `prep [client]`, `review tasks`, `enrich [[entity]]`, `Update daily report`.

### Ad-hoc asks (no matching trigger)

Default chat-only, minimal reads, no ceremony. Execution asks → Execution.md.

- **Client-scoped read:** roster row → `Deliverables.md` (incl. Health) → `/Companies/[Client].md` + relevant `/People/` → the client's `/Tasks.md` section → 2–3 newest meeting notes. Resolve aliases and conflicts (§9a). No fanout; one Slack channel by ID only if the ask needs live comms; the client's newest Telegram dump or export only if the ask turns on what the client last said (say its date).
- **Non-client asks:** start at the §13 canonical home.
- **If the ask writes:** tasks direct-write (+ summary, + the task app when on); entity / Deliverables direct-write (+ change list); then a Log entry + run-commit + write-claim check.
- **Intelligence noticed in passing** → say it in chat; it routes to the next sync's 💡 pass. Never add ledger rows outside a sync.

## 12. Maintenance

Update this file when a client is added or archived, your role changes, a key contact swaps, or a convention shifts. Claude proposes before editing this file or Schemas; everything else is direct-write. Rule evolution and rule history → Schemas.

## 13. Canonical homes — one fact, one place

| Fact-type | Home |
|---|---|
| Open invoice / payment loop | `Deliverables.md` Notes |
| Contract terms (retainer, cycle, KPIs) | `Deliverables.md` Contract & terms |
| Scope (recurring deliverables, cadence) | `Deliverables.md` Scope |
| Delivery events | `Deliverables.md` Delivery log |
| External spend / held budgets | `Deliverables.md` Spend |
| Client relationship health | `Deliverables.md` Health |
| Account direction | `Deliverables.md` Trajectory |
| Person role · company status | `/People/` · `/Companies/` Current Understanding |
| Entity history | Timeline section |
| Name variants and mis-hearings | `System/Aliases.md` |
| Active task, due date, pending decision | `/Tasks.md` |
| Task-app IDs and pull state (module on) | `System/Task app.md` |
| Done task | `/Archive/Tasks Archive.md` |
| Meeting raw capture | `/[Client]/Meeting notes/` |
| Work-in-progress drafts | `/[Client]/Drafts/` (`/[Agency internal]/Drafts/` internal) |
| Cross-client open items | `/System/Index.md` |
| Client status, tier, thresholds, role, board rank, client-brain push | `System/ClientRoster.md` |
| What earns a line (the ten conditions) | `System/Watchboard.md` |
| Advice offered + outcomes | `System/Advice ledger.md` |
| Per-client competitive analysis | `/[Client]/Competitive landscape.md` |
| Client-side Telegram history (module on) | The client Telegram groups, read live (Surfaces "Telegram chats"); the client-brain repo keeps the screened copy |
| Standup cadence (recurring daily / weekly deliverables) | `Deliverables.md` Scope, `**Daily standup**` lines |
| Slack / Telegram / client-brain / content-calendar registry | `System/Surfaces.md` |
| System history (rules, tuning, registry changes) | `/System/Log.md` → `/Archive/Log archive/` |

Same fact in two files → stop and link. The Brief describes the *change*; the canonical home holds the *state*.

## 14. Analysis triggers

The pattern → surface catalogue lives in `System/Intelligence.md` "Analysis triggers". Most map onto Watchboard conditions C1–C10 and are evaluated mechanically per client; the rest are 💡 judgment. Empty stays silent.

## 15. `/System/Index.md`

Computed, not authored. Sections: open invoices / payment loops · active team handoffs · pending contracts / launches with deadlines · active feature flags / temp processes · stale entities (from lint) · cross-client vendor / partner activations. Refresh each sync (replace; `last_refreshed: <today>`); every line wiki-links to its canonical home. A fact here with no home = routing error → Vault hygiene.
