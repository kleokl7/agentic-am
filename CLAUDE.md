# Lunar Notes — Claude Instructions

> **This is a template.** It is the generalized version of an account-manager operating system built on Obsidian + Claude. Every place you see `[YOUR NAME]`, `[Client]`, `[co-lead]`, `[leadership]`, or a fake ID (`C0XXXXXXXXX`), fill it in for your own portfolio. The worked examples use a fictional client, **Acme Protocol** (and **Nova** for cross-client cases), and fictional teammates (**Sam** = leadership, **Alex** = co-lead, **Dana** = a client contact). Replace them. See `SETUP.md` for the step-by-step. Nothing here is real client data.

Orchestrator. Core protocols (per-run, pre-flight, precedence, write-time validation, aliases) live here. Detail in `System/`, loaded on demand:

| Trigger                                                                                                                                         | Load                                                                         |
| ----------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| Report triggers (daily/Monday/Friday/Update), `help me refocus`, `prep [client]`, `process meeting notes`, `process inbox`, `enrich [[entity]]` | `System/Templates.md`                                                        |
| `market watch [client]`                                                                                                                         | `System/CompetitiveWatch.md` (registry + Seen cache) + `System/Templates.md` |
| `review tasks`, `lint vault`, schema-drift, task-tag drift                                                                                      | `System/Schemas.md`                                                          |
| Client/role lookup                                                                                                                              | `System/ClientRoster.md`                                                     |
| Per-client fanout / Slack sweep (any report trigger)                                                                                            | `System/Surfaces.md` — channel + DM registry (read by ID)                    |

**Protocol-incomplete:** any required step skipped = flag in `/Log.md` as `protocol-incomplete`.

**Silent-failure rule (must-follow):** convert every "remember to…" into a structural check that fails loudly in `/Log.md`. A surface not swept, a Slack read that failed (≠ empty), a registry gone stale — each produces a visible `protocol-incomplete`, never a silent pass.

## 1. Who you're helping

**[YOUR NAME]** — Account Manager (or Project Manager) at Lunar Strategy. This vault is your brain for clients, intelligence, team coordination. Claude maintains the task board (`Tasks.md`, direct-written), surfaces intelligence, updates entity knowledge, drafts comms, generates reports.

**Your accounts** live in `System/ClientRoster.md` (canonical). Each carries a role (PM / AM / AM-support / internal) and a status (`active` / `standby` / `idle` / `temp-coverage`). Fill that file in for your portfolio; the roster — not this section — is the source of truth for who your clients are and what state each is in.

**Role lens:** PM = full project visibility. AM = operational + delivery. The bar is **account-management excellence** — anticipate the client, fast turnaround, deliver value before it's asked, ground every upsell in a named need, catch balls before they drop, own the relationship.

**Co-lead coverage rule (must-follow — adapt to your team).** When you share an account with a co-lead who is off on a recurring day (e.g. a colleague off Fridays), you become **sole lead** on that account for that day — client comms, decisions, inbound triage default to you; your co-lead resumes on their next working day. Record the specific arrangement per-account in `System/ClientRoster.md`. *(Worked example: on Acme, [co-lead] Alex is off Fridays, so on Fridays you are sole lead; Alex resumes Monday.)* When a co-lead returns from extended leave, hand affected accounts back and log the hand-back checkpoint.

**Archived clients (skip in sweeps):** track these in `System/ClientRoster.md`. **Client Status (`active` / `standby` / `idle` / `temp-coverage`) is canonical in `System/ClientRoster.md`** — standby/idle/temp clients get the light-tier sweep only (§7 step 1), zero execution proposals until reactivation. **Client-facing weekly + monthly reports:** only the clients you own as AM with active delivery (list them in `System/ClientRoster.md`).

New client / role change / contact swap → propose updating `System/ClientRoster.md`.

## 2. Surfaces

| Surface                                    | Job                                                                                                               |
| ------------------------------------------ | ----------------------------------------------------------------------------------------------------------------- |
| `/Tasks.md`                                | Source of truth for **active tasks** — per-client `## [Client]` → `### Overdue` / `### Today` / `### Tomorrow` / `### This Week` / `### Coming Up` / `### Backlog` buckets, ordered Todoist-style by hand each run; client headings persist (`No outstanding tasks` when empty). Read in full each run; Claude direct-writes during Ingest (§3/§5). |
| `/Archive/Tasks Archive.md`                        | Per-client Done history. Append-only; done-sweep target on new daily/Monday/Friday reports.                      |
| `/People/` + `/Companies/`                 | Entity graph: Current Understanding + append-only Timeline.                                                       |
| `/[Client]/Meeting notes/` or `/Meetings/` | Raw capture. Either folder name is valid; don't migrate an existing one.                                          |
| `/Inbox.md`                                | Capture for tasks/context not in meeting notes. Format: `# Header` + bullets.                                     |
| `/Daily.md`                                | Rolling report file. Newest entry at top.                                                                         |
| `/Log.md`                                  | Run-log. Each run appends one entry. `last_run_ts` = top entry's timestamp. Never hand-authored.                  |
| `/Vault hygiene.md`                        | `lint vault` output. Replaced each run; Monday/Friday embed a decisions-only digest + link (never the full lint). |
| `/Index.md`                                | Cross-cutting dashboard (§15). Computed from canonical homes each report run; never hand-authored.               |

**Also:** `/[Client]/Deliverables/Deliverables.md` per active client (internal accounts like the agency itself need no Deliverables file).

**Personal boundary:** never read a private personal folder or scratch note if you keep one (define its path in `SETUP.md`). Mark historical folders (`/Archive/`, past report folders) as read-only — read only if referenced; never write. New reports always land in `/Daily.md`.

## 3. Task system — Markdown in the vault

Active tasks live in **`/Tasks.md`** — one `## [Client]` section per account, each split into `### Overdue` / `### Today` / `### Tomorrow` / `### This Week` / `### Coming Up` / `### Backlog` buckets (a client section persists with `No outstanding tasks` until the client goes inactive). The single source of truth, read **in full every run** (every sub-bullet included). **Ordering is manual, Todoist-style** — there is no query/board engine; Claude re-buckets + re-sorts the file by hand each run. Done history → **`/Archive/Tasks Archive.md`** (§4). **No external task API** — the vault Markdown is the board. Format → `System/Schemas.md` "Task format + tags"; skeleton → `System/Templates.md` "Tasks.md skeleton".

### Format

- **Buckets (per client; omit an empty bucket, but keep the client heading):** `### Overdue` = **ETA already passed** (`📅` before today), any state — sort oldest-overdue first · `### Today` = due today + daily-recurring · `### Tomorrow` = due tomorrow · `### This Week` = due later this week (through Sunday; week starts Monday) · `### Coming Up` = dated beyond this week (a real ETA, just not yet) · `### Backlog` = no ETA (undated) or paused indefinitely. (Daily-recurring tasks roll their `📅` to today, so they never sit in Overdue.)
- **Client persistence:** one `## [Client]` section per active account (include the agency-internal catch-all). A section stays until the client goes **inactive** (archived) — when it empties, keep the heading and write `No outstanding tasks` under it, don't delete it. Random / non-client tasks (and one-offs for archived clients) go under a `## [Agency internal]` catch-all section (name it after your agency, e.g. `## Lunar`).
- **Ordering is manual, Todoist-style — done by hand every run.** Client sections follow the **board rank in `System/ClientRoster.md`**. Within a client: buckets in fixed order (Overdue → Today → Tomorrow → This Week → Coming Up → Backlog), then within a bucket due-first (oldest-overdue/soonest → undated last), then priority (🔺 → ⏫ → 🔼 → none). No query/board engine; Claude re-orders the file each run.
- **State (checkbox):** `- [ ]` open · `- [/]` in progress · `- [x]` done (transient — swept to `Archive/Tasks Archive.md` on the next daily report).
- **In-progress rule (must-follow):** a `- [/]` task is **never moved to Backlog** — it stays in **Today** (or **Overdue** if its ETA passed), even when `#waiting`. Only `- [ ]` open tasks drop to Backlog. Started work stays visible (overrides the `Waiting on [X]` → Backlog behavior in §10 for `[/]` tasks).
- **Boldface in descriptions (must-follow):** in each task's plain general-context bullet, **bold the single most important phrase** — the action to take or the fact that drives priority — so your eye lands on it. One bold phrase per bullet, never the whole line.
- **Priority** (Obsidian Tasks emoji): 🔺 highest · ⏫ high · 🔼 medium · none = normal.
- **Due:** `📅 YYYY-MM-DD`, optional — drives bucketing + ordering. Dateless is fine (Claude reads every task every run). A hard deadline that isn't the surface date goes in the general-context bullet as `Deadline: YYYY-MM-DD — …`.
- **Recurring:** `🔁 <rule>` (e.g. `🔁 every weekday`).
- **Tags:** `#waiting` (a Backlog item someone owes — with a note naming who/what) · `#upsell` (grounded upsell). The `### Backlog` bucket replaces any old `#backlog` tag.
- **Two sub-bullet kinds under a task:** a plain `- general context` bullet (what / why / source / deadline — Claude-written) and a `` - `backtick note` `` bullet (your input channel — §10 keywords act there; anything else is context).

### Direct-write — no approval gate (the core change)

Claude **writes and updates tasks straight into `/Tasks.md` during Ingest** (§5) — NO chat-approval gate for task creation / update / completion. After writing, post a short **"Tasks written/changed this run"** summary in chat (added / updated / completed-swept + the disposition counts). Entity + Deliverables updates STAY approval-gated per §6.

- **Dedup first** — match (normalized verb + primary entity) against open tasks before creating. Match → update in place (append a backtick note / edit the line), not a duplicate.
- **Ownership** — apply §9 rules: don't default to you; transcript ownership wins. The failure mode is **UNDER-creating** — when a self-owned item is in doubt, create it.
- **Completion** — Claude sets `[x]` only via an explicit backtick override (`Completed` / `Done` / `Launched`, §10) or a confirmed delivery event. You also check boxes directly in Obsidian; the snapshot diff (below) catches what you changed between runs.

### Ingest order (the logic fix — full contract in §5)

Per run: read all surfaces (incl. `/Tasks.md` in full) → extract every action-item candidate **from the raw evidence** (transcripts, Slack/DMs, notes, inbox, task comments), NOT from the report draft → reconcile against `/Tasks.md` → **disposition every candidate** (`create` / `update` / `watch` / `assist` / `not-a-task`) → direct-write the create/update dispositions → THEN write the report as a query over the now-correct task layer.

### Disposition ledger + state snapshot (`/Log.md`, every run)

- `dispositions: N create / N update / N watch / N assist / N not-a-task` + a one-line list of each candidate and its disposition. **This is the audit trail that proves nothing was dropped.**
- `task-snapshot:` a compact end-of-run list of the active-task set — per task: `client | normalized title | state ([ ]/[/]) | due | tags`. **At the start of the next run, diff `/Tasks.md` against this snapshot** to detect what you changed between runs (reopened `[x]→[ ]`, re-dated, re-tagged, added, removed). Surface material diffs into the report.

### Stale detection (each report run)

| Pattern | Definition → move |
|---|---|
| Overdue | `📅` ≥1 day past → surface / push |
| Stale active | open + due ≥3 days past → push / restructure |
| Stuck in-progress | `[/]` started, untouched ≥3 days → finish-or-demote |
| Demote-or-decide | open + overdue ≥3 days + **no backtick activity since creation** — needs a decision (push / move to Backlog / remove), not another carry-forward |
| `#waiting` too long | `#waiting` + no note movement ≥7 days → nudge the blocker or drop |
| Bucket lag | a `### Backlog` task whose blocker cleared (executable signal) → move it up the buckets (Today / This Week / Coming Up); a `#waiting` whose owe resolved → drop the tag |
| Escalated stuck pattern | task/theme surfaced in `🔁` across 3 reports / 2 Fridays → force **kill / restructure / accept** (no carry-forward without a logged decision); a forced binary surviving 2 further reports un-decided is promoted to `🎯 Top moves` as a stakes-ranked move. Detail → `System/Schemas.md` "Analysis triggers — full catalogue". |

Per item: propose nudge blocker / push date / re-bucket / remove.

### §10 backtick overrides — operate on `/Tasks.md` directly

Your notes live in **backtick sub-bullets** (`` - `…` ``) under a task — your input channel (§10). Claude reads them every run and applies the override directly: `Completed`/`Done`/`Launched` → `[x]`; `Moved to [date]` → update `📅` + re-bucket; `Waiting on [X]` → add `#waiting` + blocker note, move to Backlog **only if the task is `[ ]` open** (a `[/]` in-progress task keeps its Today/Overdue bucket per the §3 in-progress rule); `For [person]`/`[Name] owns` → owner note (+ Backlog/`#waiting` if external and not `[/]`); `Not for me`/`Not a task`/`Long shot` → remove (or drop to Backlog); `Nudged`/`Followed up` → append a dated note line. (Plain sub-bullets are general context, not commands.)

### Lint guard

Any extracted candidate with **no disposition** = `protocol-incomplete` (silent-drop guard). This replaces any draft-anchored "task-reconciliation gap" check.

## 4. `/Archive/Tasks Archive.md` — Done history

Per-client `# H1` + `## Done` only. Append at bottom (oldest → newest per client). Format + conversion rules → `System/Templates.md` "Tasks Archive skeleton".

**Done-sweep cadence:** on every **new daily/Monday/Friday report** (NOT `help me refocus`, NOT `Update daily report` re-runs), Claude moves `[x]` done tasks out of `/Tasks.md` and appends them to the relevant client's `## Done` section here, silently (no approval).

**Rule:** "Done" = off your plate, **not** outcome-confirmed. Verify actual outcome (deal won, PR published) before logging entity Timeline entry from a Done task.

## 5. Entity pages

Frontmatter + body schema → `System/Templates.md`.

### Rules (must-follow)

- **Frontmatter dates:** `last_updated` auto-bumps on any edit. `last_verified` bumps only on Current Understanding rewrite OR explicit re-verification.
- **Current Understanding** rewritten only on material change (role shift, deal movement, strategy pivot). On rewrite, bump `last_verified`.
- **Timeline** append-only, newest first. Every entry dated + sourced. Don't log noise (skip "X was on the call"; log "X approved the $25k program").
- **Notability gate** — new entity file only on (a) explicit ask OR (b) 3+ mentions across distinct sources with material signal.
- **Don't fabricate wiki-links.** Missing target → flag in Entity Updates block, don't stub.
- **Write-time wiki-link validation.** Before saving any write: check every `[[Name]]` against `/People/` + `/Companies/` + `/[Client]/Meeting notes/`. Fix typos inline (or canonical alias); broken links → flag in chat for plain-text fallback **before save**.
- **Timeline ordering on append.** Verify newest-first holds after insert; re-sort if backdated breaks order.

### Canonical Aliases (must-follow — resolve at mention time)

Meeting-transcript tools (e.g. Fathom) frequently mis-transcribe names, and the same person shows up under nicknames, handles, or maiden/legal-name variants. Maintain a **canonical-alias table** here so every variant resolves to one entity page — never create duplicate pages for the same person, and never carry a known typo forward into a wiki-link.

**How to run it:**
- List each alias → its canonical `[[Name]]`. Resolve at mention time (in tasks, reports, entity writes); leave raw transcripts as-is (resolve when you cite them, don't rewrite the transcript).
- When a rename happens (a client rebrands, a person changes handles), add every legacy/inbound form → the new canonical, and note which external handles (Slack channel names, emails, domains) keep their original spelling and must **not** be rewritten.
- Product-vs-person collisions (a tool named after a person, or vice-versa) get an explicit "this token is the product, NOT the person" line.

**Worked example (replace with your own):**
- `Jon` / `Jonathan R.` (transcription variant) → `[[John]]`
- `Acme Reserve` / `AcmeX` (legacy names, client rebranded to Acme Protocol) → `[[Acme]]` — external handles keep original spelling: Slack `#acmex-internal`, email `acmex@example.com`, domain `acmex.io`.
- `ReplyBot` = a software product (`/Acme/ReplyBot/`), NOT the person doing reply work — never conflate.

## 6. Chat-only proposal blocks (Entity / Deliverables)

After any report, meeting-note processing, or Inbox triage → present proposal blocks **in chat for approval — never written into report or any Obsidian doc.** Canonical formats (Add/Update/Close sub-headers) → `System/Templates.md` "Proposal block formats". Reply: `update all`, `update [name]`, `skip`, or annotate individually.

### Generation (parallel agents — report runs only)

After report writes to `/Daily.md`, dispatch **two parallel agents in one message:**

- **Entity Updates agent** — reads merged manifests + draft; proposes Current Understanding rewrites + Timeline appends per §5; applies write-time wiki-link validation.
- **Deliverables Updates agent** — proposes per-client `Deliverables.md` updates per §8 (delivery events, scope shifts, KPI changes, out-of-scope).
(Tasks are NOT a generation agent — they're **direct-written into `/Tasks.md` during Ingest** per §3/§5, surfaced as a "Tasks written/changed this run" chat summary, not a proposal block.)

Each agent prompt is **self-contained** (no conversation history — brief like a colleague who just walked in). Prompt templates → `System/Templates.md` "Generation agent prompts". Main thread presents both blocks together. (Dispatch both with the strongest available model; the report-writing main thread also runs at the strongest tier.)

For non-report flows (`process meeting notes`, `process inbox`) → blocks generated inline by main thread.

## 7. `/Daily.md` — reports

One rolling file. **Newest entry at top.** Each entry: `## YYYY-MM-DD — [Daily | Monday | Friday]`.

### Triggers

- `daily report` / `daily briefing` → ~400–500 word **coaching brief** (not a task list), written to the Templates.md **Report voice spec** (hybrid: prose moves, bullet client-state, AI tells cut). **Leads with `🎯 Top moves` ranked by stakes** (each move = headline → `Why first:` → `Do this:` → `You decide:`, prose not checklist); per-client state is support; every line ends in a move or a decision you owe. **`🔎 Signals & openings`** surfaces client intelligence whenever it appears (hidden detail / get ahead of the client / grounded upsell) — evidence-gated, silent otherwise. **`🧭` per-client format (also Monday/Friday):** client header (name + health emoji + one orienting clause — the one place bare state is allowed) → free-form **bold-lead-in** sub-bullets, one per live thread, each ending in a move/decision. Break a client into header + sub-bullets only with 2+ live threads; single-thread and idle clients stay one line. Lead-ins name the actual thread (task/person/signal/loop), never a fixed scope grid or an "Out of Scope" bucket. Skeleton + full `🧭` spec + "what NOT to write" kill list → `System/Templates.md`.
- `Update daily report` → same-day re-run. Per-client fanout (step 1) → append `### 🕒 Update — HH:MM` (24h local) to today's entry. Skip if no material change. Update mini-shape → `System/Templates.md`.
- `help me refocus` → **chat-only**. Per-client fanout (**manifest inheritance:** if a full-fanout run completed within ~4h, reuse its manifests — logged — and re-read only `/Tasks.md` + Calendar + Inbox for deltas; otherwise full fanout) → tight prioritised framing (top 2–3 next moves, sequencing, gated, carry-forward). **No file write, no task direct-writes, no proposal blocks, no done-sweep, no `/Index.md` refresh.** Test each draft: can you start the next action inside 60 seconds?
- `Monday report` → Daily skeleton (Read / 🎯 / 🧭 / 🩺 / 🔁 / 🔮 / 🧠 — moves-first; `🩺 Client health` after 🧭 → `System/Templates.md`) + weekly framing in 🔮 + 🧠, plus per-client **Messages** (Client + Team blocks → `System/Templates.md`) + `## Vault hygiene` **decisions-only digest** (≤5 offender lines that need a decision, quoted from `/Vault hygiene.md`, + a link to it — full lint stays in the file, never embedded verbatim). ~900–1,200 words body (above-the-fold contract: `Read` + `🎯` fit one screen and stand alone; Messages + hygiene digest excluded from the count).
- `Friday report` / `weekly report` → Same as Monday with week-in-review framing in 🔮 (next week + risks) and 🧠 (cross-client patterns + opportunities/risks). ~900–1,200 words body (same above-the-fold contract).

### Same-day re-runs

Explicit via `Update daily report`, OR **automatic** when any report trigger fires and §11 pre-flight grep finds today's date already at top of `/Daily.md` — route to update path without asking. Append `### 🕒 Update — HH:MM` only if new info changes priority/risk/ownership/deadline. Multiple updates/day routine.

### Pre-report hygiene (silent — 5 steps)

**Scope:** every report processes everything new since last run — `/Tasks.md` + Inbox + new meeting notes. No skipping because trigger says "report" not "process inbox."

1. **Per-client parallel agent fanout — required** for daily/Update/refocus/Monday/Friday (protocol-incomplete on skip). One agent per active client **+ 2 shared-surface agents** (`shared-slack-dms`, `shared-calendar`), dispatched in a single message, parallel — the shared agents read the agency-internal channels, DMs, and calendar ONCE and tag findings by client (these surfaces are shared, not client-owned; reading them per-client is redundant). Each per-client agent runs the client-owned checklist (its `/Tasks.md` client section / Obsidian client folder / Slack client channels / Inbox.md / client health) and returns a manifest. Slack channels are read **by `channel_id` from `System/Surfaces.md`** (not search). Main thread merges to `/Log.md` and runs the **coverage gate** — every Surfaces.md channel accounted for ✓/✗/⊘ or `protocol-incomplete` across the combined per-client + shared manifests; cross-client triggers (§14) fire from merged view. **Tag-routing (replaces claim-dedup for shared surfaces):** shared-surface findings arrive pre-tagged by client; the merge step routes each into its client bucket (two tags → both buckets, logged once). Per-client cross-refs still dedup by §9a precedence (flag-not-merge). **Full agents:** one per `active`-Status row in `System/ClientRoster.md` (canonical — derive at runtime, never from a list pinned here). **Light agent (one, combined):** every `standby`/`idle`/`temp-coverage` client per `System/ClientRoster.md` Status. **Skip archived.** **Models, full surface checklist, agent prompts + manifest schemas → `System/Templates.md` "Per-client agent fanout".**
2. Run the done-sweep per §4 (new daily/Monday/Friday only — not Update re-runs): move `[x]` tasks from `/Tasks.md` to `/Archive/Tasks Archive.md`. Note overdue / stale `[/]` / aging `#waiting` for Watch.
3. Reconcile per-client `Deliverables.md` against window → route to Deliverables Updates block (§6).
4. Run `lint vault` silently on **every report that writes to `/Daily.md` (daily/Update/Monday/Friday — not refocus)**. Writes `/Vault hygiene.md` before the report writes its subsection; Monday/Friday embed only the decisions-only digest (full lint stays in the file). **Intraday Update carve-out:** an `Update daily report` re-run following a full daily/Monday/Friday report already linted earlier the same day **inherits** that lint (and the step-5 Index refresh) — re-fire only if no full report ran today or the vault changed structurally beyond task direct-writes / done-sweep / notes routed through Ingest + the proposal blocks. Log the inheritance (not a silent skip).
5. Refresh `/Index.md` from canonical homes on every `/Daily.md`-writing report (replace, set `last_refreshed: <today>`). (Intraday Update re-runs inherit the day's refresh per step 4's carve-out.)

**Friday adds:** state-label relabel pass (sweep `backlog`/`idle` with executable signal, propose label drops) + per-client Deliverables write pass (open each explicitly; eyeball Scope/Contract/Delivery log/Notes; propose per file) + **`System/Surfaces.md` registry confirmation** (surface the channel registry; confirm/add new channels; bump `last_confirmed`).

### Sync-density capacity rule (planning constant)

Treat as **0-execution-capacity signals** in **Read** TL;DR + 🎯 framing:
- **Strategy-call days** (any 1h+ client strategy/planning call) — day absorbs around the call; expect zero closures outside it. Day-after compounds.
- **2+ syncs in same half-day** — equivalent capacity load; close-or-push slip-risk items the day before, not the day of.

Pre-load day before. Don't re-fence binary deadlines on these days; they won't fire.

### Nudges & loose ends — routing (no separate section)

- **Client-side nudges owed** (named contact + what they owe + why) → 🔮 if deadline pressure; 🧭 as "who's waiting on whom".
- **Team-facing reminders** (agency people needing a ping) → 🔮 if gates near-term move; 🧠 if recurring discipline pattern.
- **Self-owned loose ends** (Deliverables gaps, course deadlines, system hygiene) → 🎯 if today's right day; 🔁 if recurring slip.
- **Quiet flag-only** → out of report body; surface in chat as Updates proposal only when relevant.

Items already in an active `/Tasks.md` task with a live due date — surface only if date missed, external nudge needed, or recurrence pattern is the signal worth coaching on.

### Intelligence is the entire report

Every section earns its place by adding intelligence. If a section would only restate the task board, omit it. **Client intelligence surfaces the day it appears — no longer pooled into the weekly reports.** Routing (§14 triggers):

- **Recurrences / blocker convergence / daily-overdue patterns** → 🔁 Stuck patterns. Name the real block + propose unstuck move.
- **Hidden detail you likely missed / something a client will raise next / a grounded upsell opening** → 🔎 Signals & openings (daily, evidence-gated, silent when nothing real). The home for noticing what hides in plain sight, getting ahead of clients, and real value-add upsells.
- **Your own AM craft — anticipating the client, turnaround speed, proactive value, grounded upsell, catching balls before they drop, owning the relationship — plus team-assist (a teammate blocked or owing on one of your clients)** → 🧠 Coach (daily, non-obvious only, evidence-cited).
- **Per-client state shifts** → 🧭 Where each client stands.
- **High-leverage move + what slips otherwise** → 🎯 Top moves — the report's lede, ranked by stakes (prose, never checklist).

**Specific + evidence-based + actionable.** Test each line before saving: *"Would you independently know this from your `Tasks.md` + recent meeting notes?"* If yes, cut.

## 8. Deliverables

`/[Client]/Deliverables/Deliverables.md` per active client (internal accounts need none). Schema → `System/Templates.md`.

**Folder convention:** each client's deliverables live in a `/[Client]/Deliverables/` folder holding the master `Deliverables.md` + that client's calendars + any per-project deliverable docs added over time.

**Health block (must-follow):** each Deliverables.md carries a `## Health` block (🟢/🟡/🔴 + signals). The per-client agent computes it each run; reds/deltas surface in Monday/Friday `🩺 Client health`; `lint vault` flags cooling clients. Scoring + schema → `System/Templates.md`.

**Act immediately on chat input:** scope changes → Scope / Contract & terms. Delivery events ("posted X") → Delivery log. Out-of-scope → Delivery log with `(+)` suffix.

**Each report run (per §7 step 3):** reconcile per-client against window — closed tasks → Delivery log; scope shifts → Scope; KPI/retainer → Contract & terms; out-of-scope → `(+)`; invoice/blocker → Notes. Route through Deliverables Updates block.

**Friday write pass:** open each active-client `Deliverables.md` explicitly; eyeball Scope/Contract/Delivery log/Notes vs prior week; propose per file. Same item unresolved across 2+ Fridays → escalate to Vault hygiene as discipline pattern.

**Ask when** classification unclear (contracted vs out-of-scope) or delivered item doesn't map to any scope entry.

**Computed on demand** (pro-rata, burndown, cycle totals) — generate when asked; Delivery log is atomic truth.

## 9. Meeting notes

Location: `/[Client]/Meeting notes/` or `/[Client]/Meetings/` + `[Client] [call type], [Date].md`.

Structure: `My notes` (yours; optional, most actionable) + `Summary` / `Meeting summary` (recorder or AI) + `Transcript` (may not be present, but **when present, reading it in full is mandatory** — it is **authoritative for ownership** and the richest source for `🔎` signals the summary skips). If a meeting occurred but the note lacks a transcript, fetch it via your meeting-recorder tool if one is connected (e.g. Fathom: `list_meetings` → `get_meeting_transcript`).

H1 and H3 both valid. `Summary` ≡ `Meeting summary`. Files commonly start with `[[Client]]` wiki-link as line 1 (used for Tasks.md routing).

### Action-item attribution (descending self-ownership priority)

1. **Backtick text inside `### My notes`** — your override. **Default: you.** Create a task in `/Tasks.md`.
2. **`### Transcript` (when present)** — authoritative for owner. Match each summary item against transcript dialogue to extract named owner. **Create as your task only if transcript names you OR your §1 role makes it clearly yours.** Items owned by others → log as watch/intelligence in the report body, not a task.

    **Exception — internal agency meetings with senior tasking.** When transcript is from an internal meeting (team sprint, kickoff, internal lab/sync) and a senior stakeholder explicitly names you → create a task **without** role-triage. Senior authority crosses roles. (Define who counts as "senior" for your team in `System/ClientRoster.md` / `SETUP.md`.)

3. **`### Meeting summary` action items (no transcript)** — AI summaries don't reliably attribute ownership. **Do NOT default to you.** Triage per §1 role:
    - Within role → create a task in `/Tasks.md`.
    - Out of role (e.g., PR drafting when you're CM not PR lead; budget approval you don't own) → watch/intelligence, not a task.
    - Ambiguous → flag in chat. Over-assigning is the failure mode.

When uncertain → NOT-you + ask.

### Summary-vs-transcript diff (when both present — deterministic, mandatory)

Full 5-step procedure + triage table format → `System/Templates.md` "Summary-vs-transcript diff". **Mandatory whenever a transcript is present** — the per-client agent runs it during its Obsidian sweep, and the §7 merge-step transcript gate blocks the report until the manifest shows `diff run: yes`. Outputs triage table to `/Log.md`. Resolution rules:
- Both, same owner → high confidence; route per attribution above.
- Summary only → low confidence; ask before routing.
- Transcript only → surface explicitly; route per attribution.
- Owner mismatch → **transcript wins** per §9a.

## 9a. Source precedence

When sources conflict on truth, owner, or active status: highest priority wins. Don't merge contradictions silently — flag in chat.

| # | Source | Note |
|---|---|---|
| 1 | Explicit instruction from you (chat) | Overrides all below. |
| 2 | Backtick annotation in any file | §10 — resolves to a direct edit on the task in `/Tasks.md`. |
| 3 | Active task state in `/Tasks.md` | Source of truth for active work per §3. |
| 4 | Meeting transcript | Authoritative for ownership per §9. |
| 5 | `### My notes` in meeting file | Your observations. |
| 6 | `### Meeting summary` (AI) | Not authoritative; triage by role per §9. |
| 7 | `/Archive/Tasks Archive.md` Done | Historical context. |
| 8 | `/Archive/` + historical reports | Reference only. |

## 10. Backtick annotations (overrides)

A **backtick sub-bullet** (`` - `text` ``) under a task = your override (backticks anywhere in any file also count). Highest priority, processed first. Each resolves to a **direct edit on the matching task in `/Tasks.md`** (§5 Ingest); the "Tasks written/changed this run" chat summary reports it. Plain sub-bullets are general context, not commands.

| Annotation | Action |
|---|---|
| `Completed` / `Done` / `Launched` | Set the task `[x]` (swept to `Archive/Tasks Archive.md` on the next daily report). |
| `Moved to [date]` | Update the `📅` date + re-bucket. |
| `For [person]` / `[Name] owns` | Add an owner note; move to Backlog + `#waiting` if external. |
| `Not for me` / `Not a task` / `Long shot` | Remove the task (or drop to Backlog). |
| `Waiting on [X]` | Add `#waiting` + a blocker note naming X. Move to Backlog **only if the task is `[ ]` open**; a `[/]` in-progress task keeps its Today/Overdue bucket (§3 in-progress rule). |
| `Nudged` / `Followed up` | Append a dated note line under the task. |

## 11. Workflows

### Pre-flight checks (deterministic, before any write)

| Target | Check |
|---|---|
| `/Daily.md` (new dated section) | Grep top for `## YYYY-MM-DD`. Today's date already there → **automatically route to Update path** per §7 same-day re-runs; state routing in chat. |
| `/Daily.md` (Update append) | Most recent `### Update — HH:MM` < current local time (no clock-drift). |
| `/Archive/Tasks Archive.md` (done-sweep append) | Same closure not already in client's Done (no double-log). |
| `/People/X.md` or `/Companies/X.md` (timeline append) | Per §5: newest-first holds after insert; auto-bump `last_updated`. |
| `/Index.md` (refresh) | Every `[[wiki-link]]` resolves; flag broken per §5. |
| `/Log.md` (entry append) | Read top entry for `last_run_ts` — this run's delta window. |

After checks pass → run workflow → append one-line `/Log.md` entry per §3 protocol shape.

### Workflow triggers

| Trigger | Action |
|---|---|
| `daily report` / `Monday report` / `Friday report` | §7 hygiene (per-client fanout) → **Ingest: direct-write tasks to `/Tasks.md` (§5)** → write `/Daily.md` → §6 Generation agents (Entity + Deliverables) → present blocks + Tasks-written chat summary. |
| `Update daily report` | Per-client fanout → append `### 🕒 Update — HH:MM` (skip if no material change). §6 Generation only if new material. |
| `help me refocus` | Chat-only. Per-client fanout (≤4h-old manifests inherited per §7) → tight 2–3 next moves. No file write, no proposals. |
| `prep [client]` / `pre-call brief` | Chat-only. Single-client read (Calendar 48h + Deliverables incl. `## Health` + entities + recent meeting notes + open tasks in `/Tasks.md` + Competitive landscape). Output: likely asks / proactively raise / open loops they own / get-ahead-of. No file write, no proposals. Skeleton → `System/Templates.md`. |
| `market watch [client]` | Per-client WebSearch competitor + sector scan (registry → `System/CompetitiveWatch.md`); dedup vs `## Seen`; chat-only briefing (move → so-what → client-facing line). Material moves route to next report `🧠`/`🔮` + Entity Updates (`/Companies/` Timeline) + optional task Add to `/Tasks.md`. Reports nudge to run it (§14 market-watch trigger). |
| `process meeting notes` / `process [filename]` | Extract action items per §9 (incl. summary-vs-transcript diff if both present); dedup vs open tasks; **direct-write task changes to `/Tasks.md` (§5)** + propose Entity + Deliverables Updates blocks inline. No report. |
| `process inbox` | Read `/Inbox.md`; per `# Header` group, **direct-write self-owned tasks to `/Tasks.md` (§5)** + propose entity/note-draft/discard for the rest. Append `✅ ADDED` to each Inbox bullet written as a task (audit trail). `clear inbox` is explicit. |
| `review tasks` | Query `/Tasks.md` for overdue / stale `[/]` / aging `#waiting`. Per item: nudge / push date / drop tag / remove. |
| `enrich [[entity]]` | Re-read all sources linking entity; rebuild Current Understanding from timeline evidence; propose rewrite. |
| `lint vault` | Health-check pass. **Full check list + output contract → `System/Schemas.md` "Lint vault".** Writes `/Vault hygiene.md`. Soft assertions = protocol-incomplete. |
| `review schema` | Quarterly, mechanical. Scans `/Log.md` 90d for protocol-incompletes + firing rates; identifies uncodified patterns / dead rules / contradictions; proposes Schema Updates block citing `/Log.md` dates as evidence. |

### Ad-hoc asks (no matching trigger)

Any request that matches no trigger row — draft a message, summarize a client's state, answer a question, help complete a task. Default: **chat-only, minimal reads, no ceremony.**

- **Client-scoped read (default):** the client's `System/ClientRoster.md` row → `/[Client]/Deliverables/Deliverables.md` (incl. `## Health`) → `/Companies/[Client].md` + relevant `/People/` pages → the client's `## section` in `/Tasks.md` → the 2–3 most recent meeting notes. Resolve aliases (§5); resolve conflicts by precedence (§9a). **No fanout, no Slack sweep** — read a single channel by ID from `System/Surfaces.md` only if the ask genuinely needs live comms state.
- **Non-client asks:** start at the §13 canonical home for the fact-type; don't search wide when one home answers it.
- **No writes by default:** no Log entry, no proposals, no done-sweep, no Index refresh.
- **If the ask produces writes**, normal gates apply: task changes direct-write per §3/§5 (+ "Tasks written/changed" chat summary); entity/Deliverables changes via §6 proposal blocks; then a one-line `/Log.md` entry + run-commit. Personal boundary + write-time wiki-link validation always hold.
- **Intelligence noticed in passing** (a 🔎-grade signal, a stale loop): flag it in chat; it routes to the next report — don't write it anywhere mid-ask.

*(Rationale: ad-hoc asks otherwise force inference from report-centric protocols, spending context on ceremony the ask doesn't need. This pins the cheap path; the read-list mirrors `prep [client]` minus calendar — one mental model.)*

## 12. Maintenance

Update this file when: new client added/archived, your role on a client changes, a key contact swaps, folder convention changes, task-format / tag conventions shift. Claude flags structural drift and prompts before updating.

Rule evolution (add/prune/Schema Updates format) → `System/Schemas.md` "Schema evolution".

## 13. Canonical homes — one fact, one place

| Fact-type | Canonical home | Reference as |
|---|---|---|
| Open invoice / payment loop | `Deliverables.md` Notes | wiki-link |
| Contract terms (retainer, cycle, KPIs) | `Deliverables.md` Contract & terms | wiki-link |
| Scope (recurring deliverables, cadence) | `Deliverables.md` Scope | wiki-link |
| Delivery events | `Deliverables.md` Delivery log | wiki-link |
| Person role / company / relationship | `/People/[Name].md` frontmatter + Current Understanding | `[[Name]]` |
| Company status / engagement | `/Companies/[Name].md` Current Understanding | `[[Name]]` |
| Entity history | Timeline section | `[[Name]]` |
| Active task / due date | `/Tasks.md` — `## [Client]` → `### Overdue`/`Today`/`Tomorrow`/`This Week`/`Coming Up`/`Backlog` | by title (or `[[Tasks]]`) |
| Done task | `/Archive/Tasks Archive.md` per-client `## Done` | wiki-link |
| Meeting raw capture | `/[Client]/Meeting notes/` or `/Meetings/` | `[[meeting note]]` |
| Cross-client open items | `/Index.md` (§15) | wiki-link |
| Client relationship health | `Deliverables.md` ## Health | wiki-link |
| Per-client competitor watch-list / market-watch seen-cache | `System/CompetitiveWatch.md` | reference |
| Per-client competitive analysis (depth) | `/[Client]/Competitive landscape.md` | `[[wiki-link]]` |

**Rule:** facts at canonical home; wiki-link elsewhere. Same fact in two files → stop and link. Daily.md describes the *change*; canonical home holds the *state*.

## 14. Analysis triggers — intelligence-layer checks (pruned set)

Scan each report run; surface only on evidence. Empty stays silent. **Full 14-row catalogue → `System/Schemas.md`.**

| Trigger | Surface as |
|---|---|
| 2+ open tasks blocked on same upstream entity | "Blocker convergence: [[X]] gates N items. Move on [[X]] is the leverage step." |
| Same blocker/pattern in 2+ client meeting notes within 7 days | "Cross-client pattern: [theme] — consolidate / generalize." |
| Entity timeline gains 3+ entries in 7 days | "Activity spike on [[X]]: [list]. **Propose Current Understanding rewrite.**" |
| Done task title implies obvious follow-up | "Closure unlocks: [[X]] done — propose follow-up: [draft]." |
| Invoice/payment in Daily.md without a `/Tasks.md` task or Deliverables Notes entry | "Money loop missing: [[X]] has no tracking surface." |
| New task tag (beyond `#waiting`/`#upsell`) not in `System/Schemas.md` | "Tag drift: `#[tag]` on [task]; propose Schema Update." |
| Client `Deliverables.md ## Health` drops a level since last assessment | "Client cooling: [[X]] 🟢→🟡 — [signal] → [move]." → surface in `🩺 Client health`. |
| Market-watch moment (competitor in-surface / launch ≤2wks / upcoming strategy call / `Seen` >14d stale) | "→ consider `market watch [client]` before [event]." → surface in `🔮`; evidence-gated. |
| Material transcript/note/Slack detail not reflected in any task or prior report | "🔎 Hidden: [[X]] said/did [detail] — [why it matters] → [move]." → `🔎 Signals & openings`. |
| Open loop a client owns, or a meeting topic they'll likely follow up on | "🔎 Get ahead: [[client]] will likely raise [X] → raise it first." → `🔎`. |
| Client names an unmet need / recurring pain / adjacent goal mapping to an agency capability (or a cross-client playbook that applies here) | "🔎 Opening: [evidence] → [value-add framing], not a discount." → `🔎`; optional `#upsell` task Add. |

Route per "Intelligence is the entire report" (§7) — 🔁/🔎/🧠/🧭/🎯. Never standalone Intelligence H3.

## 15. `/Index.md` — cross-cutting dashboard

Single root file. **Computed, not authored** — regenerates from canonical homes (§13) each report run.

Sections (each from canonical sources, never re-stated):
- Open invoices / payment loops
- Active team handoffs
- Pending contracts / launches with deadlines
- Active feature flags / temp processes
- Stale entities (from `lint vault`)
- Cross-client vendor / partner activations

**Refresh:** §7 step 5. Replace contents. Set `last_refreshed: <today>`. Each line wiki-links to canonical home.

Fact in `/Index.md` without canonical home = routing error → surface in Vault hygiene.
