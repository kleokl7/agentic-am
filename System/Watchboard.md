# Watchboard — what earns a line in the daily brief

`last_tuned: YYYY-MM-DD` · `tuned_by: [YOUR NAME]` · rulebook v1

> The threshold rows, the rulebook-gap entry and the validation table below are a **fictional worked example** (clients **Acme Protocol** and **Nova**, contact **Dana**, leadership **Sam**). Replace them with your own portfolio; keep the conditions and the rules.

The daily brief reports **exceptions only**. This file defines what counts as an exception: ten standard conditions that apply to every client, plus a small per-client threshold table. A run tests every condition against every active client. **Only the trips get written.** Everything else is silence — and the coverage footer proves the silence was real.

Report *shape* lives in `System/Templates.md` ("Daily section skeleton"). This file is *what to report*. Keep them separate: the shape rarely changes, the thresholds change most Fridays.

## Why this file exists

Measured against the format it replaced (a daily client-state table plus prose moves):

- **Zero engagement.** Every commit touching `/Daily.md` over six weeks was a report-write. The reader never edited it once. The `⚖️` answer slots — the format's only designed input — were never filled.
- **The client table repeated the task board.** 8 of 11 rows shared 75–100% of their content words with open tasks in `/Tasks.md`. The largest block on the page told the reader what they already had open.
- **The rules were already strict and the output still failed.** The kill list ran to 21 items, and item 1 said reports must add a layer above the task board. A 22nd rule was not the fix. The state section had to go.
- **If your team runs a shared brain, it already writes cross-client state nightly** (a daily agency snapshot, better sourced than a copy in the brief). The vault's table duplicated two surfaces, not one.

The design draws on management-by-exception reporting (report deviations, stay quiet otherwise), military CCIR practice (name the critical facts **in advance**; only a change gets reported), and Endsley's situational-awareness model (a brief earns its place at Level 3 — projection — not Level 1, which the board already covers).

## How a report run uses this file

1. Load this file at the start of any report trigger (daily / Update / Monday / Friday).
2. For each `active` client, resolve its threshold row below.
3. Each per-client fanout agent returns, per condition, one of: **tripped** (+ evidence) / **not tripped** / **unverifiable** (+ reason). Judgement-flagged conditions (C7) return *candidates*; the main thread decides.
4. The main thread ranks trips by severity, writes only the trips, and computes the coverage footer from the manifests.
5. A condition that could not be evaluated is **never** reported as quiet. It goes in the footer as unverifiable.

**Previous values come from git, not from a state file.** Conditions C1, C5 and C6 compare against the last report run-commit: `git show <last-report-commit>:"<path>"`. Every run commits, so the history is the state store. No new bookkeeping file, and no chance of the store drifting from the truth.

## The ten conditions

| # | Name | Trips when | Default |
|---|---|---|---|
| C1 | **Date moved or passed** | A stored date changed since the last report, or a stored date is ≤ today with no recorded outcome | 🟡 → 🔴 inside 7 days or money-bearing |
| C2 | **Money state changed** | An invoice, refund, payment or unspent budget changed state, or is at risk with a date | 🔴 |
| C3 | **Client silence** | `today − last client-side contact` > the client's silence limit | 🟡 → 🔴 at 2× |
| C4 | **Blocker aged** | An open blocker is older than the client's blocker limit | 🟡 → 🔴 at 2× |
| C5 | **Health colour changed** | The `## Health` colour differs from the last report | 🟡 → 🔴 on a drop to red |
| C6 | **Trajectory arc changed** | The `## Trajectory` arc differs from the last report | 🟡 → 🔴 on at-risk / winding-down |
| C7 | **Authority or scope changed** | A new decision-maker, a scope reversal, a contact departure, or an approval route change | 🔴 |
| C8 | **Delivery slipped** | A committed deliverable ETA passed with no Delivery-log row | 🟡 → 🔴 if client-visible or slipped twice |
| C9 | **Client waiting on you** | The newest unanswered client-side message is older than the reply limit | 🔴 |
| C10 | **Coverage broke** | A meeting has no note, a surface read failed, a shared-brain pull is stale/off, or an agent skipped a surface | 🟡, never silent |

### Condition detail

**C1 — Date moved or passed.** Reads `Deliverables.md` Scope / Contract & terms / Notes / Trajectory, plus `📅` on `#deliverable` tasks. This absorbs the §8 stale-fact guard: a passed date still written in the future tense is a trip, not a lint offence. A contract end inside 7 days is always 🔴.

**C2 — Money state changed.** Reads Contract & terms, Notes, and the swept comms surfaces for invoice / refund / payment / budget language. Any movement trips, including *no* movement past a due date. Money is the one condition with no quiet tier.

**C3 — Client silence.** Reads the absolute `last client-side contact` date in `## Health`. Relative phrases are banned in that block (§8) precisely so this condition can compute. A client with no stored contact date is **unverifiable**, not quiet.

**C4 — Blocker aged.** Reads `#waiting` tasks, `[>]` tasks, and blockers named in Deliverables Notes. Age runs from the blocker's first appearance, which is what the `(dN)` counters already track.

**C5 / C6 — Health and Trajectory changes.** Mechanical diff against the last report commit. The *value* is never re-judged in the brief — it is quoted from the client's file, per the existing Health rule.

**C7 — Authority or scope changed.** The one judgement-assisted condition. Agents return candidate evidence; the main thread (the strongest available model) decides whether it trips. Bias toward tripping: a missed authority change is expensive, a false one costs three lines.

**C8 — Delivery slipped.** Pairs with the §4 delivery-row-at-sweep rule. If a delivery landed, the row exists; if the ETA passed and no row exists, either it slipped or the log is wrong. Both are worth a line.

**C9 — Client waiting on you.** Reads client-side channels (client Slack channels, shared-brain Telegram pulls) for the newest message with no agency-side reply after it. Default reply limit is 2 days. This is the condition that catches a client contact waiting a week on a ping in a channel nobody owns.

**C10 — Coverage broke.** Computed from the fanout manifests and the surface registry, not from client material. It is the condition that makes the other nine trustworthy, so it **fires even on an otherwise silent day**.

## Severity

Two tiers plus a projection line. No third tier — a middle bucket becomes a dumping ground.

- 🔴 **Act today.** Money at risk, a date inside 48 hours, a client waiting past the limit, an authority change, or any 🟡 at 2× its threshold.
- 🟡 **Watch.** Tripped, real, not today's problem.
- **Your day.** Dated events inside the next 7 days, a vertical timeline, one dated line per event. This is the projection layer, and it is the part the task board cannot give you.

**Decisions escalate on their own.** An unanswered `⚖️` raises severity with age: 🟡 at 7 days, 🔴 at 14, and at 21 it trips in its own right naming what it now blocks. No nagging prose — the severity does the work. Your answer may arrive in chat instead of the backtick slot; either way the next run harvests it.

## Per-client thresholds

Three numbers per client. **Silence** = days without client-side contact before C3 trips. **Blocker** = days before C4 trips. **Reply** = days an unanswered client message may sit before C9 trips. `off` means the condition does not apply to this client.

Derive each row from the client's contracted cadence when you add it. Confirm on the first Friday tuning pass.

**Tier defaults** (start here, then tune):

| Tier | Silence | Blocker | Reply | When |
|---|---|---|---|---|
| **Lead** (you are AM/PM of record) | 3–5 | 5–7 | 2 | Weekly or more frequent client cadence, you own the relationship |
| **Non-lead** (support / on-call / single-deliverable) | 7 | 10 | 3 | Someone else leads; you contribute inside their lead |
| **Parked** (`standby` / `idle`, arc `paused`) | 7 | 5 | 2 | Keeps lead-ish limits on purpose — see the parked-account rule below |
| **Internal** | off | 7 | off | The agency itself; C3/C9 do not apply |
| **`blocked-unsigned`** | off | 5 | off | No readable client-side surface yet; the live blocker *is* the stop-work and should keep firing |

**Example rows (replace):**

| Client | Cadence | Silence | Blocker | Reply | Note |
|---|---|---|---|---|---|
| **[Agency internal]** | internal | off | 7 | off | Internal ops; C3/C9 do not apply |
| **Acme Protocol** | weekly sync, Fri | 3 | 5 | 2 | Lead tier — you are AM of record (Alex co-leads Mon–Thu). Client-side voice is Dana. Telegram unmapped → C9 partly unverifiable until the shared-brain slug lands |
| **Nova** | 3 workstream calls | 5 | 7 | 2 | Lead tier — PM role, full project visibility |
| **[Client C]** | **blocked-unsigned** | off | 5 | off | **C3 and C9 are `off` because there is no readable client-side surface** — the internal channel is agency-only and the external channel's `channel_id` is unharvested; a silence limit against a channel nobody reads would manufacture a fake trip every day. **Blocker stays tight at 5.** Revisit the moment the contract lands or the external channel is registered |

**Thresholds follow the role, not the client.** When an account changes hands and you drop to support, its limits move to the non-lead tier (`7 / 10 / 3`) in the same edit. Lead-tier limits on someone else's account do not protect anything — they fire every day on work you are not doing, and a condition that fires every day is one you stop reading. **The reverse also holds:** if you take an account back, tighten the limits in the same breath.

**A parked account keeps its thresholds and its agent.** When a client's arc goes `paused`, its limits stay at the parked tier — never `30 / off / off`. Demoting a parked client's monitoring is what lets a re-engagement sit unseen: under `off` thresholds nothing can trip, and a `red-accepted` block's own resurfacing trigger ("the client re-engages") has no mechanism reading it. **Report silence is bought with `red-accepted:` in the client's Health block, never by loosening a threshold or dropping the sweep.**

**When you archive a client, remove its row in the same edit — and name where its dated items go.** A row removed while it is actively tripping (a live money item, a client-visible date, a term end with no review point) is a handover of open loops, not bookkeeping: each dated item loses its threshold, and the run must say who now watches it (`System/Index.md` + the roster's archived block). A row that had gone permanently `unverifiable` (a dead pull, an unreadable channel) is the opposite case — removing the client removes the gap, and the footer gets cleaner.

**A client absent from this table is a lint failure, not a default.** Adding a client to `ClientRoster.md` without a threshold row means its conditions silently never trip.

## The coverage footer

Every entry ends with one line, and it is not optional:

> Checked 3 of 3 clients, 28 of 30 conditions. 2 unverifiable (Acme Protocol, Nova — detail in the log). Ledger: 1 offered, 0 repeats blocked.

**The full per-condition detail (which condition, why it could not be tested) is a required part of the run's `/System/Log.md` entry** — it lives with the machine so the report stays readable. The machine detail is never dropped.

Without it, "2 of 3 quiet" is indistinguishable from a broken run. This is the same silent-failure doctrine the rest of the vault runs on: a condition that could not be tested reports as untested. **A saved entry with no coverage footer is `protocol-incomplete`.**

## Friday tuning

Runs inside the existing Friday pass, alongside the Surfaces registry confirmation.

1. Count trips per condition over the week.
2. **A condition that fired every day on the same client is mis-set** — either raise the threshold or fix the underlying fact.
3. **A condition that never fired anywhere in three weeks** is either dead or set too loose. Say which.
4. Confirm the threshold table against any cadence that changed.
5. Bump `last_tuned`.

Untuned for more than 14 days = a lint flag. Thresholds that no one revisits are how exception reporting turns back into noise.

## Rulebook gaps — the learning loop

**Anything the ten conditions miss becomes condition eleven.**

When a material event surfaces late — found in a transcript, raised by a client, noticed in hindsight — the run asks whether any condition should have caught it. If none would have, write the gap here with its date and the event, and propose the new condition. This list is the record of what the rulebook learned. **A proposed condition stays `Not yet implemented` until you accept it on a Friday tuning pass** — the run never promotes its own proposal.

Two gap shapes recur often enough to look for on purpose: a **dormant account waking up** (the example below), and an **unanswered material question** — something with legal, financial or contractual consequence asked on a swept surface and never answered. C1 needs a stored date, C2 needs money to move, C7 needs an authority change, C4 needs the blocker to be *recorded* as a blocker; an unanswered question is none of those and is more dangerous than most trips.

*(Example entry — delete:)*

| Found | Event | Condition added |
|---|---|---|
| 2026-06-24 | **[[Nova]] reactivated and the rulebook could not see it.** A partner-side call four days earlier opened a new scope with a nomination deadline the same week. Nova sat at `idle`, so it drew a shallow light-tier sweep and thresholds of `30 / off / off`. **Under those thresholds nothing could have tripped.** The `red-accepted` block's own resurfacing trigger ("the client re-engages") existed and no mechanism read it. | **Proposed C12 — Dormant account woke up.** Trips when a `standby` / `idle` / `paused` client shows any client-side or partner-side activity, **regardless of that client's thresholds**. A parked account's whole risk is that nobody is watching it. **Not yet implemented — your call on the Friday tuning pass.** |

## Validation — run v1 against your own last 30 days

Before you trust the set, and again whenever you add a condition, prove it against reality rather than intuition:

1. **List every material event** from the last 30 days across every surface you sweep — dates that moved, money that moved, silences, blockers, health and arc changes, people who left or arrived, deliveries that slipped, clients who waited, meetings with no note. Pull them from `/Daily.md`, `/System/Log.md`, the Delivery logs and the swept channels; do not work from memory.
2. **Map each event to the condition that would have caught it.** One event may map to two (a contract end with an unspent budget is C1 + C2).
3. **Any event that maps to nothing goes into "Rulebook gaps"** with a proposed condition. The set ships only when every event maps.
4. **Re-run the exercise on the first Friday tuning pass**, then whenever a condition is added or a client changes tier.

*(Example table — the shape, using the fictional book; delete:)*

| Event | Condition |
|---|---|
| Acme term end recorded as two different dates in the vault and the shared brain | C1 |
| Acme clipping-spend line still unconfirmed in the contract past the first invoice | C2 |
| Nova: no client reply in 10 days | C3 |
| Acme: design access request open 8 days | C4 |
| Acme health 🟢 → 🟡 after a missed sync | C5 |
| Nova arc → `paused` | C6 |
| Nova names a new decision-maker who reverses the scope | C7 |
| Acme launch KOL list not locked on its recorded date, no Delivery-log row | C8 |
| Dana waited 4 days for a reply in `#acme-internal` | C9 |
| A Nova meeting note existed only in the shared brain; an Acme channel was never read | C10 |
