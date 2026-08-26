# Templates

Reference shapes for Claude-authored outputs. Loaded on demand when a workflow trigger fires (per CLAUDE.md routing table). Do not paraphrase — these are the canonical formats Claude copies at runtime.

> **Template note.** Worked examples use the fictional cast: client **Acme Protocol** (your AM account), **Nova** (a PM account), **Sam** (leadership), **Alex** (your co-lead), **Dana** (Acme's client-side contact). Replace them with your own. Sections marked *(Team Brain — optional)* apply only if your team runs a shared client-brain repo; delete them otherwise.

## Daily.md trailing-window read (shared primitive)

Shared retrieval used by the **age counters** (written `N days` in metadata lines since 2026-08-23; `(dN)` in older entries), the previous entry's **`⚖️` answer harvest**, the `🧠 Coach` compounding check, and the §14 multi-report-pattern trigger. Define once; cite from each. **Never read the whole `/Daily.md`.**

1. Grep `/Daily.md` for `^## \d{4}-\d{2}-\d{2}` to get the offsets of each dated entry.
2. **Always read the most recent entry's `⚖️ Your call` block in full** (`⚖️ You decide` in entries before 2026-08-23) — your answers sit in the backtick sub-bullets there, and they are §10 overrides. Apply them before writing anything; never re-ask an answered binary.
3. Take the most recent entries inside the trailing window — **21 days** for coaching, **trailing 3 reports / 2 Fridays** for recurrence.
4. Within each entry, grep only the target header (`⚖️`, `💡`, `🧠`, `📋`, the four trip sections `Needs you today` / `What changed` / `Waiting on others` / `Gone quiet`; legacy `🎯` / `🔎` in old entries) and read that subsection (offset/limit around the grep hit). **Age counters come from the earliest entry carrying the thread** — a trip line on a weekday, or a `📋` row on a Monday/Friday. Count whole days from there.
5. Diff the prior-window content against today's draft to compute the delta — what compounded, what recurred, what changed. **A thread present in the window and unchanged does NOT get prose today** — it gets one line and its age counter (repeat-trip rule).

## Tasks.md skeleton

`/Tasks.md` is the **active** board (no external task app, no query board). One `## [Client]` section per account, each split into up to six `###` buckets (Overdue → Today → Tomorrow → This Week → Coming Up → Backlog). **Format rules are canonical in `System/Schemas.md` "Task format + tags"** (buckets, states incl. `[/]` mine and `[>]` waiting, ordering, priority/due/recurring, tags, sub-bullets; don't restate here). Done history → `Archive/Tasks Archive.md`. Below: the shape by example.

Example:

```
## Acme Protocol

### Today

- [ ] Confirm the signed contract covers the clipping spend ⏫ 📅 2026-06-24
    - Contract signed yesterday; the 15:00 sync never covered clipping. **Confirm before the next invoice.** Source: Sam DM, Jun 23
    - `chased Sam — he'll confirm tomorrow`
- [>] Get Dana's sign-off on the launch KOL list 📅 2026-06-24 #waiting
    - Sent Jun 22; **waiting on Dana** — gates the first KOL brief. Source: Acme weekly sync, Jun 20

### This Week

- [/] Draft the launch-week KOL brief 🔼 📅 2026-06-26
    - In progress; **waiting on the final creative from Design**. Source: Acme kickoff note

### Backlog

- [ ] Nudge Dana on the Nova scope ruling #waiting
    - waiting on Dana — advisory vs full management; owed since Jun 9
```

## Tasks Archive skeleton

`/Archive/Tasks Archive.md` is the **Done history** (done tasks leave `Tasks.md` on the sweep and land here).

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

Frontmatter: `name`, `type` (client / prospect / partner / internal / tool / product / parent), `status` (active / archived / prospect / standby / idle), `last_updated`, `last_verified`, optional `book: other-am` (an agency-active client on another AM's book — exempts it from the roster-completeness lint, e.g. a client you support without leading and which carries no row in your roster). `lint.py` validates these catalogues.

Body: `### Current Understanding` (3–5 sentences: what they do, the agency's relationship, engagement state, key dynamics) | `**Agency relationship:**` + `**Key budget/deal info:**` + `**Agency team:**` + `**Key people:**` lines | `### Timeline`.

## Report voice (how to write)

*The core rule for every report. Apply it BEFORE the kill list. You read these — Claude writes like a sharp colleague talking to you, not a document and not a status feed.*

**Format (rewritten 2026-08-23 — human-first sections; the engines are unchanged).**
- **Trips** → **prose**, grouped by what they mean to you (`Needs you today` / `What changed` / `Waiting on others` / `Gone quiet`), and they are the only prose in a daily. Every trip follows the item anatomy below.
- **Do this first** → exactly one: the day's top trip, promoted whole to the top of the entry. It never repeats below.
- `⚖️ Your call` → **one line per binary**, each with a backtick sub-bullet for your answer.
- **Your day** → a vertical timeline, one dated line per event. No commentary.
- `📋 Clients` (Monday/Friday only) → **a table**, never prose. Fragments in cells, ≤8 words.
- `🔮 Next week` / `🧠 Coach` (Monday/Friday only) → compact bullets with `→` markers.

**Above-the-fold contract.** The header, the lede, **Do this first** and `Needs you today` must fit one screen and stand alone. If you read nothing else, you still have everything that needs you today. Everything below is support.

**Write it in Simplified Technical English (ASD-STE100) — this replaces the word budgets, retired 2026-08-14.** A word cap is a proxy; it caps length without improving a single sentence, and it forced real evidence out of two consecutive entries. The style rules below control what the cap was trying to control, and they control it directly:

- **One idea per sentence.** A sentence needing two commas to stand up is two sentences.
- **20 words maximum** for a descriptive sentence, **25** for an instruction.
- **Active voice.** Present tense wherever it fits.
- **One instruction per sentence.** Never join two actions with "and".
- **One word, one meaning** — pick the plain common word and keep using it. *use* not *utilize*, *about* not *regarding*, *start* not *kick off*, *finish* not *finalize*.
- **No noun cluster longer than three words.** "client renewal scope document" is the ceiling.

**Quoted material is exempt** — a client's words go in verbatim, em-dashes and all. So do file contents and anything written in someone else's voice.

**Length now falls out of the rules rather than being imposed on top of them.** A day where nine clients trip is longer than a quiet day, and that is correct. What is never acceptable is a long sentence, a passive one, or two ideas welded together.

**Item anatomy — every trip is four parts, in order (2026-08-23):**
1. **The headline** — `🔴/🟡 **[Client] — [what happened, ≤10 words]**`. Result-framed, never a restated task title. The only fully bold line.
2. **The metadata line** — italic, small: the age in plain words, then the source. *16 days · #acme-internal, Aug 18*. This is where `(dN)` used to live.
3. **The evidence** — 1–3 short sentences. A quote with a date, or the two stored facts that disagree. At most **one** bold phrase. This is what makes a trip checkable rather than an assertion.
4. **The action** — `→ **[the concrete first step]**`: who to message, which file, what to send. If it is blocked, name the *real* blocker and the step that unsticks it.

Telling you *what* without *how* or *what's in the way* is the failure. Unblock, don't narrate. **The decision a trip forces goes in `⚖️ Your call`, not inside the trip** — that is what makes answers collectable.

**Machine codes never reach the body (2026-08-23).** Ages are words: "16 days" in the metadata line, *(open N days)* on a binary; compact `dN` survives only in weekly table cells. Condition ids (`C1`–`C10`), `red-accepted:`, `protocol-incomplete` and `[confirm: …]` scaffolding belong to the run's `/System/Log.md` entry — in the report, a `[confirm:]` becomes a plain question or a `⚖️` binary. The report is for you; the log is for the machine.

**Sentence and layout rules (readability — must-follow).**
- One idea per sentence. Keep sentences short. A sentence that needs two commas to hold itself together is two sentences.
- No walls of text. A long block tires the eye before reading even starts — break it up. Aim for 1–2 sentences per chunk.
- Each move beat sits on its own line. `Why now:` and `Do this:` each start a new line. White space is a feature, not wasted space.
- Table cells are fragments, not sentences. No cell runs past ~8 words; if it needs a sentence, it belongs in a trip instead.
- Active voice, second person ("you"), present tense.
- **Dates: never bare `M/D` (`6/12`)** — it doesn't read as a date at a glance. Within the last week → weekday + spelled month: `last Fri, Jun 12` (past) / `Tue, Jun 16` (ahead). Older than a week → spelled month: `Jun 1`, `May 25`. (ISO headers + `📅`/`Deadline: YYYY-MM-DD` task dates are exempt — prose only.)

**Plain language — write for a busy person, not for a model. (A recurring sore spot — take it seriously.)**
- Say it the way you'd say it out loud to a colleague. If a line sounds like documentation, rewrite it.
- Pick the short common word: *use* not *utilize*, *about* not *regarding*, *so* not *thereby*, *start* not *kick off*, *finish* not *finalize*.
- Name the thing directly. "Send Dana the launch details" beats "facilitate alignment on launch parameters."
- Cut hedging scaffolding ("it's worth noting that", "in order to", "as such"). Delete it and the sentence still stands.

**Boldface (tightened 2026-08-23 — steer the eye, then get out of the way).** Bold exactly two lines per item, nothing else:
1. the headline that opens each trip, each `⚖️` binary, and each `💡` card's client + lens;
2. the `→` action that closes it.

Inside the evidence, at most **one** bold phrase — the fact that decides it. The metadata line is always italic, never bold. The client name in each Monday/Friday table row stays bold. Entries once drifted to 6–8 bolds per trip and stopped being scannable; when everything is bold, nothing is.

**AI-tells — cut these** (canonical reference: Wikipedia "Signs of AI writing"; re-read a draft against it if unsure):
- **Em-dashes:** ≤1 per bullet. Prefer a comma, a period, or a colon.
- **Antithesis / negative parallelism:** no "isn't X, it's Y"; no "executes a plan instead of discovering one". State the positive thing plainly.
- **Rule of three:** don't force ideas into triplets to sound complete.
- **Copula avoidance:** use *is / are / has* — not "serves as", "stands as", "marks", "represents".
- **AI vocab:** no *leverage* (as verb), *underscore*, *pivotal*, *intricate*, abstract *landscape*, *testament*, *vibrant*, *crucial*, *delve*.
- **Fake-depth "-ing" tails:** no "…, highlighting the broader shift" clauses.

When a draft is done, reread it once as the reader: would a smart, busy person say this out loud to a colleague? If it reads like a report, rewrite it.

## Daily section skeleton   (exception brief — replaced the client-table brief 2026-08-14)

*Why it changed: the client-table brief lasted one entry. The table repeated the task board — **8 of its 11 rows shared 75–100% of their content words with open tasks in `/Tasks.md`** — and `/Daily.md` had collected **zero edits from its reader in six weeks**, including every `⚖️` answer slot the format existed to fill. The kill list was already 21 items long and item 1 already said "add a layer above the task board", so the fix was structural: **delete the state section.** A brief that reports state competes with the board; a brief that reports only exceptions cannot.*

**The report is two engines** (second engine added 2026-08-14 — the operator's brief: *100% focus on intelligence, not just a different place to list tasks*): **alarms** from `System/Watchboard.md` (ten conditions, per-client thresholds — what tripped) and **intelligence** from `System/Intelligence.md` (fourteen lenses → 💡 cards — the judgment the board cannot give you). This section answers *how to write both*. Load all three files on any report trigger, plus `System/Advice ledger.md` for card dedup.

**No word budget** (retired 2026-08-14). Length is governed by the Simplified Technical English rules in "Report voice" — short sentences, active voice, one idea each. **Counts still apply where they are structural, not stylistic: max 4 💡 cards**, each carrying its ledger id `*(#N)*`.

```
## YYYY-MM-DD — Daily · N of M quiet

*[The lede: 2–3 sentences in a human voice — what kind of day this is, and what
changed underneath you. Bold the one phrase that matters most.]*

**Do this first: [the one action].**
*[N days] · [source]*
[The top trip, promoted whole: evidence in 1–3 short sentences.]

### Needs you today

🔴 **[Client] — [headline, ≤10 words]**
*[N days] · [source: person or channel, date]*
[Evidence: 1–3 short sentences, at most one bold phrase.]
→ **[The first action.]**

### What changed

🟡 **[Client] — [what moved without you]**
*[metadata]*
[What happened, who did it, what it means.]
→ **[Action — or "know it, nothing to do".]**

### Waiting on others

🟡 **[Client] — [who owes what]**
*[N days] · [where the ask sits]*
[When the ask went out and what it gates.]
→ **[The nudge, or the date it escalates.]**

### Gone quiet

🟡 **[Client] — [the thread that stopped]**
*[N days silent] · [last movement]*
[What it was and the last signal.]
→ **[Push or drop.]**

### Your day

- `09:30` [today's event]
- `13:00` [today's event]
- `Sat` [dated item inside 7 days]
- `Mon` [dated item]
- *Further out:* [only what matters — an invoice date, a term end]

### 💡 Worth knowing

💡 **[[Client]] · lens-tag** — the observation, evidence-anchored → the move. *(#N)*

### ⚖️ Your call

- **[Client] — [the binary]?** *(open N days)*
    - `` ← your answer goes inside these backticks

*Checked N of M clients, X of Y conditions. Z unverifiable ([clients] — detail in the log). Ledger: N offered, N repeats blocked.*
```

**A quiet day is the common case and it looks like this** (fictional example):

```
## 2026-08-19 — Daily · 5 of 6 quiet

*A quiet book. One access blocker aged past its limit, and one idea worth
lifting before the launch.*

**Do this first: escalate the Acme blog access to Dana.**
*8 days · limit is 5 · third ask*
The launch PR articles are written and waiting behind it.

### Your day

- `Tue` Acme marketing sync
- `Thu` Nova weekly

### 💡 Worth knowing

💡 **[[Acme Protocol]] · idea** — Nova just ran the launch-week → points-relaunch playbook Acme's launch needs; road-tested, doc in the Team Brain → lift it. *(#1)*

*Checked 6 of 6 clients, 59 of 60 conditions. 1 unverifiable (Acme Telegram — detail in the log). Ledger: 1 offered.*
```

Under eighty words. That is a correct, complete report — one thing to do, one thing worth knowing, and proof the silence is real. **A day with no card worth writing has no card section**; cards are earned, never filled. A day where only one thing trips has a **Do this first** and no trip sections at all.

### Section rules

- **Header line** — `## YYYY-MM-DD — Daily · N of M quiet`. The ISO date is load-bearing (pre-flight grep + rotation) — never reformat it. The quiet count says how much of the book needs you today, before you read a word. `M` = active clients tested.
- **Lede** — mandatory, italic, 2–3 sentences, human voice. What kind of day this is and what changed underneath you. Not a table of contents, and never a restated headline.
- **Do this first** — exactly one: the day's top trip, promoted whole (the headline written as the action, then metadata, then evidence). **It does not repeat below.** Omitted only when nothing trips.
- **The four trip sections** — every remaining trip lands in exactly one, placed by what it means to you:
    - `Needs you today` — the next move is yours, today.
    - `What changed` — moved without you: others acted, news landed, good or bad.
    - `Waiting on others` — your ask is out; someone owes you.
    - `Gone quiet` — no movement, aging; push-or-drop candidates.
  Empty sections are omitted. Inside a section: 🔴 before 🟡, then by stakes, never by client order. The dot marks urgency; the section says what kind of thing it is. A trip with no concrete action is not a trip; either name the action or mark it unverifiable.
- **Flood days** — more than six trips: every 🔴 keeps the full anatomy; a 🟡 may compress to two lines (headline with the age inline, action at the end). **Never drop a trip.** A day when everything trips is a long entry, and that is the correct output.
- **Repeat trips** — a condition that trips again on an **unchanged** fact gets its headline, metadata and one line, never the full anatomy again. Only a *change* earns full prose. This replaces the old no-repeat rule: the same discipline, now enforced by the condition rather than by judgement.
- **Your day** — a vertical timeline, one dated line per event: today's events with times first, then dated items across the next 7 days, then at most a couple of *Further out* rows when a date matters (an invoice, a term end). Replaces the `·`-chained `Fires next` line (retired 2026-08-23). This is the projection layer and the part `/Tasks.md` cannot give you. Omit only when nothing is dated.
- **⚖️ Your call** — max 3, only when a decision is live. Age written as *(open N days)*. Escalates by age on its own per the Watchboard: 🟡 at 7 days, 🔴 at 14, tripping in its own right at 21. Never nag in prose — the severity carries it. Answers may arrive in chat instead of the backtick; harvest either.
- **💡 Worth knowing** — max 4 cards, each ≤60 words, spec + the fourteen lenses → `System/Intelligence.md`. The judgment layer: what no condition could catch — ideas worth stealing, coaching, unblock routes, upsell-or-free-value calls, spend flags, exec pings, procrastination call-outs. **Every card is deduped against `System/Advice ledger.md` before writing and carries its row id `*(#N)*`.** A card never restates a trip. Silent when nothing real fired — **cards are earned, never filled.**
- **Coverage footer** — mandatory, italic, last line, one readable sentence set: the counts, the unverifiable count with client names, the ledger counts. **The full per-condition unverifiable detail is a required part of the run's `/System/Log.md` entry** — the guarantee is unchanged; its bulk lives with the machine. Without the footer, a quiet report reads the same as a broken run. **A saved entry with no footer is `protocol-incomplete`.**

### No state section — the point of the shape

There is **no `📋 Clients` table on a weekday**, and no per-client prose for a client that did not trip. Silence is the report. If you want full state you open `/Tasks.md`, the client's `Deliverables.md`, or (if your team runs one) the Team Brain's `clients/index.md` — surfaces that already hold it, all better sourced than a copy in the brief.

### What folded into what

*The 2026-08-14 mapping — its "Now" column describes the 2026-08-14 shape; the 2026-08-23 table below carries those names forward:*

| Old section | Now |
|---|---|
| `📋 Clients` table (daily) | **deleted on weekdays**; survives on Monday/Friday only |
| `Read` capacity line | the header's quiet count, plus `Fires next` |
| `🎯 Moves` | the `→` action inside each trip; the top 🔴 *is* the first move |
| `🧭 Where each client stands` | deleted — it was the table's ancestor and the same duplication |
| `🩺 Client health` | condition **C5**; only a *change* surfaces |
| `🔁 Stuck patterns` | age counters + the `⚖️` escalation ladder |
| `🔎 Signals` | **replaced by 💡 Intelligence cards** (2026-08-14) — same evidence bar, fourteen named lenses, ledger-deduped, max 4 |
| `🔮` / `🧠` | Monday/Friday only (below) |

**2026-08-23 — same engines, human presentation.** The operator's feedback: the brief read *like it was designed for an AI to read, not a person.* Nothing changed in what is computed — only in how it reads:

| 2026-08-14 shape | Now |
|---|---|
| flat 🔴/🟡 stream | four meaning sections (`Needs you today` / `What changed` / `Waiting on others` / `Gone quiet`); the dots survive as urgency markers inside them |
| top 🔴 implicitly first | **Do this first** — promoted whole, never repeated below |
| no codified lede | mandatory italic lede, 2–3 sentences, human voice |
| `Fires next` `·`-chain | **Your day** vertical timeline |
| `### 💡 Intelligence` | `### 💡 Worth knowing` (card rules unchanged) |
| `### ⚖️ You decide` | `### ⚖️ Your call` (backtick harvest unchanged) |
| `(dN)` in the body | "N days" in the italic metadata line; compact `dN` survives only in weekly table cells |
| `C1`–`C10`, `red-accepted:`, `[confirm:]` scaffolding in the body | the run's Log entry; the report carries the plain-language question instead |
| machine footer listing every unverifiable condition | one readable footer line; full per-condition detail required in the Log entry |

## Weekly sections (Monday/Friday only)

The daily shape, plus the sections below. **No word cap** — the Simplified Technical English rules in "Report voice" govern length. A weekly runs longer than a daily because it carries more; each sentence still obeys the same limits. **Weekly items follow the same item anatomy as the daily** (headline · metadata · evidence · action) — the 2026-08-23 redesign applies to both.

### 📋 Clients

**Once a week, not five times.** A full-state scan earns its place on the day you plan the week — it is the frame that lets you spot a change by shape, which is exactly what a weekday exception brief cannot do.

| Client | ❤ | Next thing | Blocker | You owe |
|---|---|---|---|---|
| **[[Client]]** | 🟡 | next dated event or action | what's in the way, or `—` | what you owe `(dN)`, or `—` |

One row per active client, same columns, same order (ClientRoster board rank). Quiet clients keep a row with `—` cells. Cells are fragments, ≤8 words, never sentences. `❤` is quoted from the client's `Deliverables.md ## Health`, never re-judged here.

### 🔮 Next week
- ≤4 bullets: what fires, what converges, what to pre-load. Each ends in a move.

### 🧠 Coach — per client where needed (expanded 2026-08-14)
Up to **one coaching note per client**: account-handling improvements, delivery-quality reinforcement, anticipating the client, catching a ball before it drops, a teammate blocked on one of your accounts. **Evidence-cited and non-obvious, or that client is omitted** — most clients most weeks say nothing here, and a full column of notes is a red flag on the coach, not the coached. Ledger-deduped like cards.

### 💸 Spend
*(named `💸 Spend review` before 2026-08-23)* Per-client movement + idle balances from the `## Spend` blocks — **≤1 line each, only clients with movement or a flag.** Never a total pretending the picture is complete.

### 📡 Industry watch (Monday only)
*(named `📡 Industry digest` before 2026-08-23 — renamed to match its `System/Intelligence.md` spec section)*
The bounded WebSearch pass (`System/Intelligence.md` "Industry watch"): **≤4 bullets** on platform/algo/market changes, **each ending in which client cares and why.** Nothing generic survives. Urgent mid-week changes go to a daily card instead — this section is the cadence, not the only door.

### Upsell / free-value review
Open L5 ledger rows + anything ripening. **This is where upsells are considered, so the daily never becomes a sales feed.** Default framing: small extras go free as delivered value; only substantial scope gets pitched — and never twice.

**Monday/Friday also carry, below the body:** the per-client **Messages** blocks (Client + Team → "Monday/Friday message blocks") and a `## Vault hygiene` **decisions-only digest** (≤5 offender lines quoted from `/System/Vault hygiene.md`, plus a link to it).

**Friday adds the Watchboard tuning pass** — see `System/Watchboard.md` "Friday tuning". Count trips per condition, fix any condition that fired every day on the same client, name any condition that has not fired in three weeks, bump `last_tuned`.

## Update mini-shape (same-day re-runs)

Used for `### 🕒 Update — HH:MM` same-day appends (CLAUDE.md §7 same-day re-runs). **Deltas only — never a re-run of the full shape.**

```
### 🕒 Update — HH:MM

🔴/🟡 **[Client] — [what tripped since the morning run]**
*[metadata]*
[Evidence.]
→ **[Action.]**

**New on your day:** [any new dated event inside 7 days]

*Re-checked N of M clients · [what changed in coverage, or `no change`]*
```

**Only conditions that newly tripped, or trips whose severity moved.** A trip already written this morning does not reappear because it is still true — it reappears only if it got worse. Re-running the whole shape is the failure this mini-shape exists to prevent.

Skip the append entirely when nothing material moved — that is a correct result. **Log it as `update: skipped — no material change`, never as nothing.** (This path once went silent for weeks and no one could tell whether it was skipped or forgotten; the log line is the difference.)

## Pre-call brief (`prep [client]`)

Chat-only. No file write, no proposal blocks (mirror `help me refocus`). No client arg = brief every client with a meeting in the next 24–48h.

**Reads (single-client, no fanout):** Calendar next 24–48h filtered to the client → its `Deliverables/Deliverables.md` (open Scope, Notes/payment loops, last Delivery, `## Health`) → its People/Companies entity pages (Current Understanding + recent Timeline) → recent meeting notes in `/[Client]/Meeting notes/` or `/Meetings/` → open tasks in `/Tasks.md` (the client's `## H2` section) → relevant `/System/Index.md` lines → that client's `Competitive landscape.md` if a market angle is live.

**Output (chat-only):**
- **Likely asks** — what they'll probably raise (from open loops they own + last meeting's unresolved items).
- **Proactively raise** — what to put on the table before they do.
- **Open loops they own** — named contact + what they owe + since when.
- **Get ahead of** — the single pre-emptive move.

## Market watch briefing (`market watch [client]`)

Chat-only briefing. **Manual-only — runs exclusively on your explicit ask; reports never nudge it, lint never flags its registry stale.** Reads `System/CompetitiveWatch.md` for the client's competitor set + sector keywords + `## Seen` cache. WebSearch each, recency-filtered since the last watch; WebFetch promising hits; dedup against `## Seen`.

**Output — grouped per client:**
- **Move** — what a competitor / the sector did (source + date).
- **So what for [client]** — why it matters to this specific client.
- **Client-facing line** — the message to send the client before they see it.

After running: append surfaced URLs to that client's `## Seen` cache (with date). Material competitor moves → route to the next report (`🧠` strategic implications / `🔮` time-sensitive) + propose a `/Companies/[Competitor].md` Timeline append (notability-gated) via Entity Updates + optionally a "flag X to [client]" task Add to `/Tasks.md`. **Per-client depth lives in `/[Client]/Competitive landscape.md` — the briefing is the delta; the landscape file is the canonical analysis.**

## Pre-report manifest

Each line populated by the run; appended to `/System/Log.md` as this run's scope record.

```
[ ] /Tasks.md read IN FULL — every `## [Client]` section, every bucket, every sub-bullet. Open: N `[ ]` + N `[/]` + N `[>]`. Diffed against the last run-commit (`git diff -- Tasks.md`, path-scoped, never bare): changes = [reopened [x]→[ ] / re-dated / re-bucketed / re-tagged / `[>]` marks / added / removed, or "none"]
[ ] /Tasks.md re-bucketed (Overdue / Today / Tomorrow / This Week / Coming Up / Backlog) + re-sorted by hand (due then priority; `[/]` never to Backlog) — manual, no query engine
[ ] /Tasks.md validator (`python3 .scripts/validate_tasks.py`) — N passed · N warnings · N errors; warning dispositions: [code + line → fixed / accepted / deferred + reason]; any error or missing result = protocol-incomplete
[ ] Ingest dispositions: N create / N update / N watch / N assist / N not-a-task (full ledger in this entry; any candidate with NO disposition = protocol-incomplete)
[ ] Done-sweep (new daily/Monday/Friday only — none on refocus / Update re-runs): N `[x]` moved /Tasks.md → /Archive/Tasks Archive.md
[ ] end-of-run git commit made (`run: <trigger> YYYY-MM-DD HH:MM`; local only, never push) — the next run's diff baseline (replaces any hand-written task-snapshot)
[ ] Writes: [every path this run wrote, listed — or `none`] · commit: `<hash>` — verified both ways against `git show --stat --name-only <hash>` (§11 write-claim check)
[ ] Team Brain pulled (step 0 — only if your team runs one) — `git -C [path-to-shared-brain] pull --rebase` → [✓ <hash>, newest commit <date> | protocol-incomplete: reason]
[ ] Team Brain swept per active client — [client — telegram ✓N/✗/⊘pull-off · slack ✓N/✗/⊘ · meetings ✓N/✗/⊘] for every row; named Telegram gaps: [list or "none"]
[ ] Brain `clients/index.md` read by the main thread — [✓ | protocol-incomplete]
[ ] Watchboard conditions evaluated — `System/Watchboard.md` C1–C10 × every active client: N tripped (🔴 N / 🟡 N) · N clear · N unverifiable [name each + reason]. **An unverifiable condition is never counted as clear.**
[ ] Coverage footer computed and written as the entry's last line — [the footer text | protocol-incomplete: entry saved without one]
[ ] Watchboard threshold rows exist for every `active` client — [✓ | missing: list]
[ ] Intelligence pass run (`System/Intelligence.md`) — N candidate cards from the 14 lenses → N written (≤4) after ledger dedup [N repeats-blocked]; detectors: procrastination [worst offender or none] · renewal runway [clients ≤60d: list] · exec-ping [fired/none]
[ ] `System/Advice ledger.md` updated — N rows added, N state changes (taken/declined/expired) harvested from backticks + chat
[ ] Note auto-fill (§9) — Brain transcripts with no vault note: [N found → N notes written (paths) | none]
[ ] /Inbox.md read — state: empty | N items
[ ] Meeting notes scanned since last_run_ts — files: [list of paths]
[ ] Slack client channels swept per-client since last_run_ts — **read by channel_id from `System/Surfaces.md`** (slack_read_channel with channel_id=<ID> + oldest=<epoch(last_run_ts)>, **via the tool named in `System/Surfaces.md` — `[your-slack-mcp-server]`'s `slack_read_channel`; never a second, auth-gated Slack server**). NOT slack_search_channels (its index misses private channels). Every client-channel row accounted for with one state — never silent:
  - per channel: `✓ N msgs` / `✗ read-OK-empty` / `⊘ read-FAILED (reason)` / `⊘ not-swept (reason)` — read-FAILED ≠ empty
  - mention-harvest: any `<#CID|name>` referenced in read channels but absent from Surfaces.md → [list for triage]
[ ] Client asks — every manifest's "Client asks" list reconciled against the disposition ledger (each row present, `not-a-task` included) — [✓ N reconciled | protocol-incomplete: client-ask dropped — [client] [timestamp]]
[ ] Slack agency-internal + DMs swept ONCE by `shared-slack-dms` (DMs **NOT deferrable** — a contract-status change once arrived only via DM and was caught only because the operator had separately marked the task done) — per-row state from the shared manifest
[ ] Google Calendar swept ONCE by `shared-calendar` (last_run_ts → +7 days; list_events on primary calendar) — events tagged by client: [list of title + start time + attendees + client tag]
```

## Monday/Friday message blocks

Per active client, a `#### ClientName` subsection with two copy-pasteable fenced blocks: **Client** first, **Team** second. Both are Slack/Telegram-ready — no wiki-links, no markdown headers inside the fence.

**The two blocks are written differently. They are not one message re-addressed** (rewritten 2026-07-27 from the operator's own best Monday message — the reference implementation; the old `This week / Carry-forward / Need from your side` scaffolding is **retired**).

### Team block — context first, then who does what

**Ground it in your own corpus.** Before drafting, read your last five real Monday messages in the client `-internal` channels — they are the ground truth for your voice; this section is the summary of what such a corpus shows.

**Where these are posted:** the client's own `-internal` channel (see `System/Surfaces.md`), typically **Monday late morning**, right after your internal kickoff. One message per client channel, not a digest.

**The job is translation, not reporting.** You take what the client decided and tell each person what it changes for them. Shape:

1. **Opener — one line, warm, with a concrete hook.** Example openers: *"hey team! We had a banger of a launch-week sprint for them with up to 15 posts on busy days and ~$50K deployed on KOLs 🔥"* · *"gm gm team! Let's get aligned for another strong week."* · *"Hey team! Catching up on the client here so we're on track with the deliverables."* Lowercase and "gm gm" / "hey hey" are in range. **Numbers in the opener when there are any.**
2. **⭐ The headline — the strategic shift or the client fact that reframes the week.** This is **not** a to-do. Examples: *"With the launch behind us, we need to focus on building the brand even more… we shift the focus from just content, to actually giving them direction"* · *"With the partner program live, they're getting qualified leads directly from the partner with a few projects already lined up."* Note the second is **pure client context** with no agency action in it. Omit the ⭐ entirely when the message is a delivery catch-up. **Trajectory rule (2026-07-27): any `Deliverables.md ## Trajectory` arc other than `steady` owns this slot** — the account's direction (a wind-down *plus what continues after it*, an expansion, an at-risk turn) IS the client fact that reframes the week; the week's deltas follow it. The delivery-catch-up omission applies only when the arc is `steady`.
3. **➡️ Sections.** The arrow marks a section, and a section is **usually a person** (`➡️ @Name`, or `➡️ @Name @Name` for a pair) but can be a **phase** (`➡️ Last week` / `➡️ For this week`) or a **workstream** (`BD Dashboard`, `SEO`, `Accesses needed`) when the work splits that way rather than by person. Inside a person's section: **context first**, then their bullets — *"What does that mean for us:"* / *"My current thinking:"*.
4. **Close on an open loop.** A question that expects a reply. No sign-off, ever.

**Voice rules a real corpus shows — these are the ones that make it sound like a person, not a bot:**

- **Ask, don't assign.** Almost never an order. *"Could we have some ETAs on the build by tomorrow?"* · *"can we have the overview of the build that we want to do for them"* · *"can we prepare a list with all the KOLs with a regional audience?"* · *"any alignment needed there on my end or will you do so on your time?"* Write requests as questions.
- **Chasing in-channel is fine — nagging is not.** Chase publicly (*"would be good to have some timelines and ETAs early this week"*), always forward-looking and never with a grievance count. **Never write "this is the fourth week I'm carrying this" or reference an ignored ping.** If it genuinely needs escalation, that goes to a DM (see the DMs list below).
- **Invite ideas.** *"if you have any ideas, feel free to share"* · *"if you have any ideas for growth there, let's do it."* Treat the team as contributors, not executors.
- **Give the reasoning, especially on tone and direction.** *"On the tone, let's go more aggressive, more confident, focused on the outcome of the projects… rather than a more passive tone."*
- **Manage resources explicitly.** *"we can activate [designer] for some posts/templates but let's not overdo their activation."*
- **Explain client-side politics when it affects how the team reads a change.** *"[new contact] is of the same overall group that [old contact] is. So them swapping around doesn't mean [old contact] is out or a new management overall."*
- **Numbers and specifics, not adjectives.** *"at least 3 clips (one from the founder podcast and 2 from the X space)"* · *"not even at 1K right now"* · *"$3–5k, 3 posts each"*.
- **Link everything** — docs, boards, the actual X/LinkedIn profiles, case pages. Blockquote the client's own words when their phrasing is the instruction.
- **Paste client Q&A verbatim** when answers have come back (a full `Q:` / `A:` block).

**Hard content rules:**

- **The "can't get this elsewhere" test.** Every line must report a decision or change, adjust how someone works, or hand over something they need. **Standing recurring work never appears** — no "reply guy continues daily", no "content stats before the Tuesday call".
- **Source from what changed, not from `/Tasks.md` — plus ONE standing input: `Deliverables.md ## Trajectory` (2026-07-27).** Inputs are new meeting notes, client decisions, scope/contract shifts, and the client channel since the last message — **plus the client's Trajectory block, read every time**. Trajectory is standing state, not a delta; delta-only sourcing is exactly how a team message once shipped a wind-down with no continuation, no product sunset, and no in-flight proposal. The task board is a completeness check only, never the content.
- **Never invent a specific.** Times, artifacts, promises and meeting content must trace to a real source. Where a specific would help but isn't known, write a visible `[confirm: …]` placeholder — never a plausible-sounding fact.
- **No broadcasting your internal read.** Anything from the report's coaching layer ("the account I'm most worried about") stays out.
- **Evidence gate.** No message for a client where nothing changed. "No message this week — nothing moved since Friday" is a correct and expected output. (A non-`steady` trajectory the channel hasn't been told about yet counts as "something changed" — the arc itself is the news.)
- **Trajectory gate marker.** If the merge step's trajectory gate failed for this client, the message carries a visible `[confirm: trajectory stale]` line — a message is never silently written from a missing or stale trajectory.

**Kill on sight:** a wall of information with no name attached · a bulleted status list · literal `This week` / `Carry-forward` / `Need from your side` headers · restating last week's wins as morale filler · a grievance count · standing recurring duties.

### DMs to send (accompanies the message blocks, never inside them)

A short list under the message blocks: **person — what's owed — since when — the one-line ask.** This is where escalation goes when a public nudge has already been tried, so the channel message stays forward-looking.

### Client block — what the priority is this week

**Cadence differs from the team block (2026-07-27): the client message goes out EVERY week to every active client with external comms, whether or not much changed.** It's a standing touchpoint the client expects — a quiet week still gets a message, it's just shorter. The **evidence gate applies only to the team block**, which is event-driven. (Which clients have external comms: derive from `System/ClientRoster.md` — internal accounts and standby/idle clients get none; a client that re-activates re-enters the set, one that archives drops out on its archive run. **Update the set on the same run a client changes status** — a stale set is how an archived client kept receiving a drafted message for a week.)

- **Lead with the single priority and why it's first**, then the rest. Five equal bullets is not a priority list — it's a status report with the ranking removed.
- **On a quiet week, say what's continuing and ask them the one question worth asking.** Don't inflate routine delivery into news, and don't apologise for a light week.
- **Never name an agency person.** No `@`-tags, no *"Alex will draft the calendar"* — the client bought the agency, not the roster.
- **Only address the client where they owe something.** If the week is entirely agency-side, the message ends with no ask and that is correct — don't manufacture one for shape.
- **Name the one thing blocking us**, if there is one, and make it unmissable. One blocker stated plainly beats four polite requests.
- **Concrete over reassuring.** Numbers, dates, names of assets. *"~$5k in the wallet now, moving toward ~$10k as the launch deliverables complete"* beats *"budget tracking well"*. Never drop a number the previous message carried.
- **Carry-forward only when something they're expecting slipped:** what it's waiting on, and the new date.
- **Trajectory-aware framing (2026-07-27).** Read `## Trajectory` before drafting — on a non-`steady` arc the priority framing must be consistent with it (a winding-down client hears about the handover and what continues after, not business-as-usual). No structural rule beyond consistency — the client knows their own trajectory.
- Short. Past ~8 lines it has become a status report — cut it.

Clients without external comms get a team-only block — write the Client fence as one line (*"No client message this week — [reason]"*) to preserve the structure. Don't fabricate a client message for symmetry.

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
status: active | standby | idle | archived | blocked-unsigned
last_updated: YYYY-MM-DD
---

# X — Deliverables

## Scope
- [bullet: recurring commitment — cadence — target]
- [bullet: one-off deliverable — status]

## Contract & terms
[Retainer, cycle dates, budgets, KPIs. Sub-tables if complex.]

## Spend
*External costs + held client budgets, evidence-based — no invoice feed; gaps named, never guessed. Last reconciled: YYYY-MM-DD.*
- YYYY-MM-DD — [item] — [amount or [confirm: amount]] — [committed | paid | held | disputed | refunded | prospective] — source

## Delivery log
| Date | Deliverable | Source |
|---|---|---|

*Mark out-of-scope items with `(+)` suffix in Deliverable column.*

## Notes
[Free-form material facts.]

## Trajectory
arc: pre-signature | ramping | steady | expanding | winding-down | at-risk | paused   ·   as-of: YYYY-MM-DD   ·   confidence: confirmed | inferred | [confirm: <the specific unknown>]
- Through — <what runs to the current horizon: contract end / renewal / current term — the "now" state>
- After — <what happens past that horizon: continuation, handoff, relationship shape, or [confirm:] — the "and then what">
- In flight — <live bets that change the arc: proposals in prep, renewals in negotiation, expansions pitched — omit the line if none>
- Ending — <what sunsets or drops off — omit the line if none>

## Health
status: 🟢 | 🟡 | 🔴   ·   last_assessed: YYYY-MM-DD
- Last positive client signal: YYYY-MM-DD — <what>
- Last friction / unresolved ask: YYYY-MM-DD — <what>
- Open money loop: <link to Notes> | none
- Last client-side contact: YYYY-MM-DD — <who, where>
- One-line read: <why this colour>
- red-accepted: YYYY-MM-DD — <the standing driver> (optional — only on an operator-acknowledged standing 🔴)
```

**Absolute dates only (must-follow, added 2026-08-13).** Every date-bearing line in `## Health`, `## Trajectory` and `## Notes` stores an **absolute `YYYY-MM-DD`**. **Never store an elapsed count or a relative phrase** — `Days since last client-side contact: 3`, `2 weeks ago`, `last Tuesday`, `recently`, `currently`. A stored count is correct for exactly one day and silently wrong forever after; that is how a 🟢 sat on a frozen counter while the client had gone 🔴. Age is **computed at read time** from the stored date. *(The `Days since last client-side contact: N` line is retired — it is now `Last client-side contact: YYYY-MM-DD`.)* `lint vault` flags relative-time phrases in these blocks.

**Spend rules (added 2026-08-14 — spec: `System/Intelligence.md` L9).** Every active-client Deliverables.md carries `## Spend` (lint enforces presence). Rows are **evidence-based** — a cost enters when it appears on a swept surface, with its date, amount (or `[confirm: amount]` when figures conflict), status, and source. **Never total the block as if complete** — there is no invoice feed, and a partial number presented as a total is a lie with a currency sign. Reconciled on the Friday pass (`Last reconciled:` bumps); movement + idle balances feed the weekly `💸 Spend` section.

**Health scoring** (per-client agent computes each run, **from the stored dates against today's date** — never from a previously written count): **🔴** if open payment loop >30d, OR no client-side contact >14d on an active account, OR a friction/unresolved-ask carried >2 reports; **🟡** if exactly one warning signal (silence 7–14d, overdue deliverable, single unresolved ask); **🟢** otherwise. **Recompute every run** — a colour is only as good as the day it was computed, and `last_assessed` older than the current run means the colour is unverified, not confirmed. Paused/standby clients sit 🔴 with a read that names it client-initiated (not an agency failure). **`red-accepted:`** marks a standing, acknowledged 🔴 (e.g. an idle client, a known escalation owned by someone else) — the row keeps its 🔴 in the `❤` column but the report stops spending a line on it, mentioning it again **only when its named driver changes** (new signal, driver resolved, or a second independent red signal appears). State lives in this block; the report's `❤` column quotes it and only a **change** earns prose (Daily.md describes the temperature *change*, this block holds the *state*). Applies to every client with a Deliverables.md (per ClientRoster.md) — internal accounts excluded.

**Trajectory rules (added 2026-07-27).** Standing account-direction state — the canonical home for *which way the account is moving and what happens after the current horizon* (CLAUDE.md §13). Same lifecycle as Health: state lives in this block, Daily.md reports only the change.

- **Applicability = same as Health** (every client with a Deliverables.md; internal accounts excluded). Standby/idle clients carry `arc: paused` and are never gated — they get no messages.
- **Who computes: NOT the per-client agent** (retrieval-only — it returns the block raw + flags contradicting evidence). The **main thread (strongest model) recomputes at the merge step**, before any report/message text — same fast-retrieval / strong-judgment split as the summary-vs-transcript diff. (Health stays with the agent because its rubric is mechanical; trajectory is judgment.)
- **`Through` + `After` are required lines**; `In flight` / `Ending` only when real. `After` is the point of the block — the field answering *"and then what."* `as-of` bumps on every rewrite; per-line `(inferred)` overrides allowed, the header `confidence` is the weakest of the lines. Prose follows vault style: one bold key phrase per line, named people/dates.
- **`[confirm: …]` names the specific unknown** — never a guess, never silently blank. Markers are the designed asking mechanism, not failures: they render as questions in the report/message flow (where you actually look), and they are how head-only facts get extracted — asked once, precisely, at the moment the fact is needed.
- **Writes route through the §6 Deliverables Updates block** — proposed only on change or confidence drop, silent otherwise. **Current-run messages use the freshly recomputed trajectory** even while the file write awaits approval (a message never lags one approval cycle behind the evidence). A rejected proposal = explicit instruction (§9a #1): keep the standing block, don't re-propose without new evidence.
- **Arc change since last report is report-worthy** (§14 trigger → condition C6) → one trip line + the client row's `Next thing` cell, and the new arc owns the ⭐ slot of that client's next team message (see "Monday/Friday message blocks").
- **Blocking gate** at the fanout merge step — see "Per-client agent fanout" merge step 4.
- **Absolute dates only** — same rule as Health. `Through`/`After`/`In flight`/`Ending` name real dates (`contract ends 2026-08-14`), never "in a few weeks" or "next month".

### Stale-fact guard (every report run, must-follow — added 2026-08-13)

A Deliverables file states facts anchored to future dates: a contract that ends, an incumbent who exits, an invoice that falls due, a launch that ships. **Those dates pass.** When they pass and nobody rewrites the line, the file keeps asserting a future that already happened — which is how one client showed 🟢 with an expired contract while another's end date sat unread.

On every report run, for every active client:

1. **Scan `## Scope`, `## Contract & terms`, `## Notes`, `## Trajectory`, `## Health` for any date at or before today.**
2. **Resolve each one** against this run's evidence: did it happen? was it moved? is it silently overdue?
3. **Rewrite it** (route via §6 Deliverables Updates) — or, if this run has no evidence either way, **mark it `[confirm: <the specific unknown>]` and surface it as a `⚖️ Your call` line in the report.** Never leave a passed date asserting the future tense.
4. A passed date with no resolution and no `[confirm:]` marker = **`protocol-incomplete: [client] — stale dated fact ([the line])`**.

**A contract end date inside the next 7 days is never support material** — it is a 🔴 trip under **C1**, or a `⚖️` binary, in that day's report.

### Delivery-log write at sweep time (must-follow — added 2026-08-13)

**The done-sweep and the Delivery log move together, in the same run.** When the sweep (§4) archives a task that represents a delivery, the same run **direct-writes the matching `## Delivery log` row** — same authority as the sweep itself, no approval gate. Route out-of-scope items with the `(+)` suffix as usual.

*Why it is direct-write:* ~35 completed deliverables in one month never reached a Delivery log because the row was a *proposal* that had to survive a chat approval, while the sweep was automatic. The two halves of one event were on different rails, so one half kept getting dropped. A Delivery log row records a fact the sweep already established — it needs no second opinion.

**Still approval-gated (§6):** `## Scope`, `## Contract & terms`, `## Trajectory`, and `## Notes` changes. Those are judgment, not bookkeeping.

**Which tasks count as a delivery:** anything shipped to or for the client — a post, a deck, a report, a calendar, a dashboard, an audit, a call held, an asset handed over. Internal admin (sign a contract, chase an invoice, book a room) does not. When it is genuinely unclear, write the row and mark it `(?)` — an over-recorded delivery is a five-second fix, a missing one is invisible.

### Idle catch-up rule (added 2026-08-13)

When `now − last_run_ts > 7 days`, the next report **runs an extended-window sweep**: the fanout window opens at `last_run_ts` (not the usual 24h), **every** Health block is recomputed from stored dates, **every** Trajectory `as-of` is re-evaluated, and the stale-fact guard runs across the whole gap rather than the day. Log it as `idle-catchup: <N> days, window <start> → <today>`.

Say it in the report's lede too — the first entry after a gap is not a normal daily, and pretending otherwise hides how much of it is reconstruction.

## What NOT to write in reports

*Discipline rail. Run this kill list against every draft before saving. Any item present = revise.*

1. **Top-N Priorities checkboxes.** Mirrors `Tasks.md`. Reports must add a layer above the task board, not duplicate it. (Distinct from a trip's `→` action — that names the first step out of a tripped condition, never a restated task checkbox.)
2. **Restated task titles as prose paragraphs.** If `Tasks.md` already says it, don't paragraph it back. Reference the underlying task as context inside a leverage framing; don't re-explain it.
3. **§-numbered rule references in the report body** (`§1 updated`, `per §7 step 4c`). Audit trail. Lives in `/System/Log.md`, not the briefing.
4. **Manifest-style narration** ("Surfaces swept: Tasks, Inbox, Slack, Calendar — N msgs each"). Manifest lives in `/System/Log.md`, not the report.
5. **"Material changes since [date]"** as a standalone H3. A material change either trips a Watchboard condition or it does not. Nothing sits between the two.
6. **Source-attribution clutter in the body** (`#acme-internal 5/18 14:26 post-call`). Sources live in `/System/Log.md` or proposal blocks.
7. **Free-floating intelligence prose.** Intelligence routes into `💡` cards (lens-tagged, ledger-deduped) or the named weekly sections — never an essay. A card that restates known state or pads with generic observation is the banned essay wearing a card's clothes — cut it.
8. **Any line at all about a client that did not trip.** On a weekday the quiet clients are represented by one number in the header (`N of M quiet`) and by nothing else — no row, no bullet, no `No change`. **The Monday/Friday `📋 Clients` table is the deliberate exception:** there every active client keeps a row, `—` cells and all, because a once-weekly full-state frame is what lets you spot a change by shape.
9. **Generic advice** (`monitor for X`, `keep an eye on Y`) with no specific signal. If there's no concrete next move, say nothing.
10. **Bare state with no action.** Every trip and every `💡` card ends in an action or the decision it forces. A trip with no action is either unverifiable — say so in the footer — or not a trip. **The weekly `📋 Clients` table is exempt by design:** it is a state frame, and its `Next thing` / `Blocker` / `You owe` columns already carry the action.
11. **A repeat trip argued at full length.** A condition that trips again on an **unchanged** fact gets one line and its age counter, never four. Only a change earns full prose. (Five consecutive reports once repeated the same six threads. This is the rule that kills that.)
12. **A sentence over the limit.** 20 words descriptive, 25 for an instruction, active voice, one idea each. A fifth 💡 card also fails here — that count is structural. **Length itself is never the offence; a badly built sentence always is.**
13. **Sentences inside table cells.** A cell that needs a sentence belongs in a trip. Move it or shorten it.
14. **A missing coverage footer.** Every entry ends with the checked / unverifiable line. Without it, silence is unreadable and a quiet report cannot be told apart from a broken run. `protocol-incomplete`.
15. **An unverifiable condition counted as quiet.** A failed surface read, a stale Brain pull, a client with no stored contact date — each is *untested*, and it belongs in the footer. Folding it into `N of M quiet` is the exact silent failure this system exists to prevent.
16. **A trip dressed up as a `💡` card.** Cards are what no condition could catch. Promoting a mechanical trip into an insight hides which engine actually fired, and inflates the judgment layer with work the rulebook already did. (L2 unblock advice is the designed exception — it attaches *under* its trip as a fourth line.)
17. **A card with no ledger row, or a repeat the ledger already holds.** Every `💡` carries `*(#N)*`; a new card matching an existing row (client + lens + substance) is the repetition that killed the prose brief — the ledger blocks it structurally, and writing around the ledger is `protocol-incomplete`.
18. **A manufactured card.** The fourteen lenses are a menu, never a quota. A day with zero cards writes no card section; four weak cards are worse than one strong one, because they teach the reader to skip the section.

### Prose tells (voice — cut on sight)

Run alongside the content list above. Sourced from the "Signs of AI writing" reference (see the Report voice spec):
19. **Em-dash overuse** — more than ~1 per bullet. Replace with a comma, period, or colon.
20. **Antithesis / negative parallelism** — "isn't X, it's Y"; "not just A but B". State the positive plainly.
21. **Packed multi-clause sentences** — break into short ones, one idea each.
22. **Copula avoidance** — "serves as / stands as / marks / represents" → *is / are / has*.
23. **AI vocab** — *leverage* (verb), *underscore*, *pivotal*, *intricate*, abstract *landscape*, *testament*, *vibrant*, *crucial*, *delve*.
24. **Fake-depth "-ing" tails** — "…, highlighting the broader shift".
25. **Same insight restated across sections (content).** An insight lives in ONE home section; elsewhere it gets at most a clause-length back-reference. If the same observation appears in a trip and in a card, one of them is padding — keep the home, cut the restatement.
26. **Bare numeric dates** (`6/12`). They don't read as dates. Use `last Fri, Jun 12` (within a week) or `Jun 1` (older) — see the Report voice "Dates" rule.

## Per-client agent fanout

Dispatched at §7 hygiene step 1. One agent per active client + the shared-surface agents below, all in a single message, parallel execution.

**Models — agents read, the main thread decides.** Retrieval agents run a **fast model (Sonnet-tier)**: every per-client agent, the combined light agent, `shared-slack-dms`, and `shared-calendar`. They return **raw verbatim material** — quotes + author + timestamp + permalink; an empty channel collapses to "empty." No summarizing, no ownership calls, no judgment. **All judgment runs on the main thread at the strongest available model:** the merge/coverage gate, the summary-vs-transcript diff, action-item extraction + attribution + disposition (Ingest §5), and report writing. Health scoring stays a mechanical rubric the per-client (fast) agent computes from raw signals; the main thread decides whether a colour change earns a trip line or a `⚖️` binary. Task data needs no agent — the main thread reads `/Tasks.md` directly. The **two generation agents** (Entity, Deliverables) run at the strongest tier (§6).

### Agent roster (tiered)

**Full agents** — one per `active` client per `System/ClientRoster.md` Status column. **Derive the list at runtime — no client list is pinned here** (pinned snapshots drift; a stale list silently drops a client).

**Light agent** — ONE combined agent (fast model, retrieval-only) covering every `standby` / `idle` / `temp-coverage` / `blocked-unsigned` client per `System/ClientRoster.md` Status. Scope (raw return): new meeting notes since last_run_ts + the client's `-internal` channel if registered. No health re-scoring, no deep transcript mining — if a signal fires, return it raw and escalate that client to a full sweep next run. (Task data is read by the main thread directly, not here.)

**Agency-internal agent scope (post-split):** `/[Agency internal]/` folder + Inbox cross-cutting items (raw return). Task data is read by the main thread directly, not here. It does NOT read the agency-internal channels, DMs, or calendar — those belong to `shared-slack-dms` / `shared-calendar`.

**Skip** archived entirely. Reading a paused-client surface at full depth is wasted scope.

### Surface checklist (every agent runs all for its client)

- **Tasks** — NOT read by the agent. The main thread reads `/Tasks.md` directly (the task layer needs no agent, §6). Skip this surface.
- **Obsidian** — that client's folder: new meeting notes since `last_run_ts`. **For each new note with a `### Transcript`, return the raw transcript dialogue verbatim (speaker + timestamp + quote) — do NOT run the summary-vs-transcript diff; the main thread runs it.** If a new note lacks a transcript — or the merge step's calendar-tagged view shows a meeting with no note at all — flag it; **never fetch from the recorder (Fireflies, Fathom, or whichever you use) — the flag routes to you, and you supply transcripts; recorder calls only on your explicit ask.** Also return raw: `Deliverables/Deliverables.md` (active clients only — **incl. `## Trajectory`, flagging any swept evidence that contradicts it**: renewal / contract-end / continuation / handoff / proposal-grade events; the main thread recomputes trajectory, the agent never rewrites it), backtick annotations, recent People/Companies Timeline activity for client-linked entities. Transcripts are the richest source for card material — return the raw quotes; the main thread judges them.
- **Slack — client channels** — read every channel listed for this client in `System/Surfaces.md` by `channel_id` (`slack_read_channel`, `oldest=<epoch(last_run_ts)>`). Read by ID — NOT `slack_search_channels` (its index misses private channels). **On a failed read: retry once by ID; if it still fails, mark `⊘ read-FAILED (reason)`. Never fall back to search; never record a failed read as empty.** Capture `<#CID|name>` refs absent from Surfaces.md for mention-harvest.
- **Team Brain — client folder** *(optional module — added 2026-08-13)* — resolve the client's slug from `System/Surfaces.md` "Team Brain" (it is **not necessarily** the client name — a client branded one way may carry its legal-entity name as its Brain folder). Read files dated **≥ `last_run_ts`** in `[path-to-shared-brain]/clients/<slug>/sources/telegram/`, `.../sources/slack/`, and `.../sources/meetings/`, and return their content **verbatim** — same raw-return rule as Slack. **Telegram is the point of this surface**: for clients whose day-to-day runs on Telegram, the vault has no other route to it. Also note any `sources/meetings/` transcript with **no matching vault meeting note** — that is the §9 note-auto-fill candidate list; the agent reports it, the main thread writes the note. The Brain row carries one explicit state: `✓ swept (N files)` / `✗ read-OK-empty` / `⊘ pull-off (per registry)` / `⊘ read-FAILED (reason)`. **A client whose registry row says `off` or `stale` is a named gap, not a clean read** — say so, don't record it as empty. **`wiki/` and `clients/index.md` are context only — never task-extraction sources (added 2026-08-20):** `wiki/` is read when a fact is contested, `index.md` by the main thread for L1; task candidates come exclusively from raw `sources/` files, live Slack reads and vault notes.
- **Google Calendar (client-filtered)** — the **shared-calendar agent** pulls the full window once; the per-client agent does NOT read the calendar. Client-relevant events arrive pre-tagged via the merge step.
- **Cross-surface signals (DMs + agency-internal Slack)** — NOT read here. The **shared-surface agents** read these once and tag by client; the merge step routes client-tagged items into this client's bucket. (Rationale: these surfaces are shared across all clients; reading them per-client was the N× redundancy this restructure removed. The DM sweep remains **NOT deferrable** — it just lives in `shared-slack-dms` now.)
- **Inbox.md** — bullets under this client's `# Header` groups, plus cross-cutting bullets that mention the client.
- **Watchboard conditions** (added 2026-08-14) — after sweeping, evaluate all ten conditions in `System/Watchboard.md` against this client's threshold row and return one state per condition: `tripped` + evidence / `clear` / `unverifiable` + reason. This is the agent's only verdict, and it is mechanical — a threshold was crossed or it wasn't. **`unverifiable` never collapses into `clear`**; it is what the entry's coverage footer is built from, and it is the difference between a quiet report and a broken one. C7 returns candidates only; the main thread decides.
- **Intelligence raw material** (added 2026-08-14, spec `System/Intelligence.md`) — flag verbatim: money figures (→ `## Spend` + L9), performance metrics on delivered items (→ L12), review state of deliverables shipping ≤48h (→ L13), reply-latency/attendance anomalies (→ L6). Raw quotes + dates; all lens judgment runs on the main thread, which also reads the Brain's `clients/index.md` **"Notable / reusable" column across all clients** for L1 idea transfer and computes the L8 procrastination + L14 renewal-runway detectors itself.

**Channel-name convention:** channels without a client prefix = agency-internal (handled by the agency-internal agent / shared agents); channels with a client prefix = that client.

### Why parallel per-client

Sequential single-thread sweeps drift — steps get skipped, surfaces get summarized rather than read, no enforcement that every surface was actually touched. Per-client agents with self-contained prompts make each sweep auditable: every agent returns its checklist explicitly, or main thread flags `protocol-incomplete` for that client.

**Shared surfaces are the exception.** DMs, agency-internal channels, and the calendar are not client-owned, so reading them per-client meant N× redundant reads + a claim-dedup reconciliation. Those moved to the shared-surface agents (read once, tagged at source). Per-client agents keep the surfaces that are genuinely one-client — reading that client's notes + its own channel once, in full, raw.

### Per-client agent prompt template

Dispatched via Agent tool, one per active client, all in a single message. Substitute `[CLIENT]` + `[ROLE]` + `[CHANNELS]` + `[LAST_RUN_TS]` + `[THRESHOLDS]` + `[LAST_REPORT_COMMIT]` per client. "The operator" below = the person who runs this vault (you).

```
You are the [CLIENT] **retrieval** agent (fast model) for the report run on [TODAY]. Return RAW material only — quotes + author + timestamp + permalink; the main thread (strongest model) does all judgment (diff, extraction, attribution, disposition, card calls).

Your task: sweep ALL surfaces below for [CLIENT] since [LAST_RUN_TS], then return a structured manifest. The main thread merges your manifest with the other client agents' to produce the report.

Client context: [ROLE — e.g., "AM lead" or "AM, support scope under Alex's lead"]
Client Slack channels: [CHANNELS — name + channel_id rows copied from System/Surfaces.md for this client]
Team Brain slug (if your team runs one): [BRAIN_SLUG — from System/Surfaces.md "Team Brain"; not necessarily the client name] · registry pull state: [telegram on/stale/off · slack on/stale/off]
last_run_ts: [LAST_RUN_TS, ISO 8601]  (convert to Unix epoch for Slack `oldest`)
Watchboard thresholds for this client: [THRESHOLDS — silence N days · blocker N days · reply N days, copied from System/Watchboard.md]
Last report run-commit: [LAST_REPORT_COMMIT — the hash to diff stored facts against]

Run ALL surfaces (skipping any flags protocol-incomplete for this client):

1. Obsidian — read /[CLIENT]/ folder: new meeting notes since last_run_ts (filename date or file mtime). For EACH new note with a `### Transcript`, return the raw transcript dialogue VERBATIM (speaker + timestamp + quote) — do NOT run the diff or extract action items; the main thread does that. If a new note lacks a transcript, FLAG it (do NOT call any recorder tool — recorder fetches happen only on the operator's explicit ask; the main thread routes the flag to them). Also return RAW: Deliverables/Deliverables.md (incl. its ## Trajectory block — FLAG any swept evidence that contradicts it: renewal / contract-end / continuation / handoff / proposal-grade events; the main thread recomputes trajectory, you never rewrite it), backtick annotations in any file (file + line + text), recent Timeline entries on client-linked People/Companies, and any card-candidate quotes (with source — no judgment on them).
2. Slack client channels — for EACH channel_id above, call slack_read_channel with channel_id=<ID> + oldest=<epoch(last_run_ts)>. **Use the Slack tool named in `System/Surfaces.md` — `[your-slack-mcp-server]`'s `slack_read_channel` (load it via ToolSearch first if deferred). Always take the current tool name from `System/Surfaces.md`, which is fixed first. If more than one Slack server is connected, NEVER use one that is auth-gated for headless runs: it returns read-FAILED on every row and burns the whole sweep.** Read by ID — NOT slack_search_channels (its index misses private channels). If a read errors: retry once by ID; if it still errors, mark that row ⊘ read-FAILED (reason). NEVER fall back to slack_search_channels; NEVER record a failed read as empty. Return matched messages VERBATIM (quote + author + timestamp + permalink). While reading, capture any `<#CID|name>` reference not in Surfaces.md → report under mention-harvest. ALSO return a dedicated **Client asks** list (added 2026-08-20): every message in these channels that @-mentions the operator (user id U0XXXXXXXXX — from Surfaces.md) or asks anything of the agency from a client-side author — verbatim + timestamp, even ones that look minor. The merge step reconciles each against the disposition ledger; this list is why a client question cannot die between your read and Ingest.
3. Team Brain (skip if the registry has no Brain section) — read [path-to-shared-brain]/clients/[BRAIN_SLUG]/sources/ with plain file tools (Glob/Read/Bash — no MCP, no network; the main thread already pulled the repo). Take every file in `telegram/`, `slack/` and `meetings/` whose filename date is >= last_run_ts, and return its content VERBATIM (the pull files are already formatted as `- **Name** (timestamp): message`). **Telegram is the highest-value surface here — it is the client-side conversation, and for several clients it is the ONLY record of it.** Separately list any `meetings/` transcript that has no matching note in the vault's /[CLIENT]/Meeting notes/ (or /Meetings/) folder — the main thread auto-fills those per CLAUDE.md §9; you only report the gap. If the registry pull state above says `off` or `stale`, say so explicitly in your manifest row — do NOT report an empty folder as a clean read. Do NOT pull task candidates from [BRAIN_SLUG]'s `wiki/` or from `clients/index.md` — those are synthesis, not evidence; raw `sources/` files only (read `wiki/` only if a fact you swept is contested, and say you did).
4. Inbox.md — read /Inbox.md; return bullets under [CLIENT] # Header + cross-cutting bullets mentioning [CLIENT], verbatim.
5. Client health (Deliverables.md clients only — skip internal accounts) — compute this client's health from the raw signals per System/Templates.md "Deliverables.md schema" Health scoring (🟢/🟡/🔴) — a mechanical rubric, not judgment — and note the signals. Dates in your output are ABSOLUTE (`last contact 2026-08-11`), never relative (`3 days ago`) — relative phrases freeze into the file and then lie.

6. Watchboard conditions — read System/Watchboard.md, then evaluate ALL TEN conditions (C1–C10) for [CLIENT] against everything you swept above, using the threshold row given at the top of this prompt. This is the ONE place you return a verdict rather than raw material, and it is mechanical, not judgment: a threshold was crossed or it wasn't. For EACH of the ten, return exactly one state:
     - `tripped` — plus the evidence VERBATIM (quote + author + date, or the two stored facts that disagree) and which threshold/date it crossed
     - `clear`
     - `unverifiable` — plus the reason (surface read failed, Brain pull off or stale, no stored contact date, no threshold row, git read failed)
   **`unverifiable` is NEVER `clear`.** A condition you could not test is the most important thing you return: it is what stops a quiet report from lying. Guessing here defeats the whole design.
   C7 (authority / scope change) is the one judgment-flagged condition — return CANDIDATE evidence only and let the main thread decide.
   C1, C5 and C6 need the PREVIOUS stored value. Get it with `git show [LAST_REPORT_COMMIT]:"<path>"` and diff against the current file. If that git read fails, those three are `unverifiable` — never assume "unchanged".

7. Intelligence raw material (spec: System/Intelligence.md — you RETURN it, the main thread judges it). While sweeping, flag VERBATIM with source:
     - any money figure — cost, budget, fee, refund, held balance (→ the ## Spend block + L9)
     - any performance metric on a delivered item — impressions, engagement, volume, signups (→ L12 win amplification)
     - the review/approval state of any deliverable shipping inside 48h (→ L13 quality gate)
     - reply-latency or attendance anomalies — the client's replies slowing, a decision-maker absent from a call they normally attend (→ L6 soft signals)
   No judgment, no computation — raw quotes + dates only.

(Tasks are NOT read here — the main thread reads /Tasks.md directly. Apart from the ten condition verdicts in step 6, you are a RETRIEVAL agent: no summarizing, no ownership calls, no diffing, no upsell/card judgment — return raw material; the main thread does all judgment.)

NOTE: Do NOT read DMs, agency-internal Slack channels, or the full calendar. Those are swept once by the shared-surface agents and arrive pre-tagged to [CLIENT] via the merge step. Reading them here is the redundancy this design removes.

Return your manifest in the schema below. Account for EVERY surface and EVERY Surfaces.md channel with one explicit state — never silent:
  ✓ swept (N msgs) / ✗ read-OK-empty / ⊘ read-FAILED (reason) / ⊘ not-swept-this-run (reason).
**read-FAILED is NOT empty.** Any silent surface, or any "empty" that was actually a failed read = protocol-incomplete for [CLIENT].

Then close with the condition block — all ten, in order, one state each:

### Watchboard conditions — [CLIENT]
C1 date moved/passed     — tripped (evidence…) | clear | unverifiable (reason)
C2 money state           — …
C3 client silence        — … (last contact YYYY-MM-DD, limit N days)
C4 blocker aged          — …
C5 health colour         — … (was X, now Y)
C6 trajectory arc        — … (was X, now Y)
C7 authority/scope       — candidates only, or clear/unverifiable
C8 delivery slipped      — …
C9 client waiting        — … (oldest unanswered YYYY-MM-DD, limit N days)
C10 coverage broke       — …

Ten lines, always. A missing condition line = protocol-incomplete for [CLIENT].
```

### Shared-surface agents

Dispatched in the SAME parallel message as the per-client agents (one wave). Two agents, each reading a cross-cutting surface exactly once and tagging findings by client.

**Roster:** `shared-slack-dms` (agency-internal channels + DMs), `shared-calendar` (full calendar window). Total fanout per report = one full agent per `active` client + 1 light agent + 2 shared agents. Dispatch in one wave; if the active count ever exceeds the concurrency cap, split into waves — never drop a client to fit.

#### shared-slack-dms agent prompt   (fast model)

```
You are the shared-surface agent (Slack-internal + DMs) for the report run on [TODAY].

Your task: read EVERY agency-internal Slack channel AND every DM in System/Surfaces.md ONCE, since [LAST_RUN_TS], and return material findings each TAGGED with the client(s) it touches. The per-client agents do NOT read these surfaces — you are their single source for cross-cutting signal.

Active clients to tag against: per System/ClientRoster.md (Status column). People→client mapping: same file.
last_run_ts: [LAST_RUN_TS, ISO 8601] (convert to Unix epoch for Slack oldest).

1. Agency-internal channels — for EACH channel_id in the "Agency-internal / cross-client coordination" section of Surfaces.md, call slack_read_channel with channel_id=<ID> + oldest=<epoch>. **Use the Slack tool named in `System/Surfaces.md` — `[your-slack-mcp-server]`'s `slack_read_channel` (load it via ToolSearch first if deferred). Always take the current tool name from `System/Surfaces.md`, which is fixed first. If more than one Slack server is connected, NEVER use one that is auth-gated for headless runs: it returns read-FAILED on every row and burns the whole sweep.** Read by ID — NOT slack_search_channels. On a failed read: retry once by ID; if it still fails, mark ⊘ read-FAILED (reason). Never fall back to search; never record a failed read as empty.
2. DMs — for EACH user_id in the Surfaces.md DM table, slack_read_channel (same server) with channel_id=<user_id> + oldest=<epoch>. NOT deferrable — material decisions land in DMs routinely.
3. While reading, capture any <#CID|name> reference not in Surfaces.md → mention-harvest list.

For every material item, emit: the item + source (channel/DM + permalink) + the client(s) it touches. If you cannot tell which client, put it in an "unclear-client" bucket for the merge step. Senior-tasking exception (CLAUDE.md §9): a directive from a senior stakeholder listed in System/ClientRoster.md (e.g. Sam) naming the operator is a finding regardless of client. **Client asks (added 2026-08-20):** any message from a client-side account that @-mentions the operator or asks anything of the agency goes in the findings tagged to its client AND in a dedicated "Client asks" list (verbatim + timestamp) — the merge step reconciles that list against the disposition ledger.

Return the shared-surface manifest schema below. Account for EVERY channel and EVERY DM with one explicit state — never silent: ✓ swept (N) / ✗ read-OK-empty / ⊘ read-FAILED (reason) / ⊘ not-swept (reason). read-FAILED ≠ empty.
```

#### shared-calendar agent prompt   (fast model)

```
You are the shared-calendar agent for the report run on [TODAY].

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

### Client asks
- [client tag] — verbatim message — timestamp — permalink   (or "none")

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
- Team Brain (`clients/<slug>/`, if run): telegram [✓ N files (dates) / ✗ empty / ⊘ pull-off / ⊘ read-FAILED] · slack [same] · meetings [same] — registry pull state at dispatch: [on/stale/off]
- Brain transcripts with no vault note (note-auto-fill candidates for the main thread): [list of Brain file paths + the meeting they cover] or "none"
- Mention-harvest: [`<#CID|name>` seen but not in Surfaces.md → for triage] or "none"
- Inbox.md: [N bullets relevant]
- (DMs / agency-internal / Calendar: covered by the shared-surface manifests — never listed here)

### Client health (Deliverables.md clients only — every client with a `/[Client]/Deliverables/Deliverables.md`; skip internal accounts)
- Health: 🟢/🟡/🔴 — one-line read — signals: [last positive / last friction / open money loop / last client-side contact date]. If changed since `last_assessed`, propose a Deliverables.md `## Health` update. (Skip for internal accounts.)
- Trajectory: `## Trajectory` returned raw with Deliverables.md — contradicting evidence since `as-of`: [quote + source] or "none". (The main thread recomputes it; never rewrite it here.)

### Material findings (route to report intelligence layer)
- [decision / state shift / blocker convergence / capacity signal — with source citation]
- Card candidates: [hidden detail the operator likely missed / something the client will raise next / a grounded upsell opening — each with source + the "so what"]

### Action-item candidates (raw — main thread dispositions tasks; Entity/Deliverables route to proposal blocks)
- Entity: [proposed Current Understanding rewrite or Timeline append, with source]
- Deliverables: [proposed Scope / Contract / Delivery log / Notes update]
- Task candidates (RAW — do NOT pre-judge ownership or propose a task): [the action item as stated + who is named as owner + source]
- **Client asks (mandatory disposition — added 2026-08-20):** [every @-mention of the operator or client-authored question/request in this client's channels this run, verbatim + timestamp + permalink. Empty window → "none". The merge step reconciles each row against the disposition ledger — this list may not be omitted.]

### Cross-client refs (may overlap other agents' manifests)
- [DM/calendar/internal-channel item also relevant to [other client] — main thread will dedup]
```

### Merge step (main thread, after all agents return — runs BEFORE the report body is written)

1. Receive all per-client manifests. **Agent-death rule:** an agent that dies mid-run or returns unparseable output → **re-dispatch once**; if it fails again, the main thread runs that client's checklist inline, or flags `protocol-incomplete: [client] — agent died, surfaces unswept`. A §6 generation agent that dies → generate its block inline on the main thread and log the deviation.
2. **Coverage gate (blocking — runs before any report text is written).** Verify EVERY `System/Surfaces.md` channel + required surface is accounted for — client channels via the per-client manifests; agency-internal channels + DMs + calendar via the shared-surface manifests; **one Team Brain row per active client** via the per-client manifests (if your team runs a Brain). **Brain rows (added 2026-08-13):** step-0 pull result (`✓ pulled <hash>` / `protocol-incomplete`) + per-client Brain state. A `⊘ pull-off` or stale row is accounted for **only when the report names that client's Telegram as an open gap** — a registry that says `off` does not make the gap disappear, it just means we already know about it. **The `clients/index.md` read is its own row** (main thread, once) — unread = `protocol-incomplete`. One explicit state per row across the combined set. Any `read-FAILED` row → **re-read that channel by ID once from the main thread before accepting it as a gap.** Any still-unaccounted / `read-FAILED` / `not-swept` row → write `protocol-incomplete: [surface] — [reason]` to `/System/Log.md`, naming the exact gap. The report does not write until every row is accounted for or flagged. Scope the claim honestly: "complete w.r.t. Surfaces.md as of `<last_confirmed>`." Any mention-harvested channel not in Surfaces.md → list as un-triaged gap (gate not clean until triaged or registered). **No-channel assertion:** every `active` ClientRoster client must appear either in the Surfaces.md channel rows or on its "No Slack channel yet" list — a client in neither = `protocol-incomplete: [client] — unregistered comms surface` (this is how a freshly signed client fails loudly instead of vanishing from the sweep).
3. **Transcript gate (blocking) — the main thread runs the diff.** For every new meeting note with a transcript, the MAIN THREAD runs the summary-vs-transcript diff from the raw dialogue the retrieval agent returned, BEFORE the report writes. The agent only returns raw; the diff + action-item extraction are main-thread judgment. Any transcript whose raw dialogue wasn't returned → re-read it, or flag `protocol-incomplete: [note] — raw transcript missing`.
   - **Note auto-fill runs first (2026-08-13; Team Brain only).** Before the gate evaluates, take each agent's "Brain transcripts with no vault note" list and write those notes per CLAUDE.md §9 — vault naming, line-1 `[[Client]]` link, `source: team-brain` in frontmatter, Summary + Transcript verbatim, never overwriting an existing note. Auto-filled notes then pass through this gate like any other. **Each auto-fill is named in the report** — a note must never appear in the vault silently.
4. **Trajectory recompute + gate (blocking — 2026-07-27).** For every message-scoped client (active + external comms), the MAIN THREAD recomputes `Deliverables.md ## Trajectory` from the raw block the agent returned + this run's merged evidence. Changed or contradicted → rewrite and route to the Deliverables Updates block (the run's messages use the recomputed state immediately; the file write awaits §6 approval; a rejected proposal stands per §9a #1 — don't re-propose without new evidence). Fail loudly — `protocol-incomplete: [client] — trajectory [reason]` in `/System/Log.md` + a visible `[confirm: trajectory stale]` in that client's message block — on any of: **block missing** · **contradicted-but-unreconciled** (evidence of a contract/renewal/continuation/wind-down/proposal-grade event dated after `as-of`, block not rewritten + proposed) · **`as-of` >30d** on an active client · **recompute skipped**. `[confirm:]` markers inside an otherwise current block are NOT failures — they render as questions in the report/message flow. Field rules → "Deliverables.md schema" Trajectory rules.
5. **Tag-routing (replaces claim-dedup for shared surfaces).** Route shared-surface tagged findings into per-client buckets by their client tag(s). A finding tagged to 2 clients lands in both buckets, logged once with both tags (no double-count). Resolve the "unclear-client" bucket by ClientRoster.md + report context; if still unclear, attach to the most-likely client and flag in /System/Log.md. **Per-client cross-refs still dedup:** when a per-client manifest's "Cross-client refs" item overlaps another manifest (e.g. a Nova transcript naming Acme), assign it to exactly one client by §9a precedence + context — flag-not-merge, logged.
6. Write consolidated manifest to `/System/Log.md` as this run's scope record.
7. Cross-client triggers (CLAUDE.md §14) fire from the **merged view**, not from any single agent. Pool the card candidates from every manifest here → route to the report's `💡 Worth knowing` (max 4, ledger-deduped — rank them, drop the rest, don't widen the section). *(This pool fed `🔎 Signals` before 2026-08-14.)*
8. **Ingest (main thread — §5).** Read `/Tasks.md` in full. Extract every action-item candidate from the raw manifests (transcripts / Slack / DMs / notes / inbox), reconcile against `/Tasks.md`, disposition each (`create` / `update` / `watch` / `assist` / `not-a-task`), and **direct-write** the create/update dispositions — BEFORE the report body is written. Log the disposition ledger; the end-of-run git commit (§3 run-commit) is the next run's diff baseline. **Client-ask ledger check (blocking — added 2026-08-20):** every row in every manifest's "Client asks" list must appear in the disposition ledger, `not-a-task` included. One missing = `protocol-incomplete: client-ask dropped — [client] [timestamp]`. *(The guard exists because a client contact's budget question in a swept channel was once read, claimed clean, and never extracted — the extraction step, not the read, is where it died.)*

### Sources rule

Material content from notes / Inbox / Slack feeds the proposal blocks. Slack-derived items cite channel + message permalink as Source. Apply §9 attribution rules (don't default to the operator unless explicitly theirs). When Inbox-derived items are written as tasks in `/Tasks.md`, append `✅ ADDED` to each source bullet (audit trail; don't delete — `/Inbox.md` clears only on explicit `clear inbox`).

## Summary-vs-transcript diff

When a meeting note has both `### Meeting summary` AND `### Transcript`: deterministic 5-step procedure, **mandatory**. The MAIN THREAD (strongest model) runs it from the raw transcript dialogue the retrieval agent returned; the merge-step transcript gate blocks the report until it's done. Reading the summary alone and skipping the transcript is exactly the failure this gate catches. Leaves a paper trail in `/System/Log.md`.

**Transcript-only note** (transcript present, no summary): still read it in full and extract action items + card candidates — nothing to diff, but the read is mandatory.

1. Read summary in full. Extract action items as **list A**.
2. Read transcript in full. Extract action items dialogue-by-dialogue with named owners as **list B**. While reading, note any card-candidate signals the summary skipped — hidden detail, an ask the client will raise next, an upsell opening (with the quote/timestamp).
3. Diff A against B:
   - **Both, same owner** → high confidence; route per CLAUDE.md §9 attribution.
   - **Summary only** → AI-generated, ownership unverified; flag low confidence and ask before routing.
   - **Transcript only** → summary missed it; surface explicitly and route per attribution.
   - **Owner mismatch** → **transcript wins** per §9a precedence.
4. Produce triage table in this run's `/System/Log.md` entry:

   ```
   | Item | In summary | In transcript | Owner (transcript) | Routing |
   ```

5. Routing per triage outcome:
   - **Routed-to-you** → direct-write a task to `/Tasks.md` (§5 Ingest).
   - **Routed-to-other** → `/Daily.md` intelligence-layer Watch line (not a task).
   - **Flagged-low-confidence** → ask in chat before routing either way.

## Generation agent prompts

Dispatched at §6 Generation — two parallel agents in one message after the report writes to `/Daily.md`. Each prompt is **self-contained** (the agent didn't see the report-write conversation — brief like a colleague who just walked in).

**Model:** dispatch both at the strongest available model — deterministic rules with structured output, run at the strongest tier so wiki-link validation and reconciliation don't miss.

### Entity Updates agent

```
You are the Entity Updates agent for a report run on [TODAY].

Your task: scan the merged per-client manifests + today's /Daily.md draft for entity activity. Propose Current Understanding rewrites + Timeline appends per CLAUDE.md §5. Output an Entity Updates block per System/Templates.md "Proposal block formats".

Inputs (attached at dispatch):
- Today's report draft (/Daily.md top entry)
- Merged per-client manifests (this run's /System/Log.md scope record)

Read on demand:
- /People/ and /Companies/ for wiki-link validation
- Source meeting notes / Slack permalinks cited in manifests

Rules to follow:
- Notability gate: new entity file only on (a) the operator's explicit ask OR (b) 3+ mentions across distinct sources with material signal.
- Don't fabricate wiki-links. Missing target → flag in block for plain-text fallback (don't stub).
- Write-time wiki-link validation: every [[Name]] must resolve to an existing file in /People/, /Companies/, or a meeting note.
- Canonical Aliases: resolve every name against the FULL table in CLAUDE.md §5 — read it at run time, do NOT work from an embedded copy (it holds transcription variants, nicknames and rebrands beyond the obvious ones).
- Timeline append-only, newest first, dated, sourced.
- Don't log noise (skip "X was on the call"; log "X approved the $25k program").
- Current Understanding rewrite only on material change (role shift, deal movement, strategy pivot). On rewrite, bump last_verified.

Output: Entity Updates block in chat-ready format (### People / ### Companies / ### Current Understanding rewrites / ### New entities subsections).
```

### Deliverables Updates agent

```
You are the Deliverables Updates agent for a report run on [TODAY].

Your task: scan merged per-client manifests + today's /Daily.md draft for delivery events, scope shifts, KPI changes, and out-of-scope work. Propose per-client /[Client]/Deliverables/Deliverables.md updates per CLAUDE.md §8. Output a Deliverables Updates block per System/Templates.md "Proposal block formats".

Inputs (attached at dispatch):
- Today's report draft
- Merged per-client manifests

Read on demand:
- Each active client's /[Client]/Deliverables/Deliverables.md (internal accounts have none — skip)

Active clients with Deliverables.md: derive at runtime from System/ClientRoster.md Status — every active client except internal accounts. No list is pinned here.

Routing of findings (per §8):
- Closed task representing a delivery → Delivery log row (with Date, Deliverable, Source). (On report runs the sweep has usually already direct-written it — don't duplicate; check the log first.)
- Out-of-scope delivered work → Delivery log with (+) suffix.
- Scope changes (retainer cadence, recurring deliverable add/remove) → Scope section.
- Contract / KPI / retainer / cycle changes → Contract & terms.
- Money movement — costs, held budgets, refunds → ## Spend row (dated, sourced, status; [confirm: amount] when figures conflict).
- Invoice / blocker / scope-adjacent items → Notes.
- Account-direction changes (non-renewal, continuation/handoff shape, wind-down, proposal-grade in-flight bets) → ## Trajectory. On report runs the main thread has usually already recomputed + proposed it at merge step 4 — don't duplicate; propose here only if it hasn't been.

Ambiguity: ask in chat rather than guess (contracted vs out-of-scope, or a delivered item that doesn't map to any scope entry).

For Friday runs, additionally: open each active-client Deliverables.md explicitly, eyeball Scope/Contract/Spend/Delivery log/Notes vs prior week, propose any drift findings. Same item unresolved across 2+ Fridays → flag for Vault hygiene.

Output: Deliverables Updates block grouped per client, with target file path + proposed change per item.
```
