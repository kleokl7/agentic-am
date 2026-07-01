# Templates

Reference shapes for Claude-authored outputs. Loaded on demand when a workflow trigger fires (per CLAUDE.md routing table). Do not paraphrase — these are the canonical formats Claude copies at runtime.

> Worked examples use a fictional client **Acme Protocol** (short: **Acme**) and **Nova** for cross-client cases, plus fictional teammates **Sam** (leadership), **Alex** (co-lead), and **Dana** (a client contact). Replace them with your own.

## Daily.md trailing-window read (shared primitive)

Shared retrieval used by the `🔁` stuck-pattern forcing function, the `🧠 Coach` compounding check, and the §14 multi-report-pattern trigger. Define once; cite from each. **Never read the whole `/Daily.md`.**

1. Grep `/Daily.md` for `^## \d{4}-\d{2}-\d{2}` to get the offsets of each dated entry.
2. Take the most recent entries inside the trailing window — **21 days** for coaching, **trailing 3 reports / 2 Fridays** for stuck-pattern recurrence.
3. Within each entry, grep only the target emoji header (`🧠`, `🔁`, `🩺`) and read that subsection (offset/limit around the grep hit).
4. Diff the prior-window content against today's draft to compute the delta — what compounded, what recurred, what changed.

## Tasks.md skeleton

`/Tasks.md` is the **active** board (no external task API — the Markdown is the board). One `## [Client]` section per account (include the agency-internal catch-all), each split into up to six `###` buckets. **Ordering is manual** — Claude re-buckets + re-sorts every run (no query engine). Full rules → CLAUDE.md §3. Done history → `Archive/Tasks Archive.md`.

- **Buckets:** `### Overdue` (`📅` already passed, any state — oldest first; daily-recurring rolls to today so never here) · `### Today` (due today + daily-recurring) · `### Tomorrow` (due tomorrow) · `### This Week` (due later this week; week starts Monday) · `### Coming Up` (dated beyond this week) · `### Backlog` (no ETA or paused indefinitely). Omit an empty bucket; **keep the client heading** (write `No outstanding tasks`) until the client goes inactive. Random / archived-client tasks → the agency-internal catch-all section.
- **In-progress rule:** a `- [/]` task is **never moved to Backlog** — it stays in Today (or Overdue if its ETA passed), even when `#waiting`. Only `- [ ]` open tasks drop to Backlog.
- **Boldface in descriptions:** bold the single most important phrase in each task's general-context bullet (the action or the priority-driving fact) — one bold phrase per bullet.
- **Section order:** client sections follow the board rank in `System/ClientRoster.md`. **Within a bucket (by hand each run):** due-first (overdue → soonest → undated last), then priority (🔺 → ⏫ → 🔼 → none).
- **State:** `- [ ]` open · `- [/]` in progress · `- [x]` done (transient — swept on the next daily report).
- **Priority emoji** 🔺/⏫/🔼/none · **Due** `📅 YYYY-MM-DD` (optional) · **Recurring** `🔁 <rule>`.
- **Two sub-bullet kinds under a task:** a plain `- general context` bullet (what / why / source / deadline — Claude-written) and a `` - `backtick note` `` bullet (your channel — §10 override keywords act there; anything else is context).
- **Waiting / idle** live in `### Backlog` with `#waiting` + a note naming who/what is owed.

Example:

```
## Acme Protocol

### Today

- [ ] Verify the signed contract covers the clipping spend ⏫ 📅 2026-06-24
    - Contract signed yesterday (billing to Acme's finance PF); the 15:00 sync never covered clipping. Source: Sam DM, Jun 23
    - `chased Sam — he'll confirm tomorrow`

### Backlog

- [ ] Nudge Dana on the Nova scope ruling #waiting
    - waiting on Dana — advisory vs full management; owed since Jun 9
```

## Tasks Archive skeleton

`/Archive/Tasks Archive.md` is the **Done history**.

```
# [Client]

## Done

- [x] Completed task ✅ YYYY-MM-DD
	  [optional context line(s)]
	  Source: [[meeting note or plain text]]

---

# [Next client]
...
```

**Rules:**
- **Client = `# H1`.** Only present if the client has at least one Done entry.
- **One subsection:** `## Done`. No To do / Backlog / Idle subsections — active tasks live in `Tasks.md`.
- **Append at the bottom of Done** (oldest → newest within each client).
- **Wiki-links** preserved in titles/context. **Never invent a Source wiki-link filename** — plain text if unsure.
- **Backtick annotations** preserved in Done entries (historical context — what you were thinking when the task closed).
- **Done means "off your plate."** Does NOT automatically mean the outcome is confirmed (deal won, PR published). Verify the actual outcome before logging an entity Timeline entry from a Done task.

### How Done entries land (the done-sweep)

On every **new daily / Monday / Friday report** (NOT `help me refocus`, NOT `Update daily report` re-runs), Claude moves each `[x]` task out of `Tasks.md` and appends it to the relevant client's `## Done` section here. Conversion:

- Title → `- [x] title ✅ YYYY-MM-DD` (completion date = today, or the date in a `Completed`/`Done` backtick).
- Backtick context/source → indented context + Source line.
- A recurring `🔁` task that's checked off: the completed occurrence sweeps; the Tasks plugin leaves the next `[ ]` occurrence in `Tasks.md`.

**Silent — no approval needed.**

## People page schema

Frontmatter: `name`, `company` ([[wiki-link]]), `role`, `relationship` (client contact / colleague / external / partner), `last_updated`, `last_verified`.

Body: optional contact links | `### Current Understanding` (2–5 sentences: who they are, how they operate, what matters) | `**Works with:**` + `**Involved in:**` lines | `### Timeline` (newest first, dated, sourced).

## Companies page schema

Frontmatter: `name`, `type` (client / prospect / partner / internal / tool / product), `status` (active / archived / prospect / standby), `last_updated`, `last_verified`.

Body: `### Current Understanding` (3–5 sentences: what they do, the agency's relationship, engagement state, key dynamics) | `**Agency relationship:**` + `**Key budget/deal info:**` + `**Agency team:**` + `**Key people:**` lines | `### Timeline`.

## Report voice (how to write)

*The core rule for every report. Apply it BEFORE the kill list. You read these — write like a sharp colleague talking to you, not a document and not a status feed.*

**Hybrid format (confirmed default).**
- `🎯 Top moves` and `🔎 Signals & openings` → **conversational prose**: a lead-in line, then `Why first:` / `Do this:` / `You decide:` (moves), or a one-line `→ move` (signals).
- `🧭 Where each client stands`, `🩺`, `🔮` → **compact bullets** with `→` markers.

**Above-the-fold contract (length rule).** `Read` + `🎯 Top moves` must fit one screen and stand alone — if you read nothing else, you still have today's 2–3 moves and why. Everything below `🎯` is support. Honest budgets: Daily ~400–500 words; Monday/Friday ~900–1,200 words body (Messages + Vault hygiene digest excluded). Over budget → cut support sections, never the lede.

**Unblocker structure — every move carries all three beats:**
1. **Point to it** — the task / headline, in one glance.
2. **How** — the concrete first step: who to message, where the file or thread is, what to send. Spell it out only when the how isn't obvious; skip it when it is.
3. **If stuck** — name the *real* blocker (usually not the task itself) and the move that unsticks it. The `🔁` instinct applied per-move.

Telling you *what* without *how* or *what's in the way* is the failure. Unblock, don't narrate.

**Sentence and layout rules (readability — must-follow).**
- One idea per sentence. Keep sentences short. A sentence that needs two commas to hold itself together is two sentences.
- No walls of text. A long block tires the eye before reading even starts — break it up. Aim for 1–2 sentences per chunk.
- Each move beat sits on its own line. `Why first:`, `Do this:`, `You decide:` each start a new line, with a blank line between them. White space is a feature, not wasted space.
- A `🧭` thread that runs past ~2 lines splits the state and the `→ move` onto separate lines.
- Active voice, second person ("you"), present tense.
- **Dates: never bare `M/D` (`6/12`)** — bare numeric dates don't read as dates. Within the last week → weekday + spelled month: `last Fri, Jun 12` (past) / `Tue, Jun 16` (ahead). Older than a week → spelled month: `Jun 1`, `May 25`. (ISO headers + `📅`/`Deadline: YYYY-MM-DD` task dates are exempt — prose only.)

**Plain language — write for a busy human, not for a model. (This gets raised more than once — take it seriously.)**
- Say it the way you'd say it out loud to a colleague. If a line sounds like documentation, rewrite it.
- Pick the short common word: *use* not *utilize*, *about* not *regarding*, *so* not *thereby*, *start* not *kick off*, *finish* not *finalize*.
- Name the thing directly. "Send Sam the launch details" beats "facilitate alignment on launch parameters."
- Cut hedging scaffolding ("it's worth noting that", "in order to", "as such"). Delete it and the sentence still stands.

**Boldface (Balanced — steer the eye to the action).** Bold three things, nothing else:
1. the lead-in or headline that opens each `🎯` move and each `🧭` thread;
2. the `Why first:` / `Do this:` / `You decide:` labels and the `→` marker;
3. the single most important phrase in each beat — the action to take, or the fact that forces the decision.

One bolded phrase per beat or bullet, never per sentence. If a whole line is bold, nothing on it reads as bold — keep it to the one phrase that matters and leave the rest plain.

**AI-tells — cut these** (canonical reference: the `humanizer` skill / Wikipedia "Signs of AI writing"; re-run `humanizer` on a draft if unsure):
- **Em-dashes:** ≤1 per bullet. Prefer a comma, a period, or a colon.
- **Antithesis / negative parallelism:** no "isn't X, it's Y"; no "executes a plan instead of discovering one". State the positive thing plainly.
- **Rule of three:** don't force ideas into triplets to sound complete.
- **Copula avoidance:** use *is / are / has* — not "serves as", "stands as", "marks", "represents".
- **AI vocab:** no *leverage* (as verb), *underscore*, *pivotal*, *intricate*, abstract *landscape*, *testament*, *vibrant*, *crucial*, *delve*.
- **Fake-depth "-ing" tails:** no "…, highlighting the broader shift" clauses.

When a draft is done, reread it once as the reader: would a smart, busy person say this out loud to a colleague? If it reads like a report, rewrite it.

## Daily section skeleton

*Intelligence brief, not a task mirror. **Lead with moves; per-client state is support.** Hybrid format per the Report voice spec above — `🎯` + `🔎` in prose, `🧭`/`🩺`/`🔮` in compact bullets. Every line ends in a move or a decision — never bare state (one exception: a client's `🧭` header clause, which orients before its threads break out below it).*

```
## YYYY-MM-DD — Daily

**Read**: One sentence — capacity level + what to brace for today.

### 🎯 Top moves   (the lede — prose, hard-ranked by stakes, top 2–3)
**[The move in one glance — imperative headline.]**
[The stake it carries — one short line under the headline.]

Why first: what earns it the top slot — what gates what, what slips if it's missed. One or two short sentences. **Bold the phrase that forces the priority.**

Do this: the concrete first action(s) — who to message, where the thing is, what to send. **Bold the action itself.** Skip this line only when the how is obvious. If the move is blocked, name the real blocker here and the step that unsticks it.

You decide: the call only you can make. Omit when the move is pure execution with no decision.

(Ranked by consequence, NOT by client order — what you read first and act on. No checkboxes — `Tasks.md` owns the task list. Prose, not bullets (Report voice spec). The headline is a stake-framed distillation, not a restated task title (kill-list #2). Each beat sits on its own line with a blank line between beats. Bold per the Boldface rule: the headline, the `Why first:`/`Do this:`/`You decide:` labels, and the one key action or fact phrase per beat — never the whole line.)

### 🧭 Where each client stands   (supporting detail — justifies the moves above)
- **[[Client]]** 🟡 — one short clause: where this client is heading today.
  - **[Lead-in]**: the specific thread, stated plainly.
    → **[the move it implies / the decision it forces]**
  - **[Lead-in]**: the next thread.
    → **[its move]**
- **[[Single-thread client]]** 🟢 — state → **the move it forces**.  (lone thread = one line, no sub-bullets)
- (idle/paused = one line: "idle — surfacing only"; omit silent clients, never pad with "No change")
Break a client into header + sub-bullets ONLY when it has 2+ live threads. Lead-ins are free-form — name the actual thread (`**Case studies**`, `**Dana**`, `**$12k gate**`, `**Payments signal**`); use a scope word only when it genuinely IS the thread, never a fixed scope grid. The header clause is the one place bare orientation is allowed; every sub-bullet still ends in a move/decision (kill-list #10). When a thread runs past ~2 lines, put the `→ move` on its own line under the state (see the sub-bullets above). Bold per the Boldface rule: the header, each lead-in, the `→` marker, and the one key action phrase in the move — one bolded phrase per sub-bullet, never the whole line. Cap ~1–4 sub-bullets/client.

### 🔎 Signals & openings   (daily — evidence-gated; SILENT when nothing real surfaces, never padded)
Prose bullets, one per signal, each ending in a move. At most ~3–4 lines. Three kinds (use only the ones that fire):
- **Hidden:** something in a transcript / note / Slack / DM that you likely haven't clocked — the detail + why it matters **→** the move. The thing hiding in plain sight; transcripts are the richest source (read them in full, per §9).
- **Get ahead:** something a client will likely raise soon **→** raise it first, before they do.
- **Opening:** a grounded upsell. The client named a need / pain / adjacent goal that maps to an agency capability. Cite the evidence (what they said or did) and frame it as value-add, never a discount **→** when and how to float it.

(Skip the whole section on days with no real signal — an empty `🔎` is correct; a padded one is kill-list #8/#9. This is NOT the banned standalone "Intelligence" essay (kill-list #7) — it carries only non-obvious, evidence-cited signals, each ending in a move. Test every line: would you already know this from your `Tasks.md` + a skim of recent notes? If yes, cut it.)

### 🔁 Stuck patterns   (optional — only if a 3+ day recurrence exists)
Diagnose the real block (usually not the task itself) **→** propose the unstuck move. **If the pattern has recurred 3 reports / 2 Fridays (§14), do NOT re-diagnose — force a binary: kill / restructure / accept.** **A forced binary that survives 2 further reports un-decided is promoted into `🎯 Top moves` as a stakes-ranked move — 🔁 stops being its home.**

### 🔮 Looking ahead (24–48h)
- Calendar holds, deadlines firing, decisions converging **→** what to pre-load or decide now.
- Any client call in the next 24h gets a one-line reflexive read: *"they'll likely ask X → pre-load Y"* (full version via `prep [client]`).
- When a market-watch trigger fires (§14): *"→ consider `market watch [client]` before [event]."* Evidence-gated; silent otherwise.

### 🧠 Coach   (daily — optional, only on a real signal; never generic)
The single coaching touchpoint, aimed at account-management excellence. At most:
- One AM-craft move — anticipating the client, turnaround speed, proactive value before it's asked, retention/upsell grounded in a named need, catching balls before they drop, owning the relationship. Evidence-cited, non-obvious **→** the move.
- Team-assist (folded in): a teammate blocked or owing on one of your clients. **Qualifying** (cheap, speeds one of YOUR client outcomes or builds real capital, doesn't displace your focus) → name the person + what they're blocked on + the specific head-start (a draft / asset / intro) + rough time cost; cap 1–2/day, always a head-start, never "do their job." **Non-qualifying** → surface for awareness with an explicit "be aware — don't take this over."
Skip if no real signal.
```

## Weekly report sections (🩺)

Added to **Monday/Friday** reports only (never daily). Placement: `🩺` after `🔎 Signals & openings` (which itself runs in every report, daily + weekly, right after `🧭`). (Any older weekly "Growth retrospective" / monthly "Leadership review" sections are **retired** — the single daily `🧠 Coach` carries coaching now, re-aimed at AM excellence.)

### 🩺 Client health   (Monday/Friday — deltas + reds only)
Computed from each client's `Deliverables.md ## Health` block. Surface ONLY clients that changed color this week or sit 🟡/🔴; omit unchanged greens (kill-list #8). Each line: **Client** 🟡/🔴 — the signal → **the move/decision you owe** (Boldface rule: bold the client and the move, not the whole line).
- e.g. `Acme 🔴 — master agreement unsigned 7d + $12.5k gate unconfirmed → decision: don't sign the website contract until the MSA + payment land.`

## Update mini-shape (same-day re-runs)

Used for `### 🕒 Update — HH:MM` same-day appends (see CLAUDE.md §7 same-day re-runs rule).

```
### 🕒 Update — HH:MM
**What shifted**: 1–2 sentences on situation now vs this morning.
**Re-read**: If priorities re-sequence, name it. Otherwise omit.
**Open for EOD**: What's at risk if not closed today + why it matters. ("Nothing left — close out." if true.)
```

## Pre-call brief (`prep [client]`)

Chat-only. No file write, no proposal blocks (mirror `help me refocus`). No client arg = brief every client with a meeting in the next 24–48h.

**Reads (single-client, no fanout):** Calendar next 24–48h filtered to the client → its `Deliverables/Deliverables.md` (open Scope, Notes/payment loops, last Delivery, `## Health`) → its People/Companies entity pages (Current Understanding + recent Timeline) → recent meeting notes in `/[Client]/Meeting notes/` or `/Meetings/` → open tasks in `/Tasks.md` (the client's `## H2` section) → relevant `/Index.md` lines → that client's `Competitive landscape.md` if a market angle is live.

**Output (chat-only):**
- **Likely asks** — what they'll probably raise (from open loops they own + last meeting's unresolved items).
- **Proactively raise** — what to put on the table before they do.
- **Open loops they own** — named contact + what they owe + since when.
- **Get ahead of** — the single pre-emptive move.

## Market watch briefing (`market watch [client]`)

Chat-only briefing. Manual trigger; reads `System/CompetitiveWatch.md` for the client's competitor set + sector keywords + `## Seen` cache. WebSearch each, recency-filtered since the last watch; WebFetch promising hits; dedup against `## Seen`.

**Output — grouped per client:**
- **Move** — what a competitor / the sector did (source + date).
- **So what for [client]** — why it matters to this specific client.
- **Client-facing line** — the message to send the client before they see it.

After running: append surfaced URLs to that client's `## Seen` cache (with date). Material competitor moves → route to the next report (`🧠` strategic implications / `🔮` time-sensitive) + propose a `/Companies/[Competitor].md` Timeline append (notability-gated) via Entity Updates + optionally a "flag X to [client]" task Add to `/Tasks.md`. **Per-client depth lives in `/[Client]/Competitive landscape.md` — the briefing is the delta; the landscape file is the canonical analysis.**

## Pre-report manifest

Each line populated by the run; appended to `/Log.md` as this run's scope record.

```
[ ] /Tasks.md read IN FULL — every `## [Client]` section, every bucket, every sub-bullet. Open: N `[ ]` + N `[/]`. Diffed against last run's `task-snapshot`: changes = [reopened [x]→[ ] / re-dated / re-bucketed / re-tagged / added / removed, or "none"]
[ ] /Tasks.md re-bucketed (Overdue / Today / Tomorrow / This Week / Coming Up / Backlog) + re-sorted by hand (due then priority; `[/]` never to Backlog) — manual, no query engine
[ ] Ingest dispositions: N create / N update / N watch / N assist / N not-a-task (full ledger in this entry; any candidate with NO disposition = protocol-incomplete)
[ ] Done-sweep (new daily/Monday/Friday only — none on refocus / Update re-runs): N `[x]` moved /Tasks.md → /Archive/Tasks Archive.md
[ ] task-snapshot written (per task: client | normalized title | state ([ ]/[/]) | due | tags) — the next run's diff baseline
[ ] /Inbox.md read — state: empty | N items
[ ] Meeting notes scanned since last_run_ts — files: [list of paths]
[ ] Slack client channels swept per-client since last_run_ts — **read by channel_id from `System/Surfaces.md`** (slack_read_channel with channel_id=<ID> + oldest=<epoch(last_run_ts)>). NOT slack_search_channels (its index misses internal channels). Every client-channel row accounted for with one state — never silent:
  - per channel: `✓ N msgs` / `✗ read-OK-empty` / `⊘ read-FAILED (reason)` / `⊘ not-swept (reason)` — read-FAILED ≠ empty
  - mention-harvest: any `<#CID|name>` referenced in read channels but absent from Surfaces.md → [list for triage]
[ ] Slack agency-internal + DMs swept ONCE by `shared-slack-dms` (DMs **NOT deferrable** — material decisions land in DMs routinely) — per-row state from the shared manifest
[ ] Google Calendar swept ONCE by `shared-calendar` (last_run_ts → +7 days; list_events on primary calendar) — events tagged by client: [list of title + start time + attendees + client tag]
```

## Monday/Friday message blocks

Per active client, a `#### ClientName` subsection with two copy-pasteable code blocks: **Client** first, **Team** second. Both are Telegram/Slack-ready — no markdown headers inside fences, no wiki-links.

Both cover: (1) **priorities for the week**, (2) **carry-forward** from last week (asks that didn't ship; name the blocker / new ETA). Carry-forward source: prior Friday's "In progress" / "Need from you" lines, prior Monday's priorities, and open `/Tasks.md` tasks with due dates in the prior week. Omit if nothing carries forward — don't pad.

**Canonical shape:** each `#### Client` subsection contains two fenced code blocks (Client first, Team second). Both carry: opener → `This week` (3–5 priorities) → `Carry-forward from last week` (omit if nothing) → `Need from your side` (client) or `@ Person` / `[Function]` assignments (team) → sign-off. Tag individual owners with `@ Name`; functions (Content, BD, PR, Design) for cross-team. **Mirror across blocks** — if the client expects a PR asset by a date, the team block names the owner. See the most recent Monday entry in `/Daily.md` for a live example.

Clients without external comms get a team-only block — write the **Client** fence as one line ("No client message this week — [reason]") to preserve structure. Don't fabricate a client message just for symmetry.

## Proposal block formats

After any report, meeting-note processing, or Inbox triage, present proposal blocks **in chat for approval — never written into the report or any Obsidian doc.**

Canonical Entity Updates format:

```
## Entity Updates Available

### People
- **[[Name]]** — [new timeline entry] — *source: [[file]]*

### Companies
- **[[Name]]** — [new timeline entry] — *source: [[file]]*

### Current Understanding rewrites (material)
- **[[Name]]** — propose rewrite: [one-line reason]

### New entities (notability gate passed)
- **[Name]** ([company]) — mentioned in [[source]]; create page?
```

**Deliverables Updates** blocks use one bullet per proposed change with the target file path. **Tasks are NOT a proposal block** — they're direct-written into `/Tasks.md` during Ingest (§5) and reported as a "Tasks written/changed this run" chat summary (added / updated / completed-swept + the disposition counts: create / update / watch / assist / not-a-task).

Reply: `update all`, `update [name]`, `skip`, or annotate individually.

## Deliverables.md schema

```
---
client: X
status: active | standby | archived
last_updated: YYYY-MM-DD
---

# X — Deliverables

## Scope
- [bullet: recurring commitment — cadence — target]
- [bullet: one-off deliverable — status]

## Contract & terms
[Retainer, cycle dates, budgets, KPIs. Sub-tables if complex.]

## Delivery log
| Date | Deliverable | Source |
|---|---|---|

*Mark out-of-scope items with `(+)` suffix in Deliverable column.*

## Notes
[Free-form material facts.]

## Health
status: 🟢 | 🟡 | 🔴   ·   last_assessed: YYYY-MM-DD
- Last positive client signal: <date> — <what>
- Last friction / unresolved ask: <date> — <what>
- Open money loop: <link to Notes> | none
- Days since last client-side contact: N
- One-line read: <why this color>
```

**Health scoring** (per-client agent computes each run): **🔴** if open payment loop >30d, OR no client-side contact >14d on an active account, OR a friction/unresolved-ask carried >2 reports; **🟡** if exactly one warning signal (silence 7–14d, overdue deliverable, single unresolved ask); **🟢** otherwise. Paused/standby clients sit 🔴 with a read that names it client-initiated (not an agency failure). State lives in this block; Monday/Friday `🩺 Client health` surfaces only **deltas + reds** (Daily.md describes the temperature *change*, this block holds the *state*). One Deliverables.md per active client (internal accounts excluded).

## What NOT to write in reports

*Discipline rail. Run this kill list against every draft before saving. Any item present = revise.*

1. **Top-N Priorities checkboxes.** Mirrors `Tasks.md`. Reports must add a layer above the task board, not duplicate it. (Distinct from the `🎯 Top moves` lede — that's ranked prose with a move/decision per line, never restated task checkboxes.)
2. **Restated task titles as prose paragraphs.** If `Tasks.md` already says it, don't paragraph it back. Reference the underlying task as context inside a leverage framing; don't re-explain it.
3. **§-numbered rule references in the report body** (`§1 updated`, `per §7 step 4c`). Audit trail. Lives in `/Log.md`, not the briefing.
4. **Manifest-style narration** ("Surfaces swept: Tasks, Inbox, Slack, Calendar — N msgs each"). Manifest lives in `/Log.md`, not the report.
5. **"Material changes since [date]"** as a standalone H3. Material changes feed `🧭 Where each client stands` directly; no meta-narration layer.
6. **Source-attribution clutter in the body** (`#acme-internal 5/18 14:26 post-call`). Sources live in `/Log.md` or proposal blocks.
7. **Standalone "Intelligence" H3** as a meta-essay. Intelligence routes into the named sections (`🔁`, `🧠`, `🧭`, `🎯`, plus the evidence-gated `🔎 Signals & openings`) — never as a free-floating essay. `🔎` is allowed precisely because it is gated: non-obvious, evidence-cited signals only, each ending in a move. A `🔎` line that restates known state or pads with generic observation is the banned essay — cut it.
8. **Filler client bullets** (`No change`, `nothing new`). Omit the client entirely. Never pad to look thorough.
9. **Generic advice** (`monitor for X`, `keep an eye on Y`) with no specific signal. If there's no concrete next move, say nothing.
10. **Bare state with no move.** Every line must end in a move or a decision you owe — `🧭`/`🔎` lines via `… → [move]` / `… → decision: …`, `🎯` moves via the `Do this:` / `You decide:` lines. State that names no action = cut or convert. The report leads with `🎯 Top moves`, not per-client status. **Carve-out:** a `🧭` client's header clause may state orientation without a move (it's the "where we're going" summary that sits above the client's threads); every sub-bullet beneath it still must end in a move/decision.

### Prose tells (voice — cut on sight)

Run alongside the content list above. Sourced from the `humanizer` skill (see the Report voice spec):
11. **Em-dash overuse** — more than ~1 per bullet. Replace with a comma, period, or colon.
12. **Antithesis / negative parallelism** — "isn't X, it's Y"; "not just A but B". State the positive plainly.
13. **Packed multi-clause sentences** — break into short ones, one idea each.
14. **Copula avoidance** — "serves as / stands as / marks / represents" → *is / are / has*.
15. **AI vocab** — *leverage* (verb), *underscore*, *pivotal*, *intricate*, abstract *landscape*, *testament*, *vibrant*, *crucial*, *delve*.
16. **Fake-depth "-ing" tails** — "…, highlighting the broader shift".
17. **Same insight restated across sections (content).** An insight lives in ONE home section per the routing table; elsewhere it gets at most a clause-length back-reference. If the same observation appears in the Read, `🔁`, and `🧠`, two of those are padding — keep the home, cut the restatements.
18. **Bare numeric dates** (`6/12`). Readers skip past them. Use `last Fri, Jun 12` (within a week) or `Jun 1` (older) — see the Report voice "Dates" rule.

## Per-client agent fanout

Dispatched at §7 hygiene step 1. One agent per active client + the shared-surface agents below, all in a single message, parallel execution.

**Models — agents read, the main thread decides.** Retrieval agents run a **fast/cheap model**: every per-client agent, the combined light agent, `shared-slack-dms`, and `shared-calendar`. They return **raw verbatim material** — quotes + author + timestamp + permalink; an empty channel collapses to "empty." No summarizing, no ownership calls, no judgment. **All judgment runs on the strongest model on the main thread:** the merge/coverage gate, the summary-vs-transcript diff, action-item extraction + attribution + disposition (Ingest §5), and report writing. Health scoring stays a mechanical rubric the per-client (fast-model) agent computes from raw signals; the main thread decides what to surface in `🩺`. Task data needs no agent — the main thread reads `/Tasks.md` directly. The **two generation agents** (Entity, Deliverables) run the strongest model (§6).

### Agent roster (tiered)

**Full agents** — one per `active` client per `System/ClientRoster.md` Status column (canonical — derive at runtime, never from a pinned list).

**Light agent** — ONE combined agent (fast model, retrieval-only) covering every `standby` / `idle` / `temp-coverage` client per `System/ClientRoster.md` Status. Scope (raw return): new meeting notes since last_run_ts + the client's `-internal` channel if registered. No health re-scoring, no deep transcript mining — if a signal fires, return it raw and escalate that client to a full sweep next run. (Task data is read by the main thread directly, not here.)

**Agency-internal agent scope:** the agency-internal folder + Inbox cross-cutting items (raw return). Task data is read by the main thread directly, not here. It does NOT read the agency-internal Slack channels, DMs, or calendar — those belong to `shared-slack-dms` / `shared-calendar`.

**Skip** archived entirely. Reading a paused-client surface at full depth is wasted scope.

### Surface checklist (every agent runs all for its client)

- **Tasks** — NOT read by the agent. The main thread reads `/Tasks.md` directly (the task layer needs no agent, §6). Skip this surface.
- **Obsidian** — that client's folder: new meeting notes since `last_run_ts`. **For each new note with a `### Transcript`, return the raw transcript dialogue verbatim (speaker + timestamp + quote) — do NOT run the summary-vs-transcript diff; the main thread runs it.** If a meeting happened (per your meeting-recorder tool) but the note has no transcript, flag it (the main thread fetches if needed). Also return raw: `Deliverables/Deliverables.md` (active clients only), backtick annotations, recent People/Companies Timeline activity for client-linked entities. Transcripts are the richest source for `🔎` signals — return the raw quotes; the main thread judges them.
- **Slack — client channels** — read every channel listed for this client in `System/Surfaces.md` by `channel_id` (`slack_read_channel`, `oldest=<epoch(last_run_ts)>`). Read by ID — NOT `slack_search_channels` (its index misses internal channels). **On a failed read: retry once by ID; if it still fails, mark `⊘ read-FAILED (reason)`. Never fall back to search; never record a failed read as empty.** Capture `<#CID|name>` refs absent from Surfaces.md for mention-harvest.
- **Google Calendar (client-filtered)** — the **shared-calendar agent** pulls the full window once; the per-client agent does NOT read the calendar. Client-relevant events arrive pre-tagged via the merge step.
- **Cross-surface signals (DMs + agency-internal Slack)** — NOT read here. The **shared-surface agents** read these once and tag by client; the merge step routes client-tagged items into this client's bucket. (Rationale: these surfaces are shared across all clients; reading them per-client is redundant. The DM sweep remains **NOT deferrable** — it just lives in `shared-slack-dms` now.)
- **Inbox.md** — bullets under this client's `# Header` groups, plus cross-cutting bullets that mention the client.

**Channel-name convention:** channels without a client prefix = agency-internal (handled by the agency-internal agent); channels with a client prefix = that client.

### Why parallel per-client

Sequential single-thread sweeps drift — steps get skipped, surfaces get summarized rather than read, no enforcement that every surface was actually touched. Per-client agents with self-contained prompts make each sweep auditable: every agent returns its checklist explicitly, or main thread flags `protocol-incomplete` for that client.

**Shared surfaces are the exception.** DMs, agency-internal channels, and the calendar are not client-owned, so reading them per-client meant redundant reads + a claim-dedup reconciliation. Those moved to the shared-surface agents (read once, tagged at source). Per-client agents keep the surfaces that are genuinely one-client — reading that client's notes + its own channel once, in full, raw.

### Per-client agent prompt template

Dispatched via Agent tool, one per active client, all in a single message. Substitute `[CLIENT]` + `[ROLE]` + `[CHANNELS]` + `[LAST_RUN_TS]` per client.

```
You are the [CLIENT] **retrieval** agent for the Lunar Notes report run on [TODAY]. Return RAW material only — quotes + author + timestamp + permalink; the main thread does all judgment (diff, extraction, attribution, disposition, 🔎 calls).

Your task: sweep ALL surfaces below for [CLIENT] since [LAST_RUN_TS], then return a structured manifest. The main thread merges your manifest with the other client agents' to produce the report.

Client context: [ROLE — e.g., "AM; sole lead Fridays per the co-lead coverage rule"]
Client Slack channels: [CHANNELS — name + channel_id rows copied from System/Surfaces.md for this client]
last_run_ts: [LAST_RUN_TS, ISO 8601]  (convert to Unix epoch for Slack `oldest`)

Run ALL surfaces (skipping any flags protocol-incomplete for this client):

1. Obsidian — read /[CLIENT]/ folder: new meeting notes since last_run_ts (filename date or file mtime). For EACH new note with a `### Transcript`, return the raw transcript dialogue VERBATIM (speaker + timestamp + quote) — do NOT run the diff or extract action items; the main thread does that. If a meeting happened (per your meeting-recorder tool) but the note lacks a transcript, FLAG it (do not fetch — the main thread decides). Also return RAW: Deliverables/Deliverables.md, backtick annotations in any file (file + line + text), recent Timeline entries on client-linked People/Companies, and any 🔎-signal-candidate quotes (with source — no judgment on them).
2. Slack client channels — for EACH channel_id above, call slack_read_channel with channel_id=<ID> + oldest=<epoch(last_run_ts)>. Read by ID — NOT slack_search_channels (its index misses internal channels). If a read errors: retry once by ID; if it still errors, mark that row ⊘ read-FAILED (reason). NEVER fall back to slack_search_channels; NEVER record a failed read as empty. Return matched messages VERBATIM (quote + author + timestamp + permalink). While reading, capture any `<#CID|name>` reference not in Surfaces.md → report under mention-harvest.
3. Inbox.md — read /Inbox.md; return bullets under [CLIENT] # Header + cross-cutting bullets mentioning [CLIENT], verbatim.
4. Client health (Deliverables.md clients only — skip internal accounts) — compute this client's health from the raw signals per System/Templates.md "Deliverables.md schema" Health scoring (🟢/🟡/🔴) — a mechanical rubric, not judgment — and note the signals.

(Tasks are NOT read here — the main thread reads /Tasks.md directly. You are a RETRIEVAL agent: no summarizing, no ownership calls, no diffing, no upsell/🔎 judgment — return raw material; the main thread does all judgment.)

NOTE: Do NOT read DMs, agency-internal Slack channels, or the full calendar. Those are swept once by the shared-surface agents and arrive pre-tagged to [CLIENT] via the merge step. Reading them here is the redundancy this design removes.

Return your manifest in the schema below. Account for EVERY surface and EVERY Surfaces.md channel with one explicit state — never silent:
  ✓ swept (N msgs) / ✗ read-OK-empty / ⊘ read-FAILED (reason) / ⊘ not-swept-this-run (reason).
**read-FAILED is NOT empty.** Any silent surface, or any "empty" that was actually a failed read = protocol-incomplete for [CLIENT].
```

### Shared-surface agents

Dispatched in the SAME parallel message as the per-client agents (one wave). Two agents, each reading a cross-cutting surface exactly once and tagging findings by client.

**Roster:** `shared-slack-dms` (agency-internal channels + DMs), `shared-calendar` (full calendar window). Total fanout per report = one full agent per `active` client + 1 light agent + 2 shared agents. Dispatch in one wave; if the active count ever exceeds the concurrency cap, split into waves — never drop a client to fit.

#### shared-slack-dms agent prompt   (fast model)

```
You are the shared-surface agent (Slack-internal + DMs) for the Lunar Notes report run on [TODAY].

Your task: read EVERY agency-internal Slack channel AND every DM in System/Surfaces.md ONCE, since [LAST_RUN_TS], and return material findings each TAGGED with the client(s) it touches. The per-client agents do NOT read these surfaces — you are their single source for cross-cutting signal.

Active clients to tag against: per System/ClientRoster.md (Status column). People→client mapping: same file.
last_run_ts: [LAST_RUN_TS, ISO 8601] (convert to Unix epoch for Slack oldest).

1. Agency-internal channels — for EACH channel_id in the "Agency-internal / cross-client coordination" section of Surfaces.md, call slack_read_channel with channel_id=<ID> + oldest=<epoch>. Read by ID — NOT slack_search_channels. On a failed read: retry once by ID; if it still fails, mark ⊘ read-FAILED (reason). Never fall back to search; never record a failed read as empty.
2. DMs — for EACH user_id in the Surfaces.md DM table, slack_read_channel with channel_id=<user_id> + oldest=<epoch>. NOT deferrable — material decisions land in DMs routinely.
3. While reading, capture any <#CID|name> reference not in Surfaces.md → mention-harvest list.

For every material item, emit: the item + source (channel/DM + permalink) + the client(s) it touches. If you cannot tell which client, put it in an "unclear-client" bucket for the merge step. Senior-tasking exception (CLAUDE.md §9): a directive from a senior stakeholder naming you is a finding regardless of client.

Return the shared-surface manifest schema below. Account for EVERY channel and EVERY DM with one explicit state — never silent: ✓ swept (N) / ✗ read-OK-empty / ⊘ read-FAILED (reason) / ⊘ not-swept (reason). read-FAILED ≠ empty.
```

#### shared-calendar agent prompt   (fast model)

```
You are the shared-calendar agent for the Lunar Notes report run on [TODAY].

Your task: list_events on the primary calendar from [LAST_RUN_TS] through +7 days (past since last_run_ts, today, next 48h–7d). For each event, emit title + start time + attendees + the client(s) it touches (match attendees/title against System/ClientRoster.md). Unmatched events go in an "internal/other" bucket.

Return: a flat list of events, each tagged with client(s) or "internal/other". State the window read.
```

#### Shared-surface manifest schema

```
## Shared-surface manifest — run YYYY-MM-DD HH:MM

### Agency-internal channels — per Surfaces.md row
- [#channel — ✓ N msgs / ✗ read-OK-empty / ⊘ read-FAILED (reason)]

### DMs — per Surfaces.md row
- [Person — ✓ N msgs / ✗ empty / ⊘ failed]

### Mention-harvest
- [<#CID|name> seen but not in Surfaces.md] or "none"

### Tagged findings (route to per-client buckets at merge)
- [client tag(s)] — finding — source permalink
- unclear-client: [finding — source — why ambiguous]

### Calendar (from shared-calendar agent)
- [client tag(s) | internal/other] — title — start — attendees
```

### Manifest schema (each agent returns)

```
## [CLIENT] manifest — run YYYY-MM-DD HH:MM

### Surfaces touched
- (Tasks: not read by the agent — the main thread reads /Tasks.md directly.)
- Obsidian: new meeting notes [paths] — per note: `transcript: present/absent — raw dialogue returned: yes/no` (**transcript present but raw dialogue not returned = protocol-incomplete**); Deliverables.md last modified [date]; backtick annotations [list with file + line + text]
- Slack client channels: per Surfaces.md row — [#channel — ✓ N msgs / ✗ read-OK-empty / ⊘ read-FAILED (reason) / ⊘ not-swept (reason)]
- Mention-harvest: [`<#CID|name>` seen but not in Surfaces.md → for triage] or "none"
- Inbox.md: [N bullets relevant]
- (DMs / agency-internal / Calendar: covered by the shared-surface manifests — never listed here)

### Client health (Deliverables.md clients only)
- Health: 🟢/🟡/🔴 — one-line read — signals: [last positive / last friction / open money loop / days-since-client-contact]. If changed since `last_assessed`, propose a Deliverables.md `## Health` update. (Skip for internal accounts.)

### Material findings (route to report intelligence layer)
- [decision / state shift / blocker convergence / capacity signal — with source citation]
- 🔎 signal candidates: [hidden detail you likely missed / something the client will raise next / a grounded upsell opening — each with source + the "so what"]

### Action-item candidates (raw — main thread dispositions tasks; Entity/Deliverables route to proposal blocks)
- Entity: [proposed Current Understanding rewrite or Timeline append, with source]
- Deliverables: [proposed Scope / Contract / Delivery log / Notes update]
- Task candidates (RAW — do NOT pre-judge ownership or propose a task): [the action item as stated + who is named as owner + source]

### Cross-client refs (may overlap other agents' manifests)
- [DM/calendar/internal-channel item also relevant to [other client] — main thread will dedup]
```

### Merge step (main thread, after all agents return — runs BEFORE the report body is written)

1. Receive all per-client manifests.
2. **Coverage gate (blocking — runs before any report text is written).** Verify EVERY `System/Surfaces.md` channel + required surface is accounted for — client channels via the per-client manifests; agency-internal channels + DMs + calendar via the shared-surface manifests. One explicit state per row across the combined set. Any `read-FAILED` row → **re-read that channel by ID once from the main thread before accepting it as a gap.** Any still-unaccounted / `read-FAILED` / `not-swept` row → write `protocol-incomplete: [surface] — [reason]` to `/Log.md`, naming the exact gap. The report does not write until every row is accounted for or flagged. Scope the claim honestly: "complete w.r.t. Surfaces.md as of `<last_confirmed>`." Any mention-harvested channel not in Surfaces.md → list as un-triaged gap (gate not clean until triaged or registered).
3. **Transcript gate (blocking) — the main thread runs the diff.** For every new meeting note with a transcript, the MAIN THREAD runs the summary-vs-transcript diff from the raw dialogue the retrieval agent returned, BEFORE the report writes. The agent only returns raw; the diff + action-item extraction are main-thread judgment here. Any transcript whose raw dialogue wasn't returned → re-read it, or flag `protocol-incomplete: [note] — raw transcript missing`.
4. **Tag-routing (replaces claim-dedup for shared surfaces).** Route shared-surface tagged findings into per-client buckets by their client tag(s). A finding tagged to 2 clients lands in both buckets, logged once with both tags (no double-count). Resolve the "unclear-client" bucket by ClientRoster.md + report context; if still unclear, attach to the most-likely client and flag in /Log.md. **Per-client cross-refs still dedup:** when a per-client manifest's "Cross-client refs" item overlaps another manifest (e.g. an Acme transcript naming Nova), assign it to exactly one client by §9a precedence + context — flag-not-merge, logged.
5. Write consolidated manifest to `/Log.md` as this run's scope record.
6. Cross-client triggers (CLAUDE.md §14) fire from the **merged view**, not from any single agent. Pool the `🔎` signal candidates from every manifest here → route to the report's `🔎 Signals & openings`.
7. **Ingest (main thread — §5).** Read `/Tasks.md` in full. Extract every action-item candidate from the raw manifests (transcripts / Slack / DMs / notes / inbox), reconcile against `/Tasks.md`, disposition each (`create` / `update` / `watch` / `assist` / `not-a-task`), and **direct-write** the create/update dispositions — BEFORE the report body is written. Log the disposition ledger + the end-of-run task-snapshot.

### Sources rule

Material content from notes / Inbox / Slack feeds the proposal blocks. Slack-derived items cite channel + message permalink as Source. Apply §9 attribution rules (don't default to you unless explicitly yours). When Inbox-derived items are written as tasks in `/Tasks.md`, append `✅ ADDED` to each source bullet (audit trail; don't delete — `/Inbox.md` clears only on explicit `clear inbox`).

## Summary-vs-transcript diff

When a meeting note has both `### Meeting summary` AND `### Transcript`: deterministic 5-step procedure, **mandatory**. The MAIN THREAD runs it from the raw transcript dialogue the retrieval agent returned; the merge-step transcript gate blocks the report until it's done. Reading the summary alone and skipping the transcript is exactly the failure this gate catches. Leaves a paper trail in `/Log.md`.

**Transcript-only note** (transcript present, no summary): still read it in full and extract action items + `🔎` signals — nothing to diff, but the read is mandatory.

1. Read summary in full. Extract action items as **list A**.
2. Read transcript in full. Extract action items dialogue-by-dialogue with named owners as **list B**. While reading, note any `🔎` signal candidates the summary skipped — hidden detail, an ask the client will raise next, an upsell opening (with the quote/timestamp).
3. Diff A against B:
   - **Both, same owner** → high confidence; route per CLAUDE.md §9 attribution.
   - **Summary only** → AI-generated, ownership unverified; flag low confidence and ask before routing.
   - **Transcript only** → summary missed it; surface explicitly and route per attribution.
   - **Owner mismatch** → **transcript wins** per §9a precedence.
4. Produce triage table in this run's `/Log.md` entry:

   ```
   | Item | In summary | In transcript | Owner (transcript) | Routing |
   ```

5. Routing per triage outcome:
   - **Routed-to-you** → direct-write a task to `/Tasks.md` (§5 Ingest).
   - **Routed-to-other** → `/Daily.md` intelligence-layer Watch line (not a task).
   - **Flagged-low-confidence** → ask in chat before routing either way.

## Generation agent prompts

Dispatched at §6 Generation — two parallel agents in one message after the report writes to `/Daily.md`. Each prompt is **self-contained** (the agent didn't see the report-write conversation — brief like a colleague who just walked in).

**Model:** dispatch both with the strongest available model — deterministic rules with structured output, run at the strongest tier so wiki-link validation and reconciliation don't miss.

### Entity Updates agent

```
You are the Entity Updates agent for a Lunar Notes report run on [TODAY].

Your task: scan the merged per-client manifests + today's /Daily.md draft for entity activity. Propose Current Understanding rewrites + Timeline appends per CLAUDE.md §5. Output an Entity Updates block per System/Templates.md "Proposal block formats".

Inputs (attached at dispatch):
- Today's report draft (/Daily.md top entry)
- Merged per-client manifests (this run's /Log.md scope record)

Read on demand:
- /People/ and /Companies/ for wiki-link validation
- Source meeting notes / Slack permalinks cited in manifests

Rules to follow:
- Notability gate: new entity file only on (a) explicit ask OR (b) 3+ mentions across distinct sources with material signal.
- Don't fabricate wiki-links. Missing target → flag in block for plain-text fallback (don't stub).
- Write-time wiki-link validation: every [[Name]] must resolve to an existing file in /People/, /Companies/, or a meeting note.
- Canonical Aliases: resolve every name against the FULL table in CLAUDE.md §5 — read it at run time, do NOT work from an embedded copy.
- Timeline append-only, newest first, dated, sourced.
- Don't log noise (skip "X was on the call"; log "X approved the $25k program").
- Current Understanding rewrite only on material change (role shift, deal movement, strategy pivot). On rewrite, bump last_verified.

Output: Entity Updates block in chat-ready format (### People / ### Companies / ### Current Understanding rewrites / ### New entities subsections).
```

### Deliverables Updates agent

```
You are the Deliverables Updates agent for a Lunar Notes report run on [TODAY].

Your task: scan merged per-client manifests + today's /Daily.md draft for delivery events, scope shifts, KPI changes, and out-of-scope work. Propose per-client /[Client]/Deliverables/Deliverables.md updates per CLAUDE.md §8. Output a Deliverables Updates block per System/Templates.md "Proposal block formats".

Inputs (attached at dispatch):
- Today's report draft
- Merged per-client manifests

Read on demand:
- Each active client's /[Client]/Deliverables/Deliverables.md (internal accounts have none — skip)

Active clients with Deliverables.md: derive from System/ClientRoster.md (active clients, excluding internal accounts).

Routing of findings (per §8):
- Closed task representing a delivery → Delivery log row (with Date, Deliverable, Source).
- Out-of-scope delivered work → Delivery log with (+) suffix.
- Scope changes (retainer cadence, recurring deliverable add/remove) → Scope section.
- Contract / KPI / retainer / cycle changes → Contract & terms.
- Invoice / blocker / scope-adjacent items → Notes.

Ambiguity: ask in chat rather than guess (contracted vs out-of-scope, or a delivered item that doesn't map to any scope entry).

For Friday runs, additionally: open each active-client Deliverables.md explicitly, eyeball Scope/Contract/Delivery log/Notes vs prior week, propose any drift findings. Same item unresolved across 2+ Fridays → flag for Vault hygiene.

Output: Deliverables Updates block grouped per client, with target file path + proposed change per item.
```
