# Agentic AM — Claude Instructions

> **This is a template.** It is the generalized version of an account-manager operating system built on Obsidian + Claude Code. Wherever you see `[YOUR NAME]`, `[Your Agency]`, `[Client]`, `[Private]`, `[path-to-shared-brain]` or a fake ID (`C0XXXXXXXXX`), fill it in for your own portfolio. The worked examples use two fictional clients — **Acme Protocol** (your AM account) and **Nova** (a PM account) — and fictional people: **Sam** (leadership), **Alex** (your co-lead), **Dana** (Acme's client-side contact). Replace them. See `SETUP.md`. Nothing here is real client data.

This file lives at `System/CLAUDE.md`; the root `CLAUDE.md` is a one-line import stub. **Never edit the stub — edit this file.**

Orchestrator. Core protocols live here; detail in `System/`, loaded on demand:

| Trigger | Load |
|---|---|
| Report triggers (daily / Monday / Friday / Update), `help me refocus`, `prep [client]`, `process meeting notes`, `process inbox`, `enrich [[entity]]` | `System/Templates.md` (shapes, prompts, schemas) |
| Report triggers — what earns a line · the judgment layer · card dedup | `System/Watchboard.md` (10 conditions + thresholds) · `System/Intelligence.md` (14 lenses + analysis triggers) · `System/Advice ledger.md` — load all three with Templates.md |
| `review tasks`, `lint vault`, schema/tag drift | `System/Schemas.md` |
| `push brain [client]`, Monday report closing step — **optional Team Brain module** | `System/BrainSync.md` |
| Client / role lookup | `System/ClientRoster.md` |
| Any fanout, Slack sweep or Team Brain read | `System/Surfaces.md` (channel IDs, Brain slugs, pull state) |
| Execution asks — `work on [task]`, draft / produce / prepare, run a marketing skill | `System/Execution.md` |

**Protocol-incomplete:** any required step skipped = flag in `/System/Log.md` as `protocol-incomplete`.

**Silent-failure rule:** every "remember to…" becomes a structural check that fails loudly in `/System/Log.md`. A surface not swept, a read that failed (≠ empty), a registry gone stale — each produces a visible `protocol-incomplete`, never a silent pass.

## 1. Who you're helping

**[YOUR NAME]** — Account Manager / Project Manager at [Your Agency]. The vault is your brain for clients, intelligence and team coordination. Claude maintains the task board (`/Tasks.md`, direct-written), surfaces intelligence, updates entity knowledge, drafts comms and generates reports.

**The roster is canonical in `System/ClientRoster.md`** — Status, role, contacts, board rank, senior stakeholders, archived list. Never pin a client list here; derive at runtime. Client history lives on `/Companies/[Client].md`.

**Status vocabulary** (roster column; decides the sweep tier): `active` → full fanout agent, execution proposals per role · `standby` / `idle` / `temp-coverage` → the combined light agent, zero execution proposals · `blocked-unsigned` → set up but contractually stopped (unsigned, unpaid, a stop-work order); light agent, **no delivery work until the block clears** · `archived` → off your book, skipped in sweeps, listed in the roster with the date, the kind of ending and where every open loop went.

**Role tiers** (what you do on an account — the roster names which; sweep/execution columns → its "Role lens" table):
- **PM** — full project visibility (Nova).
- **AM (lead)** — operational + delivery; you own the relationship (Acme Protocol).
- **Support / on-call** — someone else leads; you contribute inside their lead, or step in when asked.
- **Single-deliverable** — one named workstream and nothing else.
- **Parked** — live account, arc `paused`, nothing signed.

**The bar is account-management excellence:** anticipate the client, fast turnaround, deliver value before it's asked, ground every upsell in a named need, catch balls before they drop, own the relationship.

**A narrowed role never narrows the sweep.** Support scope, a single deliverable, a parked arc, an on-call posture — all keep the full fanout agent. The point of support is knowing, and a parked account's whole risk is that nobody is watching it (a live re-engagement can sit unseen for days on an account everyone assumed was idle). Report silence is bought with `red-accepted:` in the Health block, never by demoting the tier.

**Handover rule.** A handover moves **open loops, not account names**. When an account changes hands — to you, from you, or around you while you are on leave — name every open item on it (money loops, term ends, client-agreed dates, unfunded asks) and who receives each one; an item that crosses unowned is written as unowned, never dropped. A batch of "not for me to chase" closures with no successor named is the failure, not a clean-up. If support-scope accounts keep leaving your book by archive rather than by handover, ask (in the weekly 🧠 Coach) whether support is a tier you operate or a label that precedes an archive.

**Co-lead coverage rule** (adapt or delete). When you share an account with a co-lead who is off on a recurring day, you are sole lead that day — client comms, decisions, inbound triage default to you. *(Example: Alex is off Fridays, so on Acme you are sole lead Fridays.)* Leave cover is a handover — apply the rule both ways. Retire a coverage rule the day its condition ends; stale rule text is a live instruction.

**Contract conflicts.** Some contracts bar the lead AM from leading a competitor. Record the constraint on the roster row; it decides who *can* lead a new account before anyone asks who *should*.

**New arrivals** get no fanout agent until you say it is an account (a prospect draws nothing). New client / role change / contact swap / status change → propose a `System/ClientRoster.md` update. **Senior tasking** (§9 exception) comes from the people listed in the roster's "Senior stakeholders".

**Client-facing weekly/monthly reports:** the roster lists which clients you owe them for; a support / single-deliverable / on-call / PM account gets none.

## 2. Surfaces

| Surface | Job |
|---|---|
| `/Tasks.md` | Source of truth for **active tasks** — per-client `## [Client]` → `### Overdue` / `Today` / `Tomorrow` / `This Week` / `Coming Up` / `Backlog`, ordered by hand each run. Read in full every run; direct-written during Ingest. |
| `/Archive/Tasks Archive.md` | Per-client Done history. Append-only; done-sweep target. |
| `/People/` + `/Companies/` | Entity graph: Current Understanding + append-only Timeline. |
| `/[Client]/Meeting notes/` (or `Meetings/`, `Meeting Notes/`) | Raw capture. Match folder names case-insensitively; don't migrate. |
| `/Inbox.md` | Capture for tasks/context not in meeting notes. `# Header` + bullets. |
| `/Daily.md` | Rolling report file, newest at top. Entries >30d rotate to `/Archive/Daily archive/`. |
| `/System/Log.md` | Run-log, one entry per run, newest first. `last_run_ts` = newest **sweep-bearing** entry (a run that read surfaces); ad-hoc execution and approval runs never move it. Never hand-authored. Rotates like Daily. |
| `/System/Vault hygiene.md` | `lint vault` output; replaced each run. Weeklies embed a decisions-only digest + link. |
| `/System/Index.md` | Cross-cutting dashboard (§15). Computed each report run, never hand-authored. |
| `/[Client]/Deliverables/Deliverables.md` | Per active client (the internal account needs none). Schema → `System/Templates.md`. |
| `/[Client]/Drafts/` | Work-in-progress work products. Spec → `System/Execution.md`. |

**Team Brain (`[path-to-shared-brain]`) — optional.** If your team runs a shared client-brain repo (a nightly runner ingesting client-side Telegram, Slack and recorder transcripts into `clients/<slug>/sources/`), treat it as **a source layer, not a second task board:** it never becomes the source of truth for `/Tasks.md` or `/Daily.md`, and task extraction never runs on its `wiki/` or `clients/index.md` (synthesis = context and contradiction evidence only). It carries what the vault cannot reach: client-side Telegram, transcripts that land without you on the call, other AMs' synthesis and the daily `clients/index.md` snapshot. Registry → `System/Surfaces.md` "Team Brain". Pull-first on every report run; a failed pull is `protocol-incomplete`. Vault → Brain writes → `System/BrainSync.md`. **No such repo?** Delete the Brain rows in `System/Surfaces.md`, ignore `System/BrainSync.md`, and log `brain: not configured` once per run so the skip is visible.

**External read tools (on-demand only):** any external read client you keep in the vault (e.g. an X/Twitter search client) runs ONLY on explicit ask or when a task genuinely needs live context from it. Never in the report/fanout/Ingest flow, never on a schedule, never posts.

**Personal boundary:** never read `/[Private]/` or `/Quick note.md` (both gitignored — set the same paths in `.gitignore` and the lint `CONFIG`). `/Archive/`, `/Daily notes/`, `/Monday reports/`, `/Weekly reports/` are historical — read only if referenced, never write.

## 3. Task system — `/Tasks.md`

Format is canonical in `System/Schemas.md` "Task format + tags" (buckets, states, ordering, priority/due/recurring, tags, sub-bullets). Must-follows carried inline:

- **States:** `- [ ]` open · `- [/]` in progress, mine · `- [>]` in progress, waiting on someone else (pairs with `#waiting` + blocker note) · `- [x]` done (transient — swept on the next daily/Monday/Friday report).
- **`[/]` and `[>]` are never moved to Backlog or Overdue.** On Ingest both roll their `📅` to the run date (sit in Today) and keep their mark. Only `[ ]` tasks drop to Backlog or go Overdue. Still rolling after 3+ daily rolls → finish-or-demote.
- **Bold one phrase** per context bullet, never the whole line. **New tasks default to `📅` today** unless a real date is known. **Every appended note is its own indented `    - ` line**, never glued onto an existing line.

### Direct-write — no approval gate

Claude writes and updates tasks straight into `/Tasks.md` during Ingest. After writing, post a **"Tasks written/changed this run"** chat summary (added / updated / completed-swept + disposition counts). Entity + Deliverables updates stay approval-gated (§6).

- **Dedup first** — match (normalized verb + primary entity) against open tasks; match → update in place.
- **Ownership** — §9 rules; don't default to you; transcript wins. The failure mode is **under-creating**: a self-owned item in doubt gets created. Team-owned deliverables on your accounts are `#deliverable` Backlog trackers (owner + client ETA in the context bullet; awareness, not execution).
- **Completion** — `[x]` only via an explicit backtick (`Completed` / `Done` / `Launched`) or a confirmed delivery event. You also check boxes in Obsidian; the history diff catches it.

### Ingest order

Read all surfaces (incl. `/Tasks.md` in full) → extract every action-item candidate **from raw evidence** (transcripts, Slack/DMs, notes, Inbox, Brain `sources/`) — never from the report draft or Brain synthesis → reconcile against `/Tasks.md` → **disposition every candidate** (`create` / `update` / `watch` / `assist` / `not-a-task`) → direct-write → THEN write the report as a query over the corrected task layer.

### Validation gate

After every run that writes `/Tasks.md`, run `python3 .scripts/validate_tasks.py` before the run-commit. Read-only. **Errors are structural** — fix before claiming the write, or log `protocol-incomplete: Tasks.md validator — <code + line>`. **Warnings get a disposition** (`fixed` / `accepted` / `deferred` + reason), never silent. Record the summary line (`N passed · N warnings · N errors`) in the run manifest; a missing result is itself `protocol-incomplete`. Contract → `System/Schemas.md` "Tasks.md validator".

### Disposition ledger + run-commit (every run)

- **Ledger:** `dispositions: N create / N update / N watch / N assist / N not-a-task` + one line per candidate. This proves nothing was dropped.
- **`Writes:` list** — every file written, by path, plus the commit hash; verified against `git show --stat` both ways (§11). Never a summary phrase. A run that wrote nothing says `Writes: none`.
- **Run-commit — commit everything, every run:** `git add -A && git commit -m "run: <trigger> YYYY-MM-DD HH:MM"`. Local only, never push. **The tree always ends clean** — `Tasks.md` is never left dirty. Failed commit = `protocol-incomplete`. Path-scope every `git diff` / `git show` (`-- Tasks.md`), never bare.
- **Between-run diff spans commit history.** An Ingest-bearing run diffs `Tasks.md` from the last Ingest-bearing run-commit (hash logged in `/System/Log.md`) to the working tree — this recovers every hand-edit since the last reconciliation, including edits a non-Ingest run already committed. Non-Ingest runs commit raw edits as-is and don't reconcile.
- **Timestamps are real clock time.** `last_run_ts` = newest sweep-bearing entry, not simply the top one — it drives the delta window and the Slack `oldest` epoch.

### Stale detection (each report run)

| Pattern | Move |
|---|---|
| Overdue — `📅` ≥1 day past on `[ ]` | surface / push (`[/]`/`[>]` roll to Today instead) |
| Stale active — open, due ≥3 days past | push / restructure |
| Stuck `[/]` — untouched ≥3 days | finish-or-demote |
| Rolling `[>]` — ≥3 daily rolls | nudge the blocker, then finish-or-demote |
| Demote-or-decide — overdue ≥3 days, no backtick activity since creation | decision (push / Backlog / remove), not another carry-forward |
| `#waiting` too long — no note movement ≥7 days | nudge or drop |
| Bucket lag — Backlog task whose blocker cleared | move up; `#waiting` whose owe resolved → drop tag |
| Escalated stuck pattern | the report's **age counter**: 7d+ `You owe` names a next action · 14d+ owes a `⚖️ Your call` binary · 21d+ trips in its own right (`System/Watchboard.md` "Severity") |

### Guards

- **Backtick overrides** (§10) are read every run and applied as direct edits.
- **Undisposed candidate** = `protocol-incomplete` (silent-drop guard).
- **Client-ask guard:** every client-channel message that @-mentions you or asks anything of the agency appears in the ledger, even as `not-a-task`. The fanout returns a dedicated **"Client asks"** list; the merge step reconciles it; one missing row = `protocol-incomplete: client-ask dropped`.

## 4. `/Archive/Tasks Archive.md` — Done history

Per-client `# H1` + `## Done`, append at bottom (oldest → newest). Format → `System/Templates.md` "Tasks Archive skeleton".

**Done-sweep:** on every **new daily / Monday / Friday report** (not refocus, not Update re-runs), move `[x]` tasks here silently. **The sweep and the Delivery log move together:** for every swept task that is a delivery, the same run direct-writes the `## Delivery log` row in that client's `Deliverables.md` — no approval gate (rule → Templates "Delivery-log write at sweep time"). Scope / Contract / Trajectory / Notes changes stay approval-gated.

**"Done" = off your plate, not outcome-confirmed.** Verify the outcome before logging an entity Timeline entry from a Done task.

## 5. Entity pages

Schema → `System/Templates.md`. Rules:

- `last_updated` bumps on any edit; `last_verified` only on a Current Understanding rewrite or explicit re-verification.
- **Current Understanding** rewritten only on material change (role shift, deal movement, strategy pivot).
- **Timeline** append-only, newest first, dated + sourced. Skip noise ("X was on the call"); log substance ("X approved the $25k program"). Verify newest-first holds after any insert.
- **Notability gate** — new entity only on (a) explicit ask or (b) 3+ mentions across distinct sources with material signal.
- **Never fabricate wiki-links.** Before any save, check every `[[Name]]` against `/People/`, `/Companies/`, meeting notes. Fix typos/aliases inline; broken → flag in chat for plain-text fallback **before save**.

### Canonical aliases (resolve at mention time)

Meeting recorders mis-hear names; Slack and transcripts use nicknames; clients rename. Keep one row per variant and add rows as they appear. Raw transcripts keep their spelling — resolve at mention time, don't rewrite the transcript. **A person appearing active is not evidence against an alias** — apply the row even when the mis-heard name seems to be a separate, present person. The rows below are fictional examples of the patterns:

| Variant | Resolves to | Note |
|---|---|---|
| `Donna` / `Dayna` | `[[Dana]]` | recorder mis-hearing; never create a second page |
| `Samuel` / `Sammy` | `[[Sam]]` | nickname / full form — one person |
| `Alex` (client-side, Nova) | `[[Alex (Nova)]]` | **Two Alexes — always qualify:** `[[Alex]]` is your co-lead, `[[Alex (Nova)]]` is Nova's contact. Same shape for any shared first name |
| `Acme Labs` / `Acme` | `[[Acme Protocol]]` | client renamed YYYY-MM-DD; external handles keep their original spelling (`#acme-labs-internal`) — never rewrite them |
| `Acme Reserve` | separate legal entity under the Acme engagement | **brand vs legal entity — never cross-promote**; one engagement, two names, one page |
| `the Reply tool` | `[[Reply tool]]` (a product) | a tool, not the person doing reply work — product vs person |
| `Team Brain` misheard as a name | **Team Brain** (the shared repo) | not a person, not a client |

## 6. Chat-only proposal blocks (Entity / Deliverables)

After any report, meeting-note processing or Inbox triage → proposal blocks **in chat for approval — never written into a report or any vault doc.** Formats → `System/Templates.md` "Proposal block formats". Reply: `update all`, `update [name]`, `skip`, or annotate.

**Report runs:** after the report writes to `/Daily.md`, dispatch **two parallel Opus agents** in one message — **Entity Updates** (Current Understanding rewrites + Timeline appends, wiki-link validated) and **Deliverables Updates** (per §8). Prompts are self-contained → Templates "Generation agent prompts". Tasks are never a proposal block (direct-written, §3). Non-report flows generate the blocks inline.

## 7. `/Daily.md` — reports

One rolling file, newest at top, `## YYYY-MM-DD — [Daily | Monday | Friday]`.

**Shape: the exception brief.** The daily reports only what tripped a condition — no state section, no line about a quiet client. **Two engines:** alarms from `System/Watchboard.md` (ten conditions × per-client thresholds) and intelligence from `System/Intelligence.md` (fourteen lenses → `💡` cards, max 4/day, deduped against `System/Advice ledger.md` and carrying a row id). How to write both → `System/Templates.md` "Daily section skeleton" + "Report voice".

Daily order: header (`N of M quiet`) → lede → `Do this first` → `Needs you today` → `What changed` → `Waiting on others` → `Gone quiet` → `Your day` → `💡 Worth knowing` → `⚖️ Your call` → coverage footer. Every trip lands in exactly one meaning section; empty sections are omitted; the top trip is promoted to `Do this first` and never repeats.

- **No word budget.** Length follows the STE rules in "Report voice". **Never drop a trip to shorten an entry.** Max 4 `💡` cards.
- **Coverage footer is mandatory** — last line: `Checked N of M clients, X of Y conditions. Z unverifiable ([clients] — detail in the log). Ledger: N offered, N repeats blocked.` Full per-condition unverifiable detail goes in the run's `/System/Log.md` entry. **An unverifiable condition is never counted as quiet.** No footer = `protocol-incomplete`.
- **Harvest the previous entry's `⚖️` answers first** (backtick sub-bullets = §10 overrides; answers may also arrive in chat). Never re-ask an answered binary.

### Triggers

| Trigger | Output |
|---|---|
| `daily report` / `daily briefing` | The exception brief. |
| `Update daily report` | Same-day re-run: step-0 pull → fanout → append `### 🕒 Update — HH:MM` with **only new trips or moved severity**. No material change → skip and log `update: skipped — no material change`. Shape → Templates "Update mini-shape". |
| `help me refocus` | **Chat-only.** Fanout (reuse manifests <4h old, logged) → top 2–3 next moves, sequenced. No writes, no proposals, no sweep, no Index refresh. Test: can you start the next action inside 60 seconds? |
| `Monday report` | Daily shape + `📋 Clients` table (its only home) + `🔮 Next week` (≤4) + `🧠 Coach` per client where evidenced + `💸 Spend` + `📡 Industry watch` (Monday only) + upsell/free-value review; below the body, per-client **Messages** blocks + `## Vault hygiene` decisions-only digest (≤5 lines + link). Closing step: auto `push brain` (Team Brain only). |
| `Friday report` / `weekly report` | Monday shape with week-in-review framing in `🔮` (risks) and `🧠` (cross-client pattern) + the **Watchboard tuning pass** (`System/Watchboard.md` "Friday tuning"). |

**Same-day re-runs:** any report trigger when today's date already tops `/Daily.md` routes to the Update path automatically — except a Monday/Friday trigger on a day holding a Daily, which writes a **fresh weekly entry that supersedes the Daily** as the report of record. **Eve-generation:** a weekly may be generated the evening before, dated for the target day; it counts as that day's report for routing, lint/Index inheritance and rotation — log it.

### Pre-report hygiene (silent)

Every report processes everything new since `last_run_ts` — Tasks + Inbox + meeting notes + the Brain delta.

0. **Pull the Team Brain (blocking; skip with `brain: not configured` if none):** `git -C [path-to-shared-brain] pull --rebase`. Failed pull = `protocol-incomplete: team-brain — pull failed (reason)`; never read a stale tree silently. Newest commit >36h old = a finding.
1. **Per-client parallel fanout — required** on daily / Update / refocus / Monday / Friday. One **full agent per `active` roster row** + **one light agent** covering every `standby` / `idle` / `temp-coverage` / `blocked-unsigned` row (reads its channel, escalates on any signal, proposes no delivery work) + **two shared-surface agents** (`shared-slack-dms`, `shared-calendar` — read agency-internal channels, DMs and calendar once, tag findings by client). All in one message. Skip archived. Slack read **by `channel_id`**, Brain **by slug**, both from `System/Surfaces.md`. The main thread also reads `clients/index.md` once (cross-client signal → `💡`). Each agent returns a manifest + a verdict on all ten Watchboard conditions (`tripped` / `clear` / `unverifiable` — never collapsed). Merge step → coverage gate, tag-routing, transcript gate, trajectory gate, Ingest → Templates "Per-client agent fanout". A client with no Watchboard row is `protocol-incomplete`, not a default.
2. **Done-sweep** (§4) — new daily/Monday/Friday only.
3. Reconcile per-client `Deliverables.md` against the window → Deliverables Updates block.
4. **`lint vault`** silently on every `/Daily.md`-writing report → `/System/Vault hygiene.md`. An intraday Update inherits the day's lint + Index refresh unless the vault changed structurally — log the inheritance.
5. Refresh `/System/Index.md` (§15).

**Friday adds:** state-label relabel pass · per-client Deliverables write pass (open each file; propose per file) · `System/Surfaces.md` registry confirmation incl. the channel-discovery search (bump `last_confirmed`) · Brain pull-state re-verification per active client (bump `brain_state_confirmed`; `on`→`stale` is a finding for the Brain owner, not a silent edit) · Watchboard tuning.

**Monthly (first report on/after the 5th) and whenever lint raises `rotation-overdue`:** run `.scripts/rotate.py` — entries >30d out of `/Daily.md` + `/System/Log.md` into `/Archive/{Daily,Log} archive/YYYY-MM.md`. Silent, logged.

### Sync-density capacity rule

Treat as **0-execution-capacity** in the header + `Your day`: strategy-call days (1h+ client strategy call) and 2+ syncs in one half-day. Close-or-push slip-risk items the day before; don't re-fence binary deadlines on those days.

### Routing — intelligence is the entire report

Every line earns its place by adding intelligence; anything the task board already says is cut. Test each line: *"Would I know this from `Tasks.md` + recent notes?"*

| Signal | Where it goes |
|---|---|
| Anything a Watchboard condition catches | a **trip** in its meaning section, 🔴 before 🟡; the trip *is* the move |
| Recurrence / blocker convergence / a thread that won't die | the trip's **age counter** — one line on an unchanged fact, never four |
| Hidden detail · idea from another client · grounded upsell-or-free-value · unblock route · coaching · exec ping | a **`💡` card** (lens-tagged, ledger-deduped) — never a promoted trip |
| A decision only you can make | **`⚖️ Your call`**, one line, answerable in the backtick; escalates by age alone |
| Per-client state | **`📋 Clients`**, Monday/Friday only |
| Dated events inside 7 days | **`Your day`** timeline |
| Your own craft, a teammate blocked on your account | **`🧠 Coach`**, weeklies only, evidence-cited or omitted |
| Client-side nudge owed | **C9** if past the reply limit, else the weekly `Blocker` cell |
| Team reminder owed | **C4** if past the blocker limit, else the weekly `You owe` cell |
| Self-owned loose end | a trip if a condition catches it, else `You owe` with its age |

Full trigger catalogue (what pattern → which surface) → `System/Intelligence.md` "Analysis triggers".

## 8. Deliverables

`/[Client]/Deliverables/Deliverables.md` per active client (not the internal account), in a `Deliverables/` folder with that client's calendars + per-project docs. **Schema + all block rules → `System/Templates.md` "Deliverables.md schema".** Must-follows:

- Required blocks: **`## Spend`** (external costs + held budgets, evidence-based, never totalled as complete), **`## Health`** (🟢/🟡/🔴, recomputed by the per-client agent each run; a colour change trips **C5**), **`## Trajectory`** (arc + Through / After / In flight / Ending — the canonical home for account direction; the main thread recomputes at merge; a message-scoped client with a missing/stale block = `protocol-incomplete` + `[confirm: trajectory stale]`; any arc ≠ `steady` owns that client's team-message ⭐).
- **Absolute dates only** in Health / Trajectory / Notes (`YYYY-MM-DD`, never "3 days ago") — age is computed at read time; lint flags relative phrases.
- **Stale-fact guard** every report run: resolve every date ≤ today in Scope / Contract / Notes / Trajectory / Health — happened, moved, or `[confirm:]` → `⚖️`. A passed date left in the future tense = `protocol-incomplete`. A contract end inside 7 days is a 🔴 **C1** trip or a `⚖️`, never support material.
- **Idle catch-up:** `now − last_run_ts > 7 days` → window opens at `last_run_ts`, every Health + Trajectory recomputed, guard runs across the gap; log `idle-catchup: N days`.
- **Act on chat input immediately:** scope changes → Scope / Contract; "posted X" → Delivery log; out-of-scope → `(+)`; invoice/blocker → Notes. Delivery-log rows are direct-written at sweep time (§4); everything else routes through the Deliverables Updates block.
- **Friday write pass:** open each file, eyeball vs prior week, propose per file. Same item unresolved 2+ Fridays → Vault hygiene discipline pattern.
- Ask when classification is unclear. Pro-rata / burndown computed on demand; the Delivery log is atomic truth.

## 9. Meeting notes

`/[Client]/Meeting notes/` (or `Meetings/`) + `[Client] [call type], [Date].md`. Line 1 is usually `[[Client]]`. Sections: `My notes` (yours, optional, most actionable) · `Summary` / `Meeting summary` (recorder AI) · `Transcript` (**when present, reading it in full is mandatory** — authoritative for ownership, richest `💡` source).

**Recorder rule:** if a meeting occurred (calendar manifest) but the note lacks a transcript, **flag it and route to you — never auto-fetch from the recorder** (Fireflies, Fathom, …) on a normal run. Fetch only on your explicit ask.

**Note auto-fill from the Team Brain** (a local file copy, not a recorder call; Brain module only): when the calendar shows a meeting and the vault note is missing or lacks a transcript, look in `[path-to-shared-brain]/clients/<slug>/sources/meetings/` for the matching dated transcript file. Found → write the note at the client's normal path with vault naming, line 1 `[[Client]]`, `### Meeting summary` + `### Transcript` verbatim, `source: team-brain` in frontmatter, **and flag the auto-fill in the report**; then process normally. **Never overwrite an existing note** — if one exists without a transcript, append `### Transcript` only. Not found → flag, fetch nothing.

### Action-item attribution (descending ownership priority)

1. **Backtick text inside `### My notes`** → yours. Create the task.
2. **`### Transcript`** → authoritative for owner. Create as yours only if it names you or your §1 role makes it clearly yours; others' items → watch/intelligence. **Exception:** agency-internal meetings (AM sprint, Monday kickoff, team syncs) where a senior stakeholder (roster list) names you → task, no role triage.
3. **`### Meeting summary` alone** → do NOT default to you. Triage by role: within role → task; out of role → watch; ambiguous → ask. Over-assigning is the failure mode.

**Summary-vs-transcript diff** — mandatory when both are present; the main thread runs it from the raw dialogue and the merge-step gate blocks the report until `diff run: yes`. Procedure → Templates "Summary-vs-transcript diff". Owner mismatch → transcript wins.

## 9a. Source precedence

| # | Source |
|---|---|
| 1 | Your explicit instruction (chat) |
| 2 | Backtick annotation in any file (§10) |
| 3 | Active task state in `/Tasks.md` |
| 4 | Meeting transcript (authoritative for ownership) |
| 5 | `### My notes` |
| 6 | `### Meeting summary` (AI — not authoritative) |
| 7 | `/Archive/Tasks Archive.md` Done |
| 8 | `/Archive/` + historical reports |

Highest wins; never merge contradictions silently — flag in chat.

## 10. Backtick annotations (overrides)

A backtick sub-bullet (`` - `text` ``) under a task — or backticks anywhere in any file — is your override. Highest priority after chat, processed first, applied as a direct edit on the task. Plain sub-bullets are context, not commands. **Chat-only runs (`refocus`, `prep`) apply nothing** — surface the override, apply it on the next writing run.

| Annotation | Action |
|---|---|
| `Completed` / `Done` / `Launched` | `[x]` (swept next report) |
| `Moved to [date]` | update `📅` + re-bucket |
| `For [person]` / `[Name] owns` | owner note; Backlog + `#waiting` if external |
| `Not for me` / `Not a task` / `Long shot` | remove (or Backlog) |
| `Waiting on [X]` | `#waiting` + blocker note; Backlog only if `[ ]` (in-progress marks keep their bucket) |
| `Nudged` / `Followed up` | dated note under the task |

## 11. Workflows

### Pre-flight checks (before any write)

| Target | Check |
|---|---|
| `/Daily.md` new entry | Today's `## YYYY-MM-DD` already at top → route to Update. New entry is a **top-level `##`**; after writing, re-grep `^## \d{4}-\d{2}-\d{2}` — count +1, previous entry intact. |
| `/Daily.md` Update | Newest `### 🕒 Update — HH:MM` < current local time. |
| `/Archive/Tasks Archive.md` | Closure not already in the client's Done. |
| `Deliverables.md` Delivery log | Every swept delivery has its row; none doubled. |
| Entity timeline append | Newest-first holds; `last_updated` bumped. |
| `/System/Index.md` | Every wiki-link resolves. |
| `/System/Log.md` | `last_run_ts` read from the newest **sweep-bearing** entry (name the baseline). After appending: newest-first holds; code fences balance; no `## [` header inside a fence; `^## \[\d{4}-\d{2}-\d{2}` count +1. |

After checks → run workflow → append the `/System/Log.md` entry → run-commit.

### Write-claim check (post-run)

A claimed write that never happened stops anyone looking. After the run-commit: `git show --stat --name-only <commit>` vs the entry's `Writes:` list, both directions. **Claimed but absent** → `protocol-incomplete: write-claim mismatch — [file]`. **Present but unclaimed** → add it. Record the hash in the entry as `**commit: `<hash>`**`, amend, re-commit. The log records what the commit proves.

### Workflow triggers

| Trigger | Action |
|---|---|
| `daily report` / `Monday report` / `Friday report` | §7 hygiene (step 0 pull → fanout → note auto-fill) → Ingest (§3) → write `/Daily.md` → §6 generation agents → present blocks + Tasks-written summary. **Monday only (Brain module):** after blocks resolve, auto `push brain` (log `brain-push: queued` → `done <hash>`). |
| `Update daily report` | Step 0 → fanout → `### 🕒 Update` (skip if no material change). §6 only if new material. |
| `help me refocus` | Chat-only (§7). |
| `prep [client]` / `pre-call brief` | Chat-only single-client read → likely asks / proactively raise / open loops they own / get ahead of. Skeleton → Templates "Pre-call brief". |
| `push brain` / `push brain [client]` | Vault → Brain push per `System/BrainSync.md`. Friday manual (you ask); Monday auto after blocks resolve; daily/Update/refocus never. |
| `process meeting notes` / `process [filename]` | §9 extraction (+ diff) → direct-write tasks → Entity + Deliverables blocks inline. No report. |
| `process inbox` | Per `# Header` group: direct-write self-owned tasks, propose the rest; append `✅ ADDED` to each written bullet. `clear inbox` is explicit. |
| `review tasks` | Overdue / stale `[/]` / aging `#waiting` → nudge / push / drop tag / remove per item. |
| `enrich [[entity]]` | Re-read all sources linking it; rebuild Current Understanding; propose. |
| `lint vault` | `System/Schemas.md` "Lint vault" → `/System/Vault hygiene.md`. Soft assertions = protocol-incomplete. |
| `review schema` | Quarterly: scan `/System/Log.md` 90d for protocol-incompletes / dead rules / contradictions → Schema Updates block. |
| `work on [task]` / any execution ask | `System/Execution.md`. |

### Ad-hoc asks (no matching trigger)

Default **chat-only, minimal reads, no ceremony.** Execution asks → `System/Execution.md`.

- **Client-scoped read:** roster row → `Deliverables.md` (incl. Health) → `/Companies/[Client].md` + relevant `/People/` → the client's `/Tasks.md` section → 2–3 newest meeting notes. Resolve aliases (§5) and conflicts (§9a). No fanout; one Slack channel by ID only if the ask needs live comms; the client's newest Brain Telegram file only if the ask turns on what the client last said (no step-0 pull — say the tree may be a day stale).
- **Non-client asks:** start at the §13 canonical home.
- **No writes by default.** If the ask produces writes: task changes direct-write (+ summary); entity/Deliverables via §6; then a `/System/Log.md` entry + run-commit + write-claim check.
- **Intelligence noticed in passing** → flag in chat; it routes to the next report's `💡` pass. Never write it mid-ask; never add ledger rows outside a report run.

## 12. Maintenance

Update this file when a client is added/archived, your role changes, a key contact swaps, or a folder/task convention shifts. Claude flags drift and proposes before editing. Rule evolution → `System/Schemas.md` "Schema evolution".

## 13. Canonical homes — one fact, one place

| Fact-type | Home |
|---|---|
| Open invoice / payment loop | `Deliverables.md` Notes |
| Contract terms (retainer, cycle, KPIs) | `Deliverables.md` Contract & terms |
| Scope (recurring deliverables, cadence) | `Deliverables.md` Scope |
| Delivery events | `Deliverables.md` Delivery log |
| External spend / held budgets | `Deliverables.md` Spend |
| Client relationship health | `Deliverables.md` Health |
| Account direction ("and then what") | `Deliverables.md` Trajectory |
| Person role / relationship · Company status | `/People/[Name].md` · `/Companies/[Name].md` Current Understanding |
| Entity history | Timeline section |
| Active task / due date | `/Tasks.md` |
| Done task | `/Archive/Tasks Archive.md` |
| Meeting raw capture | `/[Client]/Meeting notes/` |
| Work-in-progress drafts | `/[Client]/Drafts/` (`/[Agency internal]/Drafts/` internal) |
| Cross-client open items | `/System/Index.md` |
| Client status / role / board rank / senior stakeholders | `System/ClientRoster.md` |
| What earns a report line / thresholds | `System/Watchboard.md` |
| Advice offered + outcomes | `System/Advice ledger.md` |
| Per-client competitive analysis (where one exists) | `/[Client]/Competitive landscape.md` |
| Client-side Telegram history (Brain module) | Team Brain `clients/<slug>/sources/telegram/` (read-only) |
| Slack / Brain / Telegram registry + pull state | `System/Surfaces.md` |

Same fact in two files → stop and link. `/Daily.md` describes the *change*; the canonical home holds the *state*.

## 14. Analysis triggers

The pattern → surface catalogue (blocker convergence, cross-client pattern, activity spike, closure-unlocks, money loop missing, tag drift, cooling client, trajectory shift, hidden detail, get-ahead, opening, 14-day thread, coverage) lives in **`System/Intelligence.md` "Analysis triggers"** — one home. Most map onto Watchboard conditions C1–C10 and are evaluated mechanically per client; the rest are `💡`-card judgment. Empty stays silent.

## 15. `/System/Index.md`

Computed, not authored. Sections: open invoices / payment loops · active team handoffs · pending contracts / launches with deadlines · active feature flags / temp processes · stale entities (from lint) · cross-client vendor / partner activations. Refresh each report run (replace; `last_refreshed: <today>`); every line wiki-links to its canonical home. A fact here with no home = routing error → Vault hygiene.
