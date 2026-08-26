# Templates

Canonical shapes, prompts and schemas Claude copies at runtime. Loaded per the `System/CLAUDE.md` routing table. Do not paraphrase these formats.

> **Template note.** Worked examples use the fictional cast: client **Acme Protocol** (your AM account, contact **Dana**), **Nova** (a PM account), **Sam** (leadership), **Alex** (your co-lead). Replace them with your own portfolio. `[YOUR NAME]` is you, the operator. The Team Brain is an **optional** module — every Brain step below applies only if your team runs one.

## Daily.md trailing-window read (shared primitive)

Used by the age counters, the `⚖️` answer harvest, the `🧠 Coach` compounding check and the recurrence trigger. **Never read the whole `/Daily.md`.**

1. Grep `/Daily.md` for `^## \d{4}-\d{2}-\d{2}` to get entry offsets.
2. **Always read the most recent entry's `⚖️ Your call` block in full** — your answers sit in its backtick sub-bullets and are §10 overrides. Apply them before writing; never re-ask an answered binary.
3. Take the entries inside the window — **21 days** for coaching, **trailing 3 reports / 2 Fridays** for recurrence.
4. Within each entry, grep only the target header (`⚖️`, `💡`, `🧠`, `📋`, `Needs you today` / `What changed` / `Waiting on others` / `Gone quiet`) and read that subsection. **Age counters start at the earliest entry carrying the thread.**
5. Diff the window against today's draft — what compounded, recurred, changed. **An unchanged thread gets one line and its age counter, never prose.**

## Tasks.md skeleton

Format rules are canonical in `System/Schemas.md` "Task format + tags". Shape by example (fictional):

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

```
# [Client]

## Done

- [x] Completed task ✅ YYYY-MM-DD
	  [optional context line(s)]
	  Source: [[meeting note or plain text]]

---

# [Next client]
```

- Client = `# H1`, present only with ≥1 Done entry; one `## Done` subsection; append at bottom (oldest → newest).
- Wiki-links and backtick annotations preserved. Never invent a Source wiki-link — plain text if unsure.
- **Done = off your plate**, not outcome-confirmed.

**Done-sweep conversion** (every new daily/Monday/Friday report; not refocus/Update): title → `- [x] title ✅ YYYY-MM-DD` (today, or the date in a `Completed`/`Done` backtick); backtick context → indented context + Source line; a checked `🔁` occurrence sweeps and leaves the next `[ ]` occurrence in place. Silent, no approval.

## People page schema

Frontmatter: `name`, `company` ([[wiki-link]]), `role`, `relationship` (client contact / colleague / external / partner), `last_updated`, `last_verified`.
Body: optional contact links | `### Current Understanding` (2–5 sentences) | `**Works with:**` + `**Involved in:**` | `### Timeline` (newest first, dated, sourced). `People/_TEMPLATE.md` carries the scaffold.

## Companies page schema

Frontmatter: `name`, `type` (client / prospect / partner / internal / tool / product / parent), `status` (active / archived / prospect / standby / idle / blocked-unsigned), `last_updated`, `last_verified`, optional `book: other-am` (an agency-active client on another AM's book — exempt from the roster-completeness lint). `lint.py` validates these catalogues.
Body: `### Current Understanding` (3–5 sentences) | `**Agency relationship:**` + `**Key budget/deal info:**` + `**Agency team:**` + `**Key people:**` | `### Timeline`. `Companies/_TEMPLATE.md` carries the scaffold.

## Report voice (how to write)

You read these. Write like a sharp colleague talking to you — not a document, not a status feed.

**Format.** Trips are prose, grouped by meaning (`Needs you today` / `What changed` / `Waiting on others` / `Gone quiet`) and are the only prose in a daily. `Do this first` = exactly one, the top trip promoted whole, never repeated below. `⚖️ Your call` = one line per binary + a backtick sub-bullet for the answer. `Your day` = vertical timeline, no commentary. `📋 Clients` (weeklies) = a table, fragments ≤8 words per cell. `🔮` / `🧠` = compact bullets with `→`.

**Above the fold:** header, lede, `Do this first` and `Needs you today` fit one screen and stand alone.

**Simplified Technical English governs length** (no word budget): one idea per sentence · **20 words max descriptive, 25 instruction** · active voice, present tense, second person · one instruction per sentence, never two actions joined by "and" · one word, one meaning (*use* not *utilize*, *about* not *regarding*, *start* not *kick off*, *finish* not *finalize*) · no noun cluster over three words. Quoted client material, file contents and anything in someone else's voice are exempt. A day when nine clients trip is a long entry, and that is correct.

**Item anatomy — every trip, in order:**
1. **Headline** — `🔴/🟡 **[Client] — [what happened, ≤10 words]**`, result-framed, never a restated task title. The only fully bold line.
2. **Metadata** — italic: age in words, then source. *16 days · #acme-internal, Jun 18*.
3. **Evidence** — 1–3 short sentences: a dated quote, or the two stored facts that disagree. At most one bold phrase.
4. **Action** — `→ **[the concrete first step]**`: who to message, which file, what to send. If blocked, name the real blocker and the step that unsticks it.

Unblock, don't narrate. The decision a trip forces goes in `⚖️ Your call`, never inside the trip.

**Machine codes never reach the body.** Ages are words ("16 days"; `dN` only in weekly table cells). `C1`–`C10`, `red-accepted:`, `protocol-incomplete`, `[confirm:]` scaffolding belong in the run's `/System/Log.md` entry; in the report a `[confirm:]` becomes a plain question or a `⚖️` binary.

**Layout.** No walls of text — 1–2 sentences per chunk; each beat on its own line. Table cells are fragments. **Dates: never bare `M/D`** — within a week `last Fri, Jun 12` / `Tue, Jun 16`; older `Jun 1` (ISO headers and `📅` dates exempt).

**Boldface — exactly two bold lines per item:** the headline (or the `⚖️` binary, or a card's client + lens) and the `→` action. At most one bold phrase inside the evidence. Metadata is italic, never bold. Client names stay bold in weekly table rows.

**AI-tells — cut on sight** (reference: the `humanizer` skill, if installed): em-dashes ≤1 per bullet · no antithesis ("isn't X, it's Y") · no forced triplets · *is / are / has* instead of "serves as / stands as / marks / represents" · no *leverage* (verb), *underscore*, *pivotal*, *intricate*, abstract *landscape*, *testament*, *vibrant*, *crucial*, *delve* · no fake-depth "-ing" tails ("…, highlighting the broader shift") · no hedging scaffolding ("it's worth noting", "in order to").

**Kill list — any of these in a draft = revise:** a restated task title or checkbox list · `§`-references, manifest narration or source-attribution clutter in the body · any line about a client that did not trip (weekday) · generic advice ("monitor X") · bare state with no action · a repeat trip argued at full length · a trip dressed as a `💡` card · a card with no ledger id, a repeat the ledger holds, or a manufactured card · the same insight in two sections · a missing footer · an unverifiable condition counted as quiet.

Before saving, reread once as the reader: would a smart, busy person say this out loud to a colleague?

## Daily section skeleton (the exception brief)

The report is two engines: **alarms** (`System/Watchboard.md` — what tripped) and **intelligence** (`System/Intelligence.md` — 💡 cards, deduped via `System/Advice ledger.md`). Load all three plus this file on any report trigger. There is no state section: quiet clients are the number in the header and nothing else.

```
## YYYY-MM-DD — Daily · N of M quiet

*[Lede: 2–3 sentences, human voice — what kind of day this is and what changed
underneath you. Bold the one phrase that matters most.]*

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
- `Sat` [dated item inside 7 days]
- *Further out:* [only what matters — an invoice date, a term end]

### 💡 Worth knowing

💡 **[[Client]] · lens-tag** — the observation, evidence-anchored → the move. *(#N)*

### ⚖️ Your call

- **[Client] — [the binary]?** *(open N days)*
    - `` ← your answer goes inside these backticks

*Checked N of M clients, X of Y conditions. Z unverifiable ([clients] — detail in the log). Ledger: N offered, N repeats blocked.*
```

**A quiet day is the common case** (fictional example):

```
## 2026-06-24 — Daily · 5 of 6 quiet

*A quiet book. One access blocker aged past its limit, and one idea worth
lifting before the launch.*

**Do this first: escalate the Acme blog access to Dana.**
*8 days · limit is 5 · third ask*
The SEO articles are written and waiting behind it.

### Your day

- `Tue` Acme marketing sync
- `Thu` Nova weekly

### 💡 Worth knowing

💡 **[[Acme Protocol]] · idea** — Nova just ran the launch-week → points-relaunch playbook Acme's launch needs; road-tested, doc in the Team Brain → lift it. *(#1)*

*Checked 6 of 6 clients, 59 of 60 conditions. 1 unverifiable (Acme Telegram — detail in the log). Ledger: 1 offered.*
```

### Section rules

- **Header** — `## YYYY-MM-DD — Daily · N of M quiet`; the ISO date is load-bearing (pre-flight grep + rotation). `M` = active clients tested.
- **Lede** — mandatory, italic, 2–3 sentences; never a table of contents or a restated headline.
- **Do this first** — exactly one, the top trip promoted whole (headline as the action, metadata, evidence); never repeated below; omitted only when nothing trips.
- **Four trip sections** — every remaining trip lands in exactly one: `Needs you today` (your move, today) · `What changed` (moved without you) · `Waiting on others` (your ask is out) · `Gone quiet` (aging, push-or-drop). Empty sections omitted. Inside: 🔴 before 🟡, then by stakes. A trip with no concrete action is either unverifiable (say so in the footer) or not a trip.
- **Flood days** (>6 trips) — every 🔴 keeps the full anatomy; a 🟡 may compress to two lines. **Never drop a trip.**
- **Repeat trips** — a condition tripping again on an unchanged fact gets headline + metadata + one line. Only a change earns full prose.
- **Your day** — today's timed events, then dated items across 7 days, then ≤2 *Further out* rows. Omit only when nothing is dated.
- **⚖️ Your call** — max 3, only live decisions, age as *(open N days)*. Escalates by age alone (🟡 at 7, 🔴 at 14, its own trip at 21). Answers may arrive in chat; harvest either.
- **💡 Worth knowing** — max 4 cards, spec → `System/Intelligence.md`. Deduped against the ledger, each carrying `*(#N)*`. A card never restates a trip. **Cards are earned, never filled** — zero cards = no section.
- **Coverage footer** — mandatory, italic, last line. Full per-condition unverifiable detail goes in the run's Log entry. No footer = `protocol-incomplete`.

## Weekly sections (Monday/Friday only)

The daily shape plus the below; same item anatomy, same STE rules.

**📋 Clients** — once a week, every active client, `System/ClientRoster.md` board order; quiet clients keep a row with `—` cells; `❤` quoted from `Deliverables.md ## Health`, never re-judged.

| Client | ❤ | Next thing | Blocker | You owe |
|---|---|---|---|---|
| **[[Client]]** | 🟡 | next dated event or action | what's in the way, or `—` | what you owe `(dN)`, or `—` |

**🔮 Next week** — ≤4 bullets: what fires, converges, needs pre-loading; each ends in a move. Friday: week-in-review + risks.
**🧠 Coach** — up to one note per client: account handling, delivery quality, anticipating the client, a teammate blocked on your account. **Evidence-cited and non-obvious, or omitted.** Ledger-deduped. Friday: a cross-client pattern.
**💸 Spend** — per-client movement + idle balances from the `## Spend` blocks, ≤1 line each, only clients with movement or a flag. Never a total pretending to be complete.
**📡 Industry watch** (Monday only) — the bounded WebSearch pass (`System/Intelligence.md` "Industry watch"): ≤4 bullets, each ending in which client cares and why.
**Upsell / free-value review** — open L5 ledger rows + anything ripening. Small extras go free; only substantial scope gets pitched, never twice.

Below the body: the per-client **Messages** blocks ("Monday/Friday message blocks") and `## Vault hygiene` — ≤5 offender lines quoted from `/System/Vault hygiene.md` that need your decision, plus a link. **Friday** also runs the Watchboard tuning pass (`System/Watchboard.md` "Friday tuning").

## Update mini-shape (same-day re-runs)

```
### 🕒 Update — HH:MM

🔴/🟡 **[Client] — [what tripped since the morning run]**
*[metadata]*
[Evidence.]
→ **[Action.]**

**New on your day:** [any new dated event inside 7 days]

*Re-checked N of M clients · [what changed in coverage, or `no change`]*
```

Deltas only — conditions that newly tripped or whose severity moved. Nothing material → skip the append and log `update: skipped — no material change`, never nothing.

## Pre-call brief (`prep [client]`)

Chat-only; no file write, no proposals. No client arg = every client with a meeting in the next 24–48h.

**Reads (single client, no fanout):** calendar 24–48h → `Deliverables.md` (Scope, Notes, last delivery, Health) → entity pages → recent meeting notes → the client's `/Tasks.md` section → relevant `/System/Index.md` lines → the client's `Competitive landscape.md` if one exists.

**Output:** **Likely asks** · **Proactively raise** · **Open loops they own** (contact + what + since when) · **Get ahead of** (the single pre-emptive move).

## Pre-report manifest

Appended to `/System/Log.md` as the run's scope record, every line populated:

```
[ ] /Tasks.md read IN FULL. Open: N [ ] + N [/] + N [>]. Diffed vs last Ingest run-commit (git diff <hash> -- Tasks.md): [changes or "none"]
[ ] /Tasks.md re-bucketed + re-sorted by hand (due, then priority; [/]/[>] never to Backlog)
[ ] Validator: N passed · N warnings · N errors; warning dispositions [code + line → fixed / accepted / deferred + reason]
[ ] Ingest dispositions: N create / N update / N watch / N assist / N not-a-task (full ledger below; undisposed = protocol-incomplete)
[ ] Client-ask ledger check: N asks across manifests, N in ledger [✓ | protocol-incomplete: client-ask dropped — …]
[ ] Done-sweep (new daily/Mon/Fri only): N [x] → /Archive/Tasks Archive.md; N Delivery-log rows written
[ ] Run-commit: run: <trigger> YYYY-MM-DD HH:MM → <hash>; Writes: [paths]; write-claim check ✓
[ ] Team Brain pulled (step 0 — only if your team runs one): [✓ <hash>, newest commit <date> | protocol-incomplete: reason | n/a — no Brain]
[ ] Brain swept per active client: [client — telegram ✓N/✗/⊘ · slack ✓N/✗/⊘ · meetings ✓N/✗/⊘]; named Telegram gaps: [list | none]
[ ] Brain clients/index.md read by the main thread [✓ | protocol-incomplete | n/a]
[ ] Watchboard C1–C10 × every active client: N tripped (🔴 N / 🟡 N) · N clear · N unverifiable [each + reason]. Unverifiable ≠ clear.
[ ] Threshold rows exist for every active client [✓ | missing: …]
[ ] Coverage footer written as the entry's last line: [text | protocol-incomplete]
[ ] Intelligence pass: N candidates → N cards (≤4) after ledger dedup [N repeats blocked]; detectors: procrastination [worst | none] · renewal runway [clients ≤60d] · exec ping [fired | none]
[ ] Advice ledger: N rows added, N state changes harvested
[ ] Note auto-fill (§9): [N Brain transcripts without a vault note → N notes written (paths) | none]
[ ] /Inbox.md: [empty | N items]
[ ] Meeting notes since last_run_ts: [paths]; transcript diff run: [yes per note | n/a]
[ ] Slack client channels by channel_id (Surfaces.md; tool per its "Slack tool rule" — report which server worked): per row ✓ N / ✗ read-OK-empty / ⊘ read-FAILED (reason) / ⊘ not-swept (reason). read-FAILED ≠ empty. Mention-harvest: [new <#CID|name> | none]
[ ] Agency-internal channels + DMs swept ONCE by shared-slack-dms (DMs never deferrable): per-row states
[ ] Calendar swept ONCE by shared-calendar (last_run_ts → +7d): events tagged by client
```

## Monday/Friday message blocks

Per message-scoped client (roster **Msgs** column = yes), a `#### ClientName` subsection with two copy-pasteable fenced blocks — **Client** first, **Team** second. Slack/Telegram-ready: no wiki-links, no headers inside the fence. The two blocks are written differently; they are not one message re-addressed.

### Team block — context first, then who does what

Posted in the client's `-internal` channel (`System/Surfaces.md`), typically Monday late morning after the weekly kickoff. One message per channel. **Ground truth = your own recent Monday messages in the client `-internal` channels** — read a few before drafting; the rules below are the summary, your corpus is the voice.

**The job is translation, not reporting** — take what the client decided and tell each person what it changes for them:

1. **Opener** — one warm line with a concrete hook; numbers when there are any. *"hey team! Strong launch week for them — 12 posts on the busy days and ~$40K deployed on creators 🔥"* · *"gm gm team! Let's get aligned for another strong week."*
2. **⭐ Headline** — the strategic shift or client fact that reframes the week, not a to-do. May be pure client context with no agency action in it. **Any `## Trajectory` arc other than `steady` owns this slot** — the account's direction is the week's frame. Omit only on a `steady` delivery catch-up.
3. **➡️ Sections** — usually a person (`➡️ @Name`), sometimes a phase (`➡️ For this week`) or workstream (`SEO`). Inside: context first (*"What does that mean for us:"*), then their bullets.
4. **Close on an open loop** — a question expecting a reply. No sign-off.

**Voice:** ask, don't assign (*"Could we have the creator list with a local audience by Thursday?"*) · chase forward-looking, never a grievance count (escalation goes to a DM) · invite ideas (*"if you have ideas for growth there, let's do it"*) · give the reasoning on tone and direction · manage resources explicitly (*"let's not overdo her activation"*) · explain client-side politics when it changes how the team reads a shift (a contact swap inside the same leadership group is not a management change) · numbers and specifics, not adjectives (*"3 clips: one from the podcast, two from the space"*) · link everything; blockquote the client's own words · paste client Q&A verbatim when answers came back.

**Content rules:** every line reports a decision or change, adjusts how someone works, or hands over something they need — **standing recurring work never appears** · source from what changed since the last message **plus one standing input, the client's `## Trajectory` block (read every time)**; the task board is a completeness check only · **never invent a specific** — unknown → visible `[confirm: …]` · nothing from the report's internal read (`🧠`) · **evidence gate:** nothing changed → *"No message this week — nothing moved since Friday"* is correct (a non-`steady` arc the channel hasn't heard counts as change) · a failed trajectory gate → visible `[confirm: trajectory stale]` line.

**Kill on sight:** a wall of information with no name attached · a bulleted status list · `This week` / `Carry-forward` / `Need from your side` headers · last week's wins as morale filler · a grievance count · standing duties.

### DMs to send (under the blocks, never inside them)

**person — what's owed — since when — the one-line ask.** Escalation goes here when a public nudge has already been tried.

### Client block — what the priority is this week

**Goes out every week to every message-scoped client, whether or not much changed** — a standing touchpoint; a quiet week gets a shorter message. The evidence gate applies only to the team block.

- Lead with the single priority and why it's first, then the rest.
- Quiet week: say what's continuing and ask the one question worth asking. Don't inflate routine delivery; don't apologise.
- **Never name an agency person** (*"Alex will draft the calendar"*) — the client bought the agency, not the roster.
- Address the client only where they owe something; an agency-only week ends with no ask.
- Name the one blocker plainly and make it unmissable.
- Concrete over reassuring: numbers, dates, asset names (*"~$5k in the wallet now, moving toward ~$10k as the launch deliverables complete"*). Never drop a number the previous message carried.
- Carry-forward only when something they expect slipped: what it waits on, the new date.
- Framing consistent with `## Trajectory` (a winding-down client hears about the handover and what continues).
- Short — past ~8 lines it is a status report.

Clients without external comms (roster Msgs = no) get a team-only block; write the Client fence as one line (*"No client message this week — [reason]"*).

## Proposal block formats

Presented **in chat for approval — never written into the report or any vault doc.**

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

**Deliverables Updates** — one bullet per proposed change with the target file path, grouped per client. Tasks are never a proposal block (direct-written, `System/CLAUDE.md` §3). Reply: `update all`, `update [name]`, `skip`, or annotate.

## Deliverables.md schema

```
---
client: X
status: active | standby | idle | archived | blocked-unsigned
last_updated: YYYY-MM-DD
---

# X — Deliverables

## Scope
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
[Free-form material facts — invoices, blockers.]

## Trajectory
arc: pre-signature | ramping | steady | expanding | winding-down | at-risk | paused   ·   as-of: YYYY-MM-DD   ·   confidence: confirmed | inferred | [confirm: <the specific unknown>]
- Through — <what runs to the current horizon: contract end / renewal / current term>
- After — <what happens past that horizon: continuation, handoff, or [confirm:]>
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

**Absolute dates only** in `## Health`, `## Trajectory`, `## Notes`: store `YYYY-MM-DD`, never an elapsed count or relative phrase (`3 days ago`, `recently`, `currently`) — a stored count is right for one day and wrong forever after. Age is computed at read time; lint flags relative phrases.

**Spend** (spec: `System/Intelligence.md` L9): lint enforces presence on every active client. A cost enters when it appears on a swept surface, with date, amount (or `[confirm:]`), status, source. **Never total the block as if complete.** Reconciled on the Friday pass (`Last reconciled:` bumps).

**Health scoring** — the per-client agent recomputes every run from stored dates vs today: **🔴** if open payment loop >30d, or no client-side contact >14d on an active account, or a friction/unresolved ask carried >2 reports; **🟡** if exactly one warning signal (silence 7–14d, overdue deliverable, single unresolved ask); **🟢** otherwise. `last_assessed` older than the current run = unverified, not confirmed. Paused/standby clients sit 🔴 with a read naming it client-initiated. **`red-accepted:`** marks a standing acknowledged 🔴: the `❤` column keeps it, the report mentions it again only when its named driver changes. State lives here; the report carries only the change (C5). Applies to every client with a Deliverables.md (`[Agency internal]` has none).

**Trajectory rules** — the canonical home for account direction (`System/CLAUDE.md` §13). Same applicability as Health; standby/idle carry `arc: paused` and are never gated. **The main thread (Opus) recomputes at the merge step** from the raw block + the run's evidence; the per-client agent only returns it raw + contradicting evidence. `Through` + `After` are required (`After` answers "and then what"); `In flight` / `Ending` only when real. `as-of` bumps on every rewrite; header `confidence` is the weakest line's. `[confirm: …]` names the specific unknown — never a guess, never blank; markers render as questions in the report/message flow. Writes route through the §6 Deliverables block on change or confidence drop; **the current run's messages use the recomputed state immediately**; a rejected proposal stands until new evidence. An arc change is a **C6** trip and owns that client's next team-message ⭐. Absolute dates, one bold phrase per line.

### Stale-fact guard (every report run)

Dates pass, and a line nobody rewrites keeps asserting a future that already happened (a client once showed 🟢 with an expired contract). For every active client:
1. Scan `## Scope`, `## Contract & terms`, `## Notes`, `## Trajectory`, `## Health` for any date ≤ today.
2. Resolve each against this run's evidence — happened, moved, silently overdue.
3. Rewrite (via §6) — or with no evidence, mark `[confirm: <the specific unknown>]` and surface it as a `⚖️ Your call`.
4. A passed date with no resolution and no marker = `protocol-incomplete: [client] — stale dated fact ([line])`.

A contract end inside 7 days is a 🔴 **C1** trip or a `⚖️` — never support material.

### Delivery-log write at sweep time

The done-sweep and the Delivery log move together in the same run: a swept task that is a delivery gets its `## Delivery log` row direct-written, no approval (a row records a fact the sweep already established — when the row was a proposal and the sweep automatic, a month of deliveries went unlogged). `## Scope`, `## Contract & terms`, `## Trajectory`, `## Notes` stay approval-gated.

**What counts as a delivery:** anything shipped to or for the client — post, deck, report, calendar, dashboard, audit, call held, asset handed over. Internal admin (sign a contract, chase an invoice) does not. Unclear → write the row and mark `(?)`.

### Idle catch-up

`now − last_run_ts > 7 days` → the fanout window opens at `last_run_ts`, every Health block and Trajectory `as-of` is recomputed, the stale-fact guard runs across the whole gap. Log `idle-catchup: <N> days, window <start> → <today>` and say it in the report's lede.

## Per-client agent fanout

Dispatched at §7 hygiene step 1: one agent per active client + the light agent + two shared-surface agents, all in a single message, parallel.

**Models — agents read, the main thread decides.** Retrieval agents run **Sonnet** (every per-client agent, the light agent, `shared-slack-dms`, `shared-calendar`): they return **raw verbatim material** — quotes + author + timestamp + permalink; no summarising, no ownership calls, no judgment. **All judgment runs Opus on the main thread:** coverage gate, transcript diff, extraction + attribution + disposition, trajectory recompute, report writing. Health scoring is a mechanical rubric the Sonnet agent computes. Tasks need no agent — the main thread reads `/Tasks.md`. Generation agents (Entity, Deliverables) run Opus.

### Agent roster

- **Full agents** — one per `active` row in `System/ClientRoster.md`. Derive at runtime; never pin a list.
- **Light agent** — ONE combined Sonnet agent for every `standby` / `idle` / `temp-coverage` / `blocked-unsigned` row: new meeting notes since `last_run_ts` + the client's registered channel. No health re-scoring, no deep transcript mining; any signal → return raw and escalate that client to a full sweep next run.
- **Agency-internal agent** — the agency's own folder (if you keep one) + Inbox cross-cutting items. Does NOT read internal channels, DMs or calendar (shared agents do).
- **Skip archived.**

### Surface checklist (every per-client agent)

- **Tasks** — not read; main thread.
- **Obsidian** — the client folder: new meeting notes since `last_run_ts`. For each note with `### Transcript`, return the raw dialogue verbatim (the main thread runs the diff). Note lacking a transcript, or a calendar meeting with no note → flag; **never fetch from the recorder.** Also return raw: `Deliverables.md` incl. `## Trajectory` (flag contradicting evidence — renewal / contract-end / continuation / handoff / proposal-grade events; never rewrite it), backtick annotations, recent Timeline activity on client-linked entities.
- **Slack client channels** — every channel listed for the client in `System/Surfaces.md`, by `channel_id` with `oldest=<epoch(last_run_ts)>`, using the tool per Surfaces "Slack tool rule". Never `slack_search_channels`. Failed read → retry once by ID → `⊘ read-FAILED (reason)`; never fall back to search; never record a failed read as empty. Capture `<#CID|name>` refs absent from Surfaces.md (mention-harvest). Return a dedicated **Client asks** list.
- **Team Brain client folder** *(only if your team runs one)* — slug from Surfaces "Team Brain" (not necessarily the client name). Files dated ≥ `last_run_ts` in `clients/<slug>/sources/telegram/`, `slack/`, `meetings/`, returned verbatim. Telegram is the point of this surface. Note any `meetings/` transcript with no matching vault note (auto-fill candidates). Row state: `✓ swept (N files)` / `✗ read-OK-empty` / `⊘ pull-off (per registry)` / `⊘ read-FAILED (reason)` — a registry row `off` or `stale` is a **named gap**, never a clean read. `wiki/` and `clients/index.md` are context only — never task-extraction sources.
- **Calendar, DMs, agency-internal Slack** — not read here; the shared agents read them once and tag by client.
- **Inbox.md** — bullets under the client's `# Header` + cross-cutting mentions.
- **Watchboard conditions** — evaluate all ten against the client's threshold row: `tripped` + evidence / `clear` / `unverifiable` + reason. **`unverifiable` never collapses into `clear`.** C7 returns candidates only.
- **Intelligence raw material** — verbatim with source: money figures (→ Spend + L9), performance metrics on delivered items (L12), review state of deliverables shipping ≤48h (L13), reply-latency / attendance anomalies (L6).

**Why parallel per-client:** sequential sweeps drift — steps skipped, surfaces summarised instead of read. Self-contained agents return their checklist explicitly or the main thread flags `protocol-incomplete` for that client. Shared surfaces (DMs, internal channels, calendar) are read once because per-client reads were 8× redundant.

### Per-client agent prompt template

Substitute `[CLIENT]`, `[ROLE]`, `[CHANNELS]`, `[BRAIN_SLUG]`, `[LAST_RUN_TS]`, `[THRESHOLDS]`, `[LAST_REPORT_COMMIT]`, `[SLACK_TOOL_RULE]` (copied from `System/Surfaces.md` "Slack tool rule": primary `[your-slack-mcp-server]`, fallback, never an auth-gated server, report which worked).

```
You are the [CLIENT] **Sonnet retrieval** agent for the report run on [TODAY]. Return RAW material only — quotes + author + timestamp + permalink; the main thread (Opus) does all judgment.

Sweep ALL surfaces below for [CLIENT] since [LAST_RUN_TS], then return the manifest schema.

Client context: [ROLE — e.g. "AM lead" or "support scope under Alex's lead"]
Client Slack channels: [CHANNELS — name + channel_id from System/Surfaces.md]
Team Brain slug: [BRAIN_SLUG — from System/Surfaces.md "Team Brain"; not necessarily the client name | "none — no Brain"] · registry pull state: [telegram on/stale/off · slack on/stale/off]
last_run_ts: [LAST_RUN_TS, ISO 8601] (convert to Unix epoch for Slack `oldest`)
Watchboard thresholds: [silence N · blocker N · reply N — from System/Watchboard.md]
Last report run-commit: [LAST_REPORT_COMMIT]
Slack tool rule: [SLACK_TOOL_RULE — primary tool, fallback tool, never an auth-gated server; report which one worked]

1. Obsidian — /[CLIENT]/ folder: new meeting notes since last_run_ts. For EACH note with `### Transcript`, return the raw dialogue VERBATIM (speaker + timestamp + quote); do NOT diff or extract action items. A note without a transcript → FLAG it (never call any recorder tool). Also return RAW: Deliverables/Deliverables.md incl. ## Trajectory (FLAG evidence that contradicts it — renewal / contract-end / continuation / handoff / proposal-grade events; never rewrite it), backtick annotations in any file (file + line + text), recent Timeline entries on client-linked People/Companies, and card-candidate quotes with source (no judgment).
2. Slack client channels — for EACH channel_id, slack_read_channel with channel_id=<ID> + oldest=<epoch>, using the Slack tool rule above (load via ToolSearch if deferred). Read by ID — NEVER slack_search_channels. Read errors: retry once by ID, then mark ⊘ read-FAILED (reason); never fall back to search; never record a failed read as empty. Return matched messages VERBATIM. Capture any `<#CID|name>` not in Surfaces.md → mention-harvest. ALSO return a dedicated **Client asks** list: every message that @-mentions the operator ([YOUR NAME], U0XXXXXXXXX) or asks anything of the agency from a client-side author — verbatim + timestamp, even minor ones.
3. Team Brain (skip with a ⊘ not-swept (no Brain) row if the registry has no Brain section) — read [path-to-shared-brain]/clients/[BRAIN_SLUG]/sources/ with plain file tools (no MCP, no network; already pulled). Every file in telegram/, slack/, meetings/ with filename date >= last_run_ts → content VERBATIM. Telegram is the highest-value surface here. Separately list any meetings/ transcript with no matching note in the vault's /[CLIENT]/Meeting notes/ (or Meetings/) folder — you report the gap, the main thread writes the note. If the registry pull state says off or stale, say so in your row — never report an empty folder as a clean read. Do NOT pull task candidates from wiki/ or clients/index.md (synthesis, not evidence); read wiki/ only if a swept fact is contested, and say so.
4. Inbox.md — bullets under the [CLIENT] # Header + cross-cutting mentions, verbatim.
5. Client health (Deliverables.md clients only) — compute 🟢/🟡/🔴 per System/Templates.md "Deliverables.md schema" Health scoring, a mechanical rubric, and list the signals. Dates ABSOLUTE (`last contact 2026-06-11`), never relative.
6. Watchboard conditions — read System/Watchboard.md, evaluate ALL TEN (C1–C10) for [CLIENT] against the threshold row above. The one place you return a verdict, and it is mechanical. For EACH: `tripped` + evidence VERBATIM + the threshold/date crossed · `clear` · `unverifiable` + reason (read failed, Brain pull off/stale, no stored contact date, no threshold row, git read failed). **unverifiable is NEVER clear.** C7 = candidate evidence only. C1, C5, C6 need the PREVIOUS stored value: `git show [LAST_REPORT_COMMIT]:"<path>"`; if that fails, they are unverifiable — never assume unchanged.
7. Intelligence raw material (System/Intelligence.md) — flag VERBATIM with source: money figures (→ Spend + L9) · performance metrics on delivered items (L12) · review/approval state of deliverables shipping inside 48h (L13) · reply-latency or attendance anomalies (L6). No judgment, no computation.

Do NOT read DMs, agency-internal Slack, or the calendar — the shared-surface agents cover them. Tasks are not read here.

Return the manifest schema. Account for EVERY surface and EVERY Surfaces.md channel with one explicit state — never silent: ✓ swept (N) / ✗ read-OK-empty / ⊘ read-FAILED (reason) / ⊘ not-swept-this-run (reason). read-FAILED is NOT empty. State which Slack tool worked.

Close with the condition block — all ten, in order, one state each:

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

Ten lines, always. A missing line = protocol-incomplete for [CLIENT].
```

### Shared-surface agents (same wave, `model: 'sonnet'`)

Total fanout = one full agent per active client + 1 light + 2 shared. If the count exceeds the concurrency cap, split into waves — never drop a client.

**shared-slack-dms**

```
You are the shared-surface agent (Slack-internal + DMs) for the report run on [TODAY].

Read EVERY agency-internal channel AND every DM in System/Surfaces.md ONCE, since [LAST_RUN_TS], and return material findings each TAGGED with the client(s) it touches. Per-client agents do not read these surfaces.

Active clients + people→client mapping: System/ClientRoster.md. last_run_ts: [LAST_RUN_TS] (convert to epoch). Slack tool rule: [SLACK_TOOL_RULE — primary, fallback, never an auth-gated server; report which worked].

1. Agency-internal channels — for EACH channel_id in the "Agency-internal" section of Surfaces.md, slack_read_channel with channel_id=<ID> + oldest=<epoch>. Read by ID, never slack_search_channels. Failed read: retry once, then ⊘ read-FAILED (reason); never search fallback; never record a failed read as empty.
2. DMs — for EACH user_id in the DM table, slack_read_channel with channel_id=<user_id> + oldest=<epoch>. NOT deferrable — material decisions land in DMs routinely.
3. Capture any <#CID|name> not in Surfaces.md → mention-harvest.

For every material item: item + source (channel/DM + permalink) + client tag(s); unclear → "unclear-client" bucket. Senior-tasking exception (System/CLAUDE.md §9): a directive from a senior stakeholder (roster list) naming the operator is a finding regardless of client. **Client asks:** any client-side account (e.g. a Slack Connect DM) @-mentioning the operator or asking anything of the agency → tagged finding AND a dedicated "Client asks" list (verbatim + timestamp).

Return the shared-surface manifest schema; every channel and DM with one explicit state. read-FAILED ≠ empty.
```

**shared-calendar**

```
You are the shared-calendar agent for the report run on [TODAY].

list_events on the primary calendar from [LAST_RUN_TS] through +7 days. For each event: title + start + attendees + client tag(s) (match against System/ClientRoster.md); unmatched → "internal/other". Return a flat tagged list and state the window read.
```

**Shared-surface manifest schema**

```
## Shared-surface manifest — run YYYY-MM-DD HH:MM

### Agency-internal channels — per Surfaces.md row
- [#channel — ✓ N msgs / ✗ read-OK-empty / ⊘ read-FAILED (reason)]

### DMs — per Surfaces.md row
- [Person — ✓ N / ✗ empty / ⊘ failed]

### Mention-harvest
- [<#CID|name> not in Surfaces.md] or "none"

### Tagged findings (routed to per-client buckets at merge)
- [client tag(s)] — finding — source permalink
- unclear-client: [finding — source — why ambiguous]

### Client asks
- [client] — verbatim — timestamp — permalink | "none"

### Calendar (from shared-calendar)
- [client tag(s) | internal/other] — title — start — attendees
```

### Manifest schema (each per-client agent)

```
## [CLIENT] manifest — run YYYY-MM-DD HH:MM

### Surfaces touched
- Obsidian: new meeting notes [paths] — per note: `transcript: present/absent — raw dialogue returned: yes/no` (present but not returned = protocol-incomplete); Deliverables.md last modified [date]; backtick annotations [file + line + text]
- Slack client channels: per Surfaces.md row — [#channel — ✓ N / ✗ read-OK-empty / ⊘ read-FAILED (reason) / ⊘ not-swept (reason)]; tool that worked: [name]
- Team Brain (clients/<slug>/): telegram [✓ N files (dates) / ✗ empty / ⊘ pull-off / ⊘ read-FAILED] · slack [same] · meetings [same] — registry state at dispatch: [on/stale/off] | n/a — no Brain
- Brain transcripts with no vault note: [paths + meeting] or "none"
- Mention-harvest: [new <#CID|name>] or "none"
- Inbox.md: [N bullets]
- (DMs / internal / calendar: shared manifests — never listed here)

### Client health (Deliverables.md clients only)
- Health: 🟢/🟡/🔴 — one-line read — signals: [last positive / last friction / open money loop / last client-side contact YYYY-MM-DD]; propose a ## Health update if changed
- Trajectory: block returned raw — contradicting evidence since as-of: [quote + source] or "none"

### Material findings
- [decision / state shift / blocker / capacity signal — with source]
- Card candidates: [hidden detail / what the client will raise next / grounded opening — source + so-what]

### Action-item candidates (raw)
- Entity: [proposed rewrite or Timeline append, with source]
- Deliverables: [proposed Scope / Contract / Delivery log / Notes update]
- Task candidates: [action as stated + who is named as owner + source] — no ownership judgment
- **Client asks (mandatory):** [every @-mention of the operator or client-authored request this run, verbatim + timestamp + permalink | "none"]

### Cross-client refs
- [item also relevant to another client — main thread dedups]

### Watchboard conditions — [CLIENT]
(ten lines)
```

### Merge step (main thread, before any report text)

1. **Receive manifests.** An agent that dies or returns unparseable output → re-dispatch once; then run its checklist inline or flag `protocol-incomplete: [client] — agent died, surfaces unswept`. A dead generation agent → generate its block inline, log the deviation.
2. **Coverage gate (blocking).** Every Surfaces.md channel, every DM, the calendar, one Brain row per active client (if a Brain is configured), the step-0 pull result and the `clients/index.md` read — each accounted for with one explicit state. Any `read-FAILED` row → re-read once by ID from the main thread before accepting it as a gap. Any still-unaccounted / failed / not-swept row → `protocol-incomplete: [surface] — [reason]`. A Brain row `off`/`stale` is accounted for only when the report names that client's Telegram as an open gap. Mention-harvested channels not in Surfaces.md → un-triaged gap. **No-channel assertion:** every active client appears in the Surfaces.md channel rows or on its "No Slack channel yet" list — neither = `protocol-incomplete: [client] — unregistered comms surface`. Scope the claim honestly: complete w.r.t. Surfaces.md as of `last_confirmed`.
3. **Note auto-fill, then the transcript gate (blocking).** Write the notes the agents' "Brain transcripts with no vault note" lists name (`System/CLAUDE.md` §9 — never overwriting; each named in the report). Then for every new note with a transcript, run the summary-vs-transcript diff from the raw dialogue. Raw dialogue missing → re-read or `protocol-incomplete: [note] — raw transcript missing`.
4. **Trajectory recompute + gate (blocking).** For every message-scoped client, recompute `## Trajectory` from the raw block + merged evidence. Changed or contradicted → rewrite, route to the Deliverables block; the run's messages use the recomputed state immediately. Fail loudly (`protocol-incomplete: [client] — trajectory [reason]` + `[confirm: trajectory stale]` in the message block) on: block missing · contradicted-but-unreconciled · `as-of` >30d · recompute skipped. `[confirm:]` markers inside a current block are not failures.
5. **Tag-routing.** Shared-surface findings → per-client buckets by tag (two tags → both buckets, logged once). Resolve "unclear-client" by roster + context; still unclear → most-likely client + a log flag. Per-client cross-refs dedup to one client by §9a precedence — flag-not-merge.
6. **Write the consolidated manifest** to `/System/Log.md`.
7. **Cross-client triggers** (`System/Intelligence.md` "Analysis triggers") fire from the merged view. Pool card candidates → `💡 Worth knowing` (max 4, ledger-deduped; rank, drop the rest).
8. **Ingest (Opus, `System/CLAUDE.md` §3).** Read `/Tasks.md` in full; extract every candidate from the raw manifests; reconcile; disposition; direct-write; log the ledger. **Client-ask ledger check (blocking):** every row of every "Client asks" list appears in the ledger, `not-a-task` included — one missing = `protocol-incomplete: client-ask dropped — [client] [timestamp]`. *(A client's budget question was once swept, claimed clean and never extracted — the read is not where an ask dies; extraction is.)*

**Sources rule:** Slack-derived items cite channel + permalink. Apply §9 attribution. Inbox-derived tasks get `✅ ADDED` appended to the source bullet (`/Inbox.md` clears only on `clear inbox`).

## Summary-vs-transcript diff

Mandatory when a note has both `### Meeting summary` and `### Transcript`; the main thread (Opus) runs it from the raw dialogue and the transcript gate blocks the report until done. A transcript-only note is still read in full (extract items + card candidates; nothing to diff).

1. Read the summary → action items as **list A**.
2. Read the transcript in full → items dialogue-by-dialogue with named owners as **list B**; note card candidates the summary skipped (quote + timestamp).
3. Diff: **both, same owner** → high confidence, route per §9 · **summary only** → low confidence, ask before routing · **transcript only** → surface explicitly, route per attribution · **owner mismatch** → transcript wins.
4. Triage table in the run's `/System/Log.md` entry: `| Item | In summary | In transcript | Owner (transcript) | Routing |`.
5. Route: yours → direct-write task (§3 Ingest) · someone else's → watch/intelligence · low-confidence → ask in chat.

## Generation agent prompts

Two parallel agents in one message after the report writes to `/Daily.md`, both `model: 'opus'`. Self-contained — brief like a colleague who just walked in.

**Entity Updates agent**

```
You are the Entity Updates agent for a report run on [TODAY].

Scan the merged per-client manifests + today's /Daily.md top entry for entity activity. Propose Current Understanding rewrites + Timeline appends per System/CLAUDE.md §5. Output an Entity Updates block per System/Templates.md "Proposal block formats" (### People / ### Companies / ### Current Understanding rewrites / ### New entities).

Inputs attached: today's report entry; this run's merged manifests (/System/Log.md scope record). Read on demand: /People/, /Companies/, cited meeting notes and Slack permalinks.

Rules: notability gate (explicit ask, or 3+ mentions across distinct sources with material signal) · never fabricate wiki-links — missing target → flag for plain-text fallback · every [[Name]] must resolve in /People/, /Companies/ or a meeting note · resolve every name against the FULL alias table in System/CLAUDE.md §5, read at run time · Timeline append-only, newest first, dated, sourced; skip noise · Current Understanding rewrite only on material change, bumping last_verified.
```

**Deliverables Updates agent**

```
You are the Deliverables Updates agent for a report run on [TODAY].

Scan the merged manifests + today's /Daily.md entry for delivery events, scope shifts, KPI changes and out-of-scope work. Propose per-client /[Client]/Deliverables/Deliverables.md updates per System/CLAUDE.md §8; output a Deliverables Updates block per System/Templates.md "Proposal block formats", grouped per client with target path + change.

Inputs attached: today's report entry; merged manifests. Read on demand: each active client's Deliverables.md (derive the list from System/ClientRoster.md Status; [Agency internal] has none).

Routing: delivery → Delivery log row (Date, Deliverable, Source) · out-of-scope → Delivery log with (+) · recurring-scope change → Scope · contract / KPI / retainer / cycle → Contract & terms · invoice / blocker → Notes · account-direction change → ## Trajectory (the main thread usually recomputed it at merge step 4 — don't duplicate). Ambiguity → ask, don't guess. Friday runs: additionally open each active Deliverables.md, eyeball vs prior week, propose drift; same item unresolved 2+ Fridays → flag for Vault hygiene.
```
