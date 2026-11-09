# Templates

Canonical shapes, prompts and schemas Claude copies at run time. Loaded per the `System/CLAUDE.md` routing table. Do not paraphrase these formats.

> **Template note.** Worked examples use a fictional cast: **Acme Protocol** (your AM-lead account, contact **Dana**), **Nova** (an account where you support and **Riley** leads), **Morgan** (leadership, senior tasking). `[YOUR NAME]` is you, the operator. Replace them with your own portfolio. Four modules are optional, and every step that touches one applies only when you set it up: the Telegram read (Surfaces "Telegram chats"), the content-calendar board (Surfaces "Standup sources"), the client-brain repos (`System/BrainSync.md`) and a secondary task app (`System/Task app.md`, `status: on`).

## Tasks.md skeleton

Format rules → `System/Schemas.md` "Task format + tags". Shape by example:

```
## Brief
> [!brief] 2026-06-24 09:40 · 1 new alarm · 1 carried
> **Acme's launch week starts with one money question still open.** Clear it before the next invoice goes out.
> **Do this first:** ask Morgan whether the signed contract covers the clipping spend. *(8 days · Morgan DM)*
> - 🟡 Nova — the client moved its v2 launch to Tue, Jul 7, and Riley replans the calendar. Know it.
> **Today:** 11:00 Acme marketing sync · 15:00 Nova weekly (Riley leads)
> **Ahead:** Fri, Jun 26 Acme usage recap due · Mon, Jun 29 Acme KOL wave starts
> 💡 **[[Acme Protocol]] · idea** — Nova's three teasers before its reveal thread worked last month → use the same cadence for Acme's launch thread. *(#1)*
> *Checked 3 of 3 clients, 29 of 30 conditions. 1 unverifiable (Nova). Ledger: 1 offered, 0 repeats blocked.*

## Acme Protocol

*Launch month: the KOL wave starts Mon, Jun 29 and the contract renews Aug 31. → `Acme Protocol/Deliverables/Deliverables.md`*

### Standup
**Daily Standup - Wed, Jun 24**
- Social · Daily post: [Launch countdown, day 5](https://[your-calendar-board]/p/<project_id>/a/<card_id>) · copy ready, design in progress

**In progress**
- SEO · Staking explainer article: draft 80%, Dana sees it Fri, Jun 26

### Today

- [ ] Decide: run the launch AMA on Telegram or on X Spaces? 🔼 📅 2026-06-24
    - **Dana wants the answer before Friday; it blocks the AMA invite.** Telegram reaches holders, Spaces reaches new users. Source: Acme Deliverables Scope
    - Since Jun 20 — Dana asked on the weekly sync. Source: [[Acme Protocol weekly sync, 2026-06-20]]
- [ ] Answer Dana's question on the KOL disclosure wording ⏫ 📅 2026-06-24
    - **She asked on Jun 22 and has no answer.** The agency's standard disclosure covers it. Source: `#acme-client`, Jun 23
    - Since Jun 22 — Dana asked in the client channel after the KOL list review. Source: `#acme-client`, Jun 22
    - `sent it on Telegram`

### Backlog

- [ ] Launch-week teaser thread #deliverable 🔼
    - **[[Riley]] owns it. Client ETA: 2026-06-30.** Promised to Dana on the Jun 20 sync.
```

Tasks sit directly under each other with no blank line. Every open task carries one priority marker, and its title opens with a verb and stays at 100 characters or fewer (a `#deliverable` tracker is a noun phrase). The `Since <date> —` bullet carries no bold and says who asked and where before its source. Backtick bullets are yours. A `### Standup` block (the day's first sync, "The Standup") sits above the first bucket.

## The Brief

A `> [!brief]` callout under a `## Brief` heading, above the first `## Client` heading in `/Tasks.md`, **replaced on the day's first sync, updated in place on a same-day sync, never appended** (CLAUDE.md §7). An update keeps the lines that still hold, rewrites the ones that moved, adds the day's new context, drops what got done, and refreshes the header time and the coverage line. The heading lets you fold the Brief in Obsidian; it is not a client, and the validator and lint skip it. Replace the callout only and keep the heading. Printed in chat at the end of the run. Maximum 15 lines, the heading not counted.

| Line | Content |
|---|---|
| 1 | `> [!brief] YYYY-MM-DD HH:MM · N new alarms · N carried` (`quiet · N carried` when nothing is new) |
| 2 | Lede: one or two sentences, one bold phrase. What kind of day this is. |
| 3 | `**Do this first:** the one action.` *(age · source)* It comes from a new alarm, or it is the most pressing task due today. Omitted only when nothing new trips and nothing is due. |
| 4–8 | 🔴 / 🟡 lines for **new** trips with **nothing on the board to do** ("know it"), one line each, 🔴 first. A trip that produced or updated a task is not repeated here. |
| 9 | `**Today:**` today's timed events only, in time order. Omitted on a day with none. |
| 10 | `**Ahead:**` at most four dated items inside 7 days that need a move before their day (a launch, a deadline, a call to prepare). Not the calendar: a routine weekly call stays off. |
| 11–12 | ≤ 2 💡 lines: `💡 **[[Client]] · lens** — observation → move. *(#N)*` |
| 13 | The coverage line, italic. Always the last line. |

Rules:
- **Every line adds what the board cannot show.** A restated task title, a state with no action, generic advice, a machine code (`C4`, `protocol-incomplete`, `[confirm:]`) → cut or rewrite.
- **A line is 280 characters or fewer** (lint). A 15-line cap alone is easy to meet with one line that holds four days of calendar. If a line needs more, the detail belongs on a task.
- **New alarms only.** The header counts the trips that are new this sync (Watchboard "New and carried"); carried trips live on their tasks and take no line. A header that counts every carried blocker again reads the same every day and stops being read.
- **Sources in plain words:** `the client group`, `the weekly call`, `Morgan's DM`. Message numbers, timecodes and channel slugs stay on the task, where the link works. The ledger id `*(#N)*` is the one code a Brief keeps.
- **Flood day:** more trips than lines → the 🔴 lines stay, 🟡 "know it" lines collapse to one line naming the clients. Never drop a 🔴.
- **Repeat trips** on an unchanged fact get no Brief line at all once a task carries them; the task's age is the counter.
- **Voice:** a sharp colleague talking to you. Short sentences for Claude's own words (Simplified Technical English works well): one idea per sentence, 25 words descriptive, 20 instruction, active voice, second person. Dates never bare `M/D` (`Tue, Jun 16` inside a week; `Jun 1` older). Quoted material is exempt.
- **Cut on sight:** em-dash chains, antithesis ("not X, it's Y"), forced triplets, *leverage* / *underscore* / *pivotal* / *landscape* / *testament* / *crucial* / *delve*, "-ing" tails, hedging scaffolding.
- Before saving, read it once as the reader: would a busy person say this out loud?

## The Standup

The team's message for the day, one block per client, sent by you by hand (CLAUDE.md §7a). A `### Standup` block at the top of a client's `## [Client]` section: below the italic preamble, above the first bucket. **Written on the day's first sync only** — a same-day sync, an execution run and a `process` run never touch it. Not printed in chat; stripped from any client-brain push. A client gets a block when any group has an item, a Done item alone included, so a delivery is never lost over a weekend; `[Agency internal]` never does.

```
### Standup
**Daily Standup - Wed, Jun 24**
- Social · Daily post: [Launch countdown, day 5](https://[your-calendar-board]/p/<project_id>/a/<card_id>) · copy ready, design ready
- Social · Weekly insights (optional): [today's report](<pipeline link from standup.py>)
- Social · 10–15 replies
- SEO · [X article: how Acme's staking vaults work](https://[your-calendar-board]/p/<project_id>/a/<card_id>)

**In progress**
- SEO · Staking explainer article: draft 80%, Dana sees it Fri, Jun 26
- Social · Launch teaser thread: with Riley, out Tue, Jun 30

**Done**
- ✅ Creative · Launch banner set: done Tue, Jun 23
```

| Group | Built from | Rule |
|---|---|---|
| `**Daily Standup - Ddd, Mon D**` | the client's `**Daily standup**` lines in `Deliverables.md` Scope whose days include today + `python3 .scripts/standup.py --date <today>` (when the content-calendar board is set up) | Match each cadence line to the day's cards whose `source` is its `calendar:` project, then by type: a post or repost line takes `post` and `announcement` cards, a line naming LinkedIn takes the cards whose title names LinkedIn, before any post line, an article line takes `growth` cards and any card `standup.py` labels SEO (an "X article: …" card is an article whatever its type, and shows as `SEO · [title](link)`). The cadence label wins on a matched card, and a second matching card gets its own line. A required line with no card shows its label alone (`Social · Daily post`): the team reads it as the day's job. An optional line says `(optional)` and needs no card. A `link:` pipeline line links `[today's report](link)` when the script says `ok`, else `[latest report](latest)`; a `link:` URL is used as given. A card with no cadence line shows when it is a deliverable. Without a board, the group is built from the cadence lines alone. |
| `**In progress**` | `/Tasks.md` + the client's `Deliverables.md` Notes and Spend | The deliverables the team is producing or closing now, **whatever their due date**: `#deliverable` trackers, deliverable tasks in flight (`[/]`, `[>]`, or dated or `#waiting` with work started), and close-outs the team runs, such as a KOL payment cycle. A blocked item says what it waits on. **Leave out** your own prep (an incentive proposal, a scope draft, a creator shortlist), calls and meetings, and anything the Today group already shows (a reply tracker repeats the replies line). About 3–6 lines per client: fewer hides in-flight work, more turns the standup into a task list. Carried every day until its task is done. |
| `**Done**` | the block being replaced + `/Archive/Tasks Archive.md` + the Delivery log | An item of the old block's In progress whose task was archived as done (its `✅` date) or has a Delivery-log row → `✅ … done Ddd, Mon D`, shown once. Only the deliverable itself counts: a closed approval, review or send-for-feedback step ("draft shown to Dana") is not Done while the post or doc it serves has not shipped. An item that left the board any other way (`Not mine`, `Not a task`, deleted) is dropped: the Log line names it, the standup does not. |

Omit an empty group. No checkboxes anywhere in the block, in any list style: the validator errors on one (`STANDUP_CHECKBOX`). The block sits above the first bucket (a block below one is warning `STANDUP_PLACEMENT`); for a client with no open task, the `No outstanding tasks.` line follows the block and ends it.

**Deliverable or own task.** A deliverable is work the client receives or the public sees: a post, replies, a design, an article, a newsletter, a doc, a spec, a strategy, a report, a dashboard, an announcement. Your own tasks are the work around it — chase, ask, nudge, pay, invoice, decide, test, brief, review, book, and your own proposals and scope drafts — and never show. One exception: a close-out the team runs (a KOL payment cycle) shows under In progress. A task that sends a deliverable to the client is a deliverable (`Send Dana the … spec`); a task that gets something from someone is not (`Get Riley's references for the designer`). A `` `Not for standup` `` or `` `For standup` `` backtick under a task overrides the rule (CLAUDE.md §10).

**Line shape:** `Label · item: [title](link) · state`. Labels: Social, Community, PR, KOL, SEO, Email, Creative, Strategy, Growth, Reporting. A card takes the label `standup.py` gives it. The state is the card's Copy and Design words (`copy ready, design needed`), `posted` for a card the script marks `published`, or, in progress, the next step and its date in a few words (`80% by Fri`, `client sees it tomorrow`), not who starts what when. Dates `Thu, Jun 25`, never bare `M/D`. Brief: one line per item, no tags, no names unless the name is the next step.

**Links, in order:** the calendar card — the script's `link`, from `cards` for today or from `nearby` (cards within 14 days, each with its date) for an item in progress whose card sits on another day; never typed by hand → the doc, Miro, Figma or Typefully link on the task, on its cadence line (`link:`) or in `Deliverables.md` → plain text, listed under `no link:` in the Log line so the link can be added. **The Log names an item on the first day it has no link, not every day** (a list that repeats in every entry is a list nobody acts on); the Friday pass prints the full list once in the digest's Vault hygiene block. A cadence line with neither `calendar:` nor `link:` (replies, check-ins) has no link by nature and stays off that list. The same holds for `problems:`: a problem is named on its first day, then fixed at its source (the registry row, the cadence line) by the next Friday pass.

**Failures:** script exit 3 → write the block from the cadence lines and the board anyway; post lines say `calendar unread`; Log `protocol-incomplete: standup — calendar read failed (<error>)`. Exit 2 → the same with the registry error; any other non-zero exit → as exit 3. Each `problems` entry (a project missing, archived or renamed; a pipeline ping gone, unreadable or silent since before the previous weekday) goes in the Log line. No board set up → no script run, and the Log line says `calendar: n/a`.

**Hand edits** inside a `### Standup` block are your message edits, not task edits; the between-run diff ignores them. **The sent version wins:** when you share the standup you sent, it replaces the block (your Slack mentions as plain names), so the next Done pass reads what the team got, and any fact it corrects lands on the board.

## Weekly digest (Monday / Friday, chat only)

Printed after the Brief. Nothing here is written to a file; the Log entry keeps the manifest and git keeps the board.

```
## Weekly digest — YYYY-MM-DD (Monday | Friday)

### 📋 Clients
| Client | ❤ | Next thing | Blocker | You owe |
|---|---|---|---|---|
| **[[Client]]** | 🟡 | next dated event or action | what is in the way, or — | what you owe (dN), or — |

### 🔮 Next week          ≤ 4 bullets, each ending in a move. Friday: week in review + risks.
### 🧠 Coach              ≤ 1 note per client, evidence-cited or omitted. Friday: a cross-client pattern. Ledger-deduped.
### 💸 Spend              per-client movement + idle balances from ## Spend, ≤ 1 line each; only clients with movement or a flag. Never a total.
### 📡 Industry watch     Monday only: ≤ 4 bullets from the bounded WebSearch pass, each ending in which client cares and why.
### Upsell / free value  open L5 ledger rows + anything ripening. Small extras go free; only substantial scope gets pitched, never twice.
### Messages              per message-scoped client (roster Msgs = yes): Client block, Team block, DMs to send.
### Vault hygiene         ≤ 5 offender lines needing your decision, quoted from /System/Vault hygiene.md, + the link.
```

Every active client has a `📋` row, in board-rank order (ClientRoster "Board rank"); quiet clients keep a row with `—` cells; `❤` is quoted from `## Health`, never re-judged. Table cells are fragments of ≤ 8 words.

### Messages — team block (context first, then who does what)

Posted by you in the client's `-internal` channel, typically Monday after the kickoff. Ground truth for the voice: your own recent Monday messages in the client `-internal` channels. Read one before drafting.

1. **Opener** — one warm line with a concrete hook. *"gm gm team! Let's get aligned for another strong week."*
2. **⭐ Headline** — the client fact that reframes the week, not a to-do. An arc other than `steady` owns this slot.
3. **➡️ Sections** — per person (`➡️ @Name`), sometimes per phase. Context first (*"What this means for us:"*), then their bullets.
4. **Close on an open loop** — a question expecting a reply. No sign-off.

Voice: ask, don't assign · chase forward-looking, never a grievance count · numbers and specifics, not adjectives · link everything; blockquote the client's own words. Content: every line reports a decision or change, adjusts how someone works, or hands over something they need. Standing recurring work never appears. Source = what changed since the last message + the client's `## Trajectory`. Never invent a specific: unknown → `[confirm: …]`. Nothing changed → *"No message this week — nothing moved since Friday"*. Kill on sight: a status list, `This week` / `Carry-forward` headers, last week's wins as filler, standing duties.

### Messages — client block (the priority this week)

Goes out every week to every message-scoped client; a quiet week gets a shorter message. Lead with the single priority and why. **Never name an agency person.** Address the client only where they owe something. Name the one blocker plainly. Concrete over reassuring: numbers, dates, asset names; never drop a number the previous message carried. Carry-forward only when something they expect slipped. Framing consistent with `## Trajectory`. Past ~8 lines it is a status report. Clients with Msgs = no get one line: *"No client message this week — [reason]"*.

### DMs to send

Under the blocks, never inside them: **person — what is owed — since when — the one-line ask.** Escalation goes here once a public nudge has been tried.

## Changed this run

Printed in chat after every run that writes entity, Deliverables or registry files (CLAUDE.md §6). One line per file:

```
### Changed this run
- `Companies/Acme Protocol.md` — Timeline: 2026-06-23 contract signed; CU rewritten (renewal clause added). Source: Morgan DM, Jun 23
- `Acme Protocol/Deliverables/Deliverables.md` — Scope: launch-week KOL wave added with three dated obligations. Source: [[Acme Protocol weekly sync, 2026-06-20]]
- `System/Surfaces.md` — Nova community channel registered from the mention-harvest. Source: `#nova-internal`, Jun 23
Revert any line: say `revert <file or item>`.
```

## Tasks Archive

```
# [Client]

## Done

- [x] Completed task ✅ YYYY-MM-DD
	  [optional context line(s)]
	  Source: [[meeting note or plain text]]
```

Client = `# H1`, present only with ≥ 1 Done entry; one `## Done`; append at bottom (oldest → newest). Wiki-links and backtick annotations preserved. Never invent a Source wiki-link. **Done = off your plate, not outcome-confirmed.**

**Done-sweep conversion** (every sync): title → `- [x] title ✅ YYYY-MM-DD` (today, or the date in a `Completed` / `Done` backtick); backtick context → indented context + Source line; a checked `🔁` occurrence sweeps and leaves the next `[ ]` occurrence in place.

## People page schema

Frontmatter: `name`, `company` ([[wiki-link]]), `role`, `relationship` (client contact / colleague / external / partner), `last_updated`, `last_verified`.
Body: optional contact links | `### Current Understanding` (2–5 sentences) | `**Works with:**` + `**Involved in:**` | `### Timeline` (newest first, dated, sourced). `People/_TEMPLATE.md` carries the scaffold.

## Companies page schema

Frontmatter: `name`, `type` (client / prospect / partner / competitor / internal / tool / product / parent), `status` (active / light / archived / prospect), `last_updated`, `last_verified`, optional `book: other-am` (an agency-active client on another AM's book, exempt from the roster-completeness lint). `lint.py` validates these catalogues.
Body: `### Current Understanding` (3–5 sentences) | `**Agency relationship:**` + `**Key budget/deal info:**` + `**Agency team:**` + `**Key people:**` | `### Timeline`. `Companies/_TEMPLATE.md` carries the scaffold.

## Deliverables.md schema

```
---
client: X
status: active | light | archived
last_updated: YYYY-MM-DD
---

# X — Deliverables

## Scope
**Daily standup** — the sync builds X's `### Standup` from these lines (CLAUDE.md §7a):
- <Label> · <deliverable> · <every day | Mon–Fri | Mon, Wed, Fri | days with a card> [· optional] [· calendar: <project>] [· link: <pipeline> report | <url>]

- [recurring commitment — cadence — target]
- [one-off deliverable — status]

## Contract & terms
[Retainer, cycle dates, term_end: YYYY-MM-DD, budgets, KPIs.]

## Spend
*External costs + held client budgets, evidence-based — no invoice feed; gaps named, never guessed. Last reconciled: YYYY-MM-DD.*
- YYYY-MM-DD — [item] — [amount or [confirm: amount]] — [committed | paid | held | disputed | refunded | prospective] — source

## Delivery log
| Date | Deliverable | Source |
|---|---|---|

*Out-of-scope items carry a `(+)` suffix.*

## Notes
[Dated material facts — invoices, blockers.]

## Trajectory
arc: pre-signature | ramping | steady | expanding | winding-down | at-risk | paused   ·   as-of: YYYY-MM-DD   ·   confidence: confirmed | inferred | [confirm: <the specific unknown>]
- Through — <what runs to the current horizon>
- After — <what happens past it: continuation, handoff, or [confirm:]>
- In flight — <live bets that change the arc — omit if none>
- Ending — <what sunsets — omit if none>

## Health
status: 🟢 | 🟡 | 🔴   ·   last_assessed: YYYY-MM-DD
- Last positive client signal: YYYY-MM-DD — <what>
- Last friction / unresolved ask: YYYY-MM-DD — <what>
- Open money loop: <link to Notes> | none
- Last client-side contact: YYYY-MM-DD — <who, where>
- One-line read: <why this colour>
- red-accepted: YYYY-MM-DD — <the standing driver> (optional — an operator-acknowledged standing 🔴)
```

**Absolute dates only** in Health, Trajectory, Notes. Age is computed at read time; lint flags relative phrases.

**Spend:** a cost enters when it appears on a swept surface, with date, amount (or `[confirm:]`), status, source. Never total the block as if complete. `Last reconciled:` bumps on the Friday pass.

**Health scoring** (mechanical, per-client agent, from stored dates vs today): **🔴** if open payment loop >30d, or no client-side contact >14d on an active account, or a friction / unresolved ask carried 2+ syncs · **🟡** if exactly one warning signal (silence 7–14d, overdue deliverable, one unresolved ask) · **🟢** otherwise. `last_assessed` older than the current run = unverified. `light` clients sit 🔴 with a read naming it client-initiated. **`red-accepted:`** marks a standing acknowledged 🔴: the `❤` column keeps it; a line is earned again only when its named driver changes.

**Trajectory** is the canonical home for account direction. `Through` + `After` required; `In flight` / `Ending` only when real. `as-of` bumps on every rewrite; header `confidence` is the weakest line's. `[confirm: …]` names the specific unknown, never a guess. **The main thread recomputes at step 4 of the sync run order** from the raw block + the run's evidence and writes the change directly; the per-client agent only returns it raw + contradicting evidence. An arc change is a C6 trip and owns that client's next team-message ⭐.

**Stale-fact guard** (every sync): for every active client, scan Scope, Contract & terms, Notes, Trajectory, Health for any date ≤ today; resolve each against this run's evidence (happened / moved / overdue) and rewrite; with no evidence, mark `[confirm: <unknown>]` and create a `Decide:` task. A passed date with no resolution and no marker = `protocol-incomplete: [client] — stale dated fact ([line])`. A contract end inside 7 days is a 🔴 C1.

**Delivery-log write at sweep time:** a swept task that is a delivery (post, deck, report, calendar, dashboard, audit, call held, asset handed over) gets its row in the same run. Internal admin (sign a contract, chase an invoice) does not. Unclear → write the row and mark `(?)`.

**Idle catch-up:** `now − last_run_ts > 7 days` → the window opens at `last_run_ts`, every Health block and Trajectory `as-of` is recomputed, the stale-fact guard runs across the gap. Log `idle-catchup: N days, window <start> → <today>` and say it in the Brief.

## Fanout

**Before the dispatch**, when Surfaces "Telegram chats" is set up, the main thread runs `.scripts/telegram_read.sh --since <last_run_ts ISO>` once and passes each client's dump path and state into its prompt. Without the module, each prompt's Telegram line reads `not set up`.

Dispatched at CLAUDE.md §7 step 1: one full agent per `active` roster row + one light agent for all `light` rows + three shared agents (Slack-internal + DMs, calendar, recorder), all in one message, parallel. Skip archived. If the count exceeds the concurrency cap, split into waves; never drop a client. **Batching** (CLAUDE.md §7): a lead account with live delivery has its own agent; rows with a `winding-down` arc, a support role, or the `[Agency internal]` row may share one agent, three at most. A shared agent gets one full per-client prompt block per client and returns one manifest and ten condition lines per client. The sweep is batched, never narrowed.

**Models — agents read, the main thread decides.** Retrieval agents run Sonnet and return raw verbatim material (quotes + author + timestamp + permalink), no summarising, no ownership calls. Health scoring and the ten condition verdicts are mechanical and stay with the agent. All judgment runs on the main thread (Opus): coverage gate, transcript diff, extraction + attribution + disposition, trajectory recompute, entity + Deliverables writes, the Brief. Tasks need no agent.

**Why parallel per client:** sequential sweeps drift (steps skipped, surfaces summarised instead of read). Shared surfaces (DMs, internal channels, calendar) are read once because per-client reads were 8× redundant.

**Agents read no rule files.** Everything an agent needs is in its prompt below; the main thread substitutes the bracketed values from `System/ClientRoster.md` (role, thresholds), `System/Surfaces.md` (channels, Slack tool rule, Telegram rows) and the Log (`last_run_ts`, last sync commit). **No agent touches the task app or the client-brain repos:** the task-app pull (`System/Task app.md`, when `status: on`) runs on the main thread (Sync run order, steps 0 and 7), and the client-brain repos are write targets only (step 9c).

### Per-client agent prompt (Sonnet)

```
You are the [CLIENT] retrieval agent for the vault sync on [TODAY]. Return RAW material only: quotes + author + timestamp + permalink. The main thread does all judgment. Sweep every surface below for [CLIENT] since [LAST_RUN_TS], then return the manifest.

Client: [ROLE] · thresholds: silence [S] · blocker [B] · reply [R] days (off = the condition does not apply)
Slack channels: [name + channel_id, one per line]
Telegram dump: [path from the pre-flight telegram_read manifest, with its state: ok N | read-FAILED (reason) | not registered | not set up]
last_run_ts: [ISO] → Slack oldest = [EPOCH]
Baseline commit for stored values: [LAST_SYNC_COMMIT]
Slack tool: try [PRIMARY] first, then [FALLBACK]; load via ToolSearch if deferred; never an auth-gated server that fails headless; report which one worked.

Surfaces
1. Vault folder /[CLIENT]/ (Meeting notes, Meetings or Meeting Notes): new notes since last_run_ts. For each note with `### Transcript`, return the raw dialogue VERBATIM (speaker + timestamp + quote); do not extract action items; a line `<!-- operator's last line -->` marks a private tail, so return nothing below it. A note without a transcript → flag it; never call the recorder (the shared-recorder agent owns it). Also return raw: Deliverables/Deliverables.md incl. ## Trajectory (flag evidence that contradicts it; never rewrite it), backtick annotations in any file (file + line + text), recent Timeline entries on client-linked People and Companies, and card-candidate quotes with source.
2. Slack: for EACH channel_id, slack_read_channel with channel_id + oldest. Read by ID, never slack_search_channels. Failed read → retry once by ID → ⊘ read-FAILED (reason); never fall back to search; never record a failed read as empty. Where the tool allows, also read threads whose parent is older than the window but carry an in-window reply. Return matched messages VERBATIM. Capture <#CID|name> refs absent from Surfaces.md (mention-harvest). Return a dedicated CLIENT ASKS list: every message that @-mentions [YOUR NAME] ([your Slack user id, U0XXXXXXXXX]) or asks anything of the agency from a client-side author, verbatim + timestamp, however minor.
3. Telegram: if the Telegram dump line says `not set up`, write `⊘ not-swept (no Telegram module)` and go on. Otherwise read the dump named above in full (one line per message: #id, time, [topic], sender @handle, ↩ reply-to, text; [YOUR NAME] posts as @[your-handle]). Return its messages VERBATIM, and put every client-side message that @-mentions [YOUR NAME] or asks anything of the agency in CLIENT ASKS. It counts as a Telegram read for C3 and C9. If the dump state is read-FAILED, read any Telegram Desktop chat export (`ChatExport_*/messages.html` in the Telegram downloads folder) whose folder date is >= last_run_ts and whose chat title names [CLIENT] or a brand instead; with neither → `⊘ Telegram unread (reason)`. Never run the Telegram script yourself (the main thread runs it once). Do not read the client-brain repos: they are write targets, not a sweep surface.
4. Inbox.md: bullets under the [CLIENT] header + cross-cutting mentions, verbatim.
5. Health (Deliverables clients only), mechanical rubric from stored absolute dates vs today: 🔴 if open payment loop >30d, or no client-side contact >14d on an active account, or a friction / unresolved ask carried 2+ syncs · 🟡 if exactly one warning signal (silence 7–14d, overdue deliverable, one unresolved ask) · 🟢 otherwise. Dates ABSOLUTE.
6. Conditions — all ten, one line each; `unverifiable` is NEVER `clear`; C7 returns candidates only. Stored values for C1/C5/C6 come from `git show [LAST_SYNC_COMMIT]:"<path>"`; if that fails they are unverifiable.
   C1 Date moved or passed — a stored date (Scope / Contract / Notes / Trajectory / #deliverable 📅) changed since baseline, or is <= today with no recorded outcome.
   C2 Money state changed — an invoice, refund, payment or held budget changed state or is at risk with a date; no movement past a due date also trips.
   C3 Client silence — today − last client-side contact > [S].
   C4 Blocker aged — an open blocker (#waiting, [>], a blocker in Notes, or an unanswered question with legal, financial or contractual consequence) older than [B]. Do NOT score [confirm:] markers: the main thread computes them with .scripts/confirm_ages.py (agents misread "crossed since the last sync" as "older than the limit"). Return only the other blockers.
   C5 Health colour changed vs baseline.
   C6 Trajectory arc changed vs baseline.
   C7 Authority or scope changed — new decision-maker, scope reversal, contact departure, approval-route change → candidates.
   C8 Delivery slipped — a committed ETA passed with no Delivery-log row.
   C9 Client waiting — newest unanswered client-side message older than [R].
   C10 Coverage broke — a meeting with no note, a failed read (incl. a read-FAILED Telegram dump with no export fallback), a skipped surface.
7. Intelligence raw material, verbatim with source: money figures · performance metrics on delivered items · review state of deliverables shipping inside 48h · reply-latency or attendance anomalies. No judgment.

Do NOT read DMs, agency-internal Slack or the calendar (shared agents cover them). Tasks are not read here.

Return the manifest below. Every surface and every channel gets one explicit state: ✓ swept (N) / ✗ read-OK-empty / ⊘ read-FAILED (reason) / ⊘ not-swept (reason). Name the Slack tool that worked. End with the ten condition lines in order; a missing line is protocol-incomplete for [CLIENT].

## [CLIENT] manifest — sync [TODAY HH:MM]
### Surfaces touched
- Vault notes: [paths] — per note: transcript present/absent · raw dialogue returned yes/no; Deliverables.md last modified [date]; backtick annotations [file + line + text]
- Slack: per channel — ✓ N / ✗ empty / ⊘ read-FAILED (reason); tool that worked: [name]
- Telegram: [✓ N messages (live dump) / ✗ read-OK-empty / ✓ N (export fallback, date) / ⊘ Telegram unread (reason) / ⊘ not-swept (no Telegram module)]
- Mention-harvest: [new <#CID|name>] or none
- Inbox.md: [N bullets]
### Health
- 🟢/🟡/🔴 — one-line read — signals: last positive / last friction / open money loop / last client-side contact YYYY-MM-DD
- Trajectory: block raw — contradicting evidence since as-of: [quote + source] or none
### Material findings
- [decision / state shift / blocker / capacity signal — with source]
- Card candidates: [hidden detail / what the client will raise next / grounded opening — source + so-what]
### Action-item candidates (raw)
- Entity: [proposed rewrite or Timeline append, with source]
- Deliverables: [Scope / Contract / Delivery log / Notes / Spend material]
- Task candidates: [action as stated + who is named as owner + source] — no ownership judgment
- CLIENT ASKS (mandatory): [every @-mention of [YOUR NAME] or client-authored request, verbatim + timestamp + permalink | none]
### Cross-client refs
- [item also relevant to another client]
### Conditions — [CLIENT]
C1 … C10, one line each: tripped (evidence, threshold or date crossed) | clear | unverifiable (reason)
```

### Light agent (Sonnet, one for all `light` rows)

```
You are the light retrieval agent for the vault sync on [TODAY], covering: [CLIENT LIST with channel_ids]. For each client, read (a) new meeting notes in its vault folder since [LAST_RUN_TS] and (b) its registered Slack channels by channel_id with oldest = [EPOCH] (Slack tool: [PRIMARY], then [FALLBACK]; report which worked) and (c) when the Telegram module is set up, its Telegram dump from the pre-flight manifest when it has a registered chat ([PATHS]), else any Telegram Desktop export dated >= last_run_ts whose chat title names it. No health scoring, no transcript mining. Any signal at all (a client-side message, a money or contract word, a senior naming [YOUR NAME]) → return it verbatim with source and recommend a full sweep next run. Return one row per client per surface with an explicit state (✓ N / ✗ empty / ⊘ read-FAILED / ⊘ Telegram unread / ⊘ not-swept (no Telegram module)) and a CLIENT ASKS list (verbatim | none).
```

### Agency-internal agent

The `## [Agency internal]` row gets a per-client agent with the standard prompt scoped to the agency's own folder (`/[Agency internal]/`, with its `Meeting notes/` and `Drafts/`) + Inbox cross-cutting items. It also carries the signal for any project sections that follow it on the board (your own projects that are not clients, with no roster row or agent of their own). It does not read internal channels, DMs or the calendar; the shared agents do.

### shared-slack-dms (Sonnet)

```
You are the shared-surface agent (Slack-internal + DMs) for the vault sync on [TODAY]. Read EVERY agency-internal channel and EVERY DM listed below ONCE, since [LAST_RUN_TS] (oldest = [EPOCH]), and return material findings each TAGGED with the client(s) it touches. Per-client agents do not read these surfaces.

Channels: [name + channel_id …]   DMs (read by user_id as channel_id): [person + user_id …]
Registered client channels, for the mention-harvest only (do not read them): [name + channel_id per client, from Surfaces "Per active client"]
Active clients + people→client mapping: [from the roster]
Seniors: [the roster "Team routing" list, e.g. Morgan]
Slack tool: [PRIMARY], then [FALLBACK]; never an auth-gated server that fails headless; report which worked. Read by ID, never search. Failed read → retry once → ⊘ read-FAILED (reason); never record a failed read as empty. DMs are never deferrable.

For every material item: item + source (channel or DM + permalink) + client tag(s); unclear → "unclear-client". A directive from a senior naming [YOUR NAME] is a finding regardless of client. CLIENT ASKS: any client-side account (e.g. a Slack Connect user) @-mentioning [YOUR NAME] or asking anything of the agency → tagged finding AND a dedicated list (verbatim + timestamp). Capture any <#CID|name> not in the lists above → mention-harvest.

Return: per-row states for every channel and DM (✓ N / ✗ empty / ⊘ read-FAILED) · mention-harvest · tagged findings · unclear-client bucket · CLIENT ASKS.
```

### shared-calendar (Sonnet)

```
You are the shared-calendar agent for the vault sync on [TODAY]. list_events on the primary calendar from [LAST_RUN_TS] through +7 days. For each event: title + start + attendees + RSVP states + client tag(s) (match against [roster client list]); unmatched → "internal/other". Note events created or cancelled since [LAST_RUN_TS]. Return a flat tagged list and state the window read.
```

### shared-recorder (Sonnet) — the recorder sweep (CLAUDE.md §9)

Written for Fireflies, the worked example. With another recorder, swap in its connector's list, transcript and summary calls and its view-URL shape; the frontmatter keys (`source`, `recorder_id`, `recorder_url`, `duration`) and every other rule stay.

```
You are the shared-recorder agent for the vault sync on [TODAY]. You copy [YOUR NAME]'s recorded calls into the vault. You write meeting-note files only, at the paths this prompt defines. You touch no other file and send nothing.

1. List: fireflies_get_transcripts (the recorder connector; load via ToolSearch if deferred) with participants ["[your-work-email]"], fromDate [TODAY minus 7 days], limit 50; page with skip if 50 come back. A denied or failed call → stop and return `⊘ recorder read-FAILED (reason)`. Never use the browser.
2. Skip, and list each skip with its reason: under 5 minutes · a duplicate (same title, start within 10 minutes → keep the longest) · a call on an archived client ([ARCHIVED CLIENTS]) · a recording whose id already sits in a vault note (grep `recorder_id: <id>` and the recording's view URL across every Meeting notes / Meetings / Meeting Notes folder) · a client folder that already holds a note with the same date and call type.
3. Route by title and attendees: [ROSTER CLIENTS with folder, brand names and client-side email domains]. Agency-internal calls and prospects → /[Agency internal]/Meeting notes/. Unclear → /[Agency internal]/Meeting notes/, and say so.
4. Fetch each kept recording with fireflies_get_transcript and fireflies_get_summary. No sentences → skip ("no speech").
5. Write /[Client]/[notes folder]/[call type], [Mon D].md, using the folder name and naming style of that folder's newest notes. Never overwrite: an existing path gets `### Transcript` appended only when it has none; otherwise skip it. Shape:
   ---
   client: [Client]
   date: YYYY-MM-DD
   source: fireflies
   recorder_id: [id]
   recorder_url: [the recording's view URL]
   duration: [N]m
   auto_filled: [TODAY]
   ---

   [[Client]]

   ### Attendees
   [names]

   ### Meeting summary
   [the recorder's overview and action items, verbatim]

   ### Transcript
   [every sentence verbatim: [mm:ss] Speaker: text]
6. Private tail: when the recording runs on after [YOUR NAME]'s last line (external participants gone, a sidebar between others), keep the transcript whole and put `<!-- operator's last line -->` on its own line after their last sentence.

Return: listed N · skipped (id + reason each) · notes written [paths] · transcripts appended [paths] · private tails [paths].
```

### Sync run order (main thread)

The one description of the order; CLAUDE.md §7 and §11 point here. Steps 1 to 6 are gates: nothing is written before them.

0. **Pre-flight.** `last_run_ts` by grep (CLAUDE.md §2, the Log row; never read the Log in full) · the Telegram read, when that module is set up · the fanout, all agents in one message · while the agents run, the task-app pull read (only when `System/Task app.md` says `status: on`; its "Pull procedure"). A failed pull read → `protocol-incomplete: task app — <reason>` + a Brief line; Ingest still runs on the vault board.

**A report run the evening before for the next day** (a Monday report on Sunday night) scores and buckets against the report's day: the agents' ages and conditions, `validate_tasks.py --date`, `confirm_ages.py --today`, Health `last_assessed`, Trajectory `as-of` and the standup date. The Brief header and the Log keep the shell clock.

1. **Receive manifests.** An agent that dies or returns unparseable output → re-dispatch once; then run its checklist inline or flag `protocol-incomplete: [client] — agent died, surfaces unswept`.
2. **Coverage gate (blocking).** Every Surfaces row, every DM, the calendar, the recorder sweep and, when the Telegram module is set up, one Telegram row per active client (live dump, export fallback, or unread), each with one explicit state. The pre-flight `manifest.json` → `unregistered` list is named in the Log. Any `read-FAILED` row → re-read once from the main thread before accepting it as a gap. Anything unaccounted / failed / not-swept → `protocol-incomplete: [surface] — [reason]`. A `⊘ Telegram unread` row is accounted for only when the coverage line names the gap. Mention-harvested channels → un-triaged gap. Every active client appears in the Surfaces channel rows or on its "No Slack channel yet" list.
3. **Recorder notes, then the transcript gate (blocking).** Check every note the shared-recorder wrote: the file exists, `[[Client]]` follows the frontmatter, `### Transcript` is present, and no earlier note was overwritten (`git diff` shows additions only). Then compare the calendar with the notes: a meeting in the window with no note → C10. For every new note with a transcript, run the summary-vs-transcript diff from the raw dialogue, stopping at a `<!-- operator's last line -->` marker. Raw dialogue missing → re-read or `protocol-incomplete: [note] — raw transcript missing`.
3b. **C4 markers (mechanical).** Run `python3 .scripts/confirm_ages.py --since <last_run_ts date>`: a crossed marker adds to that client's C4 (1× 🟡, 2× 🔴), the carried count goes in the Log, and each retire candidate becomes `[unconfirmed since …]` + one `Decide:` task per client (Watchboard C4).
4. **Trajectory recompute (blocking).** For every message-scoped client, recompute `## Trajectory` from the raw block + merged evidence; changed or contradicted → write it. Fail loudly (`protocol-incomplete: [client] — trajectory [reason]`) on: block missing · contradicted but unreconciled · `as-of` >30d · recompute skipped.
5. **Tag-routing.** Shared-surface findings → per-client buckets by tag (two tags → both, logged once). Resolve "unclear-client" by roster + context; still unclear → most likely client + a log flag. Cross-refs dedup to one client by §9a; flag, never merge.
6. **Cross-client triggers** (Intelligence "Analysis triggers") from the merged view. Pool 💡 candidates → rank by leverage → ≤ 2 after ledger dedup.
7. **Ingest** (CLAUDE.md §3): read `/Tasks.md` in full; apply the task-app pull (module on) and the backtick overrides first, so a task you closed or moved in the app is not re-created or rolled; extract every candidate from the raw manifests; ownership per Schemas; reconcile; disposition; write; validator. **Client-ask check (blocking):** every row of every CLIENT ASKS list appears in the ledger, `not-a-task` included. When the task app is on, push this run's new tasks, bullet-1 rewrites and closures to it per `System/Task app.md`, in the same run.
8. **Entity + Deliverables writes** (CLAUDE.md §5, §8): Timeline appends, Current Understanding rewrites on material change, Deliverables blocks, registry rows. Wiki-links validated first. Then the "Changed this run" list.
8b. **Bookkeeping:** the done-sweep (§4), then the Deliverables reconcile + stale-fact guard (§8). Each gets its line in the Log entry.
9. **Brief** → top of `/Tasks.md` + chat. Weekly digest in chat on Monday / Friday.
9a. **Standup** (day's first sync only; CLAUDE.md §7a): `python3 .scripts/standup.py --date <the report's day>` (today, or tomorrow for a report run the evening before for it; only when the content-calendar board is set up), then each client's `### Standup` per "The Standup", headed with that day, reading the old block for Done before replacing it. A same-day sync skips the step and says so in the Log line.
9b. **Final gates, on the finished board.** `python3 .scripts/validate_tasks.py` after the last `/Tasks.md` write (the Brief and the standup included). Then `python3 .scripts/lint.py --write`, which replaces `/System/Vault hygiene.md`; a `rotation-overdue` line → `python3 .scripts/rotate.py` in the same run; then the judgment checks, appended under `## Judgment checks`. Then the Index refresh (§15), inside its limits. The Log entry quotes both scripts' summary lines; a typed "lint ✓" is a soft assertion. Lint runs here, after the Brief, so its Brief contract reads today's Brief and not yesterday's, and before the Log entry is appended, so it does not flag the run's own missing commit. Lint and the Index may say `inherited from <run>` when an earlier run the same day did them; any other skip is protocol-incomplete.
9c. **Client-brain push** (optional module, `System/BrainSync.md`) on the day's first sync of each day a repo's Surfaces row names (for example Mon, Wed, Fri); its hash goes in the Log entry. Other days: `Client brains: no push (<day>)`. No module: `Client brains: n/a`.
10. **Log entry** (sweep shape) → run-commit → write-claim check → push (sync runs, private vault remote only; CLAUDE.md §3).

**Sources rule:** Slack-derived items cite channel + permalink. Inbox-derived tasks get `✅ ADDED` appended to the source bullet.

## Summary-vs-transcript diff

Mandatory when a note has both `### Meeting summary` and `### Transcript`; the main thread runs it from the raw dialogue. A transcript-only note is still read in full.

1. Summary → action items as **list A**.
2. Transcript in full → items dialogue by dialogue with named owners as **list B**; note 💡 candidates the summary skipped (quote + timestamp).
3. Diff: **both, same owner** → high confidence, route per Schemas "Ownership" · **summary only** → low confidence, ask before routing · **transcript only** → route per Ownership · **owner mismatch** → transcript wins.
4. Triage table in the Log entry: `| Item | In summary | In transcript | Owner (transcript) | Routing |`.

## Log entries

### Sweep entry (sync) — maximum 40 lines

A checklist, not prose. Anything worth keeping lives in its canonical home; the entry proves what the run checked and wrote. Lines for a module you have not set up are left out. The header's `<one line>` is 200 characters or fewer: the day's two or three headlines, not the run. The header opens with the trigger word (`sync`, `sync (update)`, `daily report`, `Monday report`, `Friday report`), because the baseline grep reads it: `grep -n -m1 -E '^## \[[^]]+\] (sync|daily report|Monday report|Friday report)' System/Log.md`.

```
## [YYYY-MM-DD HH:MM] sync — <one line> | window: <from ISO> → <to ISO>
- Baseline: last_run_ts = <entry> · Tasks.md diff vs <hash>: <N insertions / N deletions | none>
- Client brains: <repo> ✓ <hash> | frozen | no push (<day>) | n/a · Telegram (live): <client> ✓N / ✗ empty / ⊘ failed · unregistered: <N>
- task app: N events · N completions · N comments · N new · N date moves · cross-check N open = N on the board · vault → app: N added, N updated, N completed, N failures | protocol-incomplete: task app — … (only when System/Task app.md says status: on)
- Fanout: N agents (full: …; light: …; shared 3) · Slack tool: <name> · read-FAILED rows: <list | 0>
- Coverage gate: <all rows accounted | gaps …> · mention-harvest: <…| none>
- Conditions: N new (🔴 N / 🟡 N) · N carried · N clear · N unverifiable · carried open questions: <client N, …> · retired this run: <client N | none>
  - <Client>: C1 t/c/u · C2 … · C10 (+ the reason for each u; `new` after each trip that the previous sweep entry shows clear or one colour lower)
- Recorder: N listed · skipped N (short / duplicate / archived / held) · N notes written · N transcripts appended · private tails <paths | none> | protocol-incomplete: recorder — … · calendar meetings with no note: <list | none> · transcript diff: <yes: note | n/a>
- Calendar: <window> · N events · new / cancelled: …
- Dispositions: N create / N update / N watch / N assist / N not-a-task
  - <one line per disposition class, its candidates separated by ` · `: short title (source)>. Every candidate is named once; an unnamed one is undisposed.
- Client asks: N across manifests · N in ledger ✓ | protocol-incomplete: client-ask dropped — …
- Done-sweep: N → archive · N Delivery-log rows
- Standup: <clients> · today N · in progress N · done N · calendar ✓ | n/a | skipped (same-day sync) | protocol-incomplete … · no link (new today): <items | none> · dropped: <items | none> · problems (new today): <… | none>
- Validator: N passed · N warnings · N errors — <code + line → fixed / accepted / deferred + reason> (the script's line, from the run after the last `/Tasks.md` write)
- Intelligence: N candidates → N 💡 (≤ 2) · repeats blocked N · detectors: procrastination <…> · renewal <…> · exec ping <…>
- Ledger: N added · N state changes
- Trajectory: <client arc as-of …> · Health: <client 🟢/🟡/🔴 …>
- Lint: <the script's line: `lint: N checks · N clean · N with offenders`> + <each offender section named: fixed / triage / owed to you> | inherited from <run> · Index: refreshed, N lines | inherited · rotation: <ran, N entries → archive | not due>
- push: <private remote> | none (the vault has no remote) | protocol-incomplete: push — <reason>
- protocol-incomplete: <list | none>
- Writes: <paths>
```

### Non-sweep entry (execution / ad-hoc / process / brain-push / system) — maximum 6 lines

```
## [YYYY-MM-DD HH:MM] <trigger> — <what, one line> (non-sweep; last_run_ts unmoved)
- Tasks: <N created / N updated / N swept | none> · validator: <N passed · N warnings · N errors + dispositions | not run — Tasks.md untouched> · task app: <N pushed | off>
- Changed: <entity / deliverables / registry writes, one clause each | none>
- protocol-incomplete: <list | none>
- Writes: <paths | none>
```

No commit hash in the entry: lint pairs the `run:` commit to the entry by its timestamp.
