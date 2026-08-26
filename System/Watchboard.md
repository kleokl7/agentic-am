# Watchboard — what earns a line in the daily brief

`last_tuned: YYYY-MM-DD` · `tuned_by: [YOUR NAME]` · rulebook v1

> The threshold rows and the rulebook-gap entries below are a **fictional worked example** (clients **Acme Protocol** and **Nova**, contact **Dana**, leadership **Sam**). Replace them with your own portfolio; keep the conditions and the rules.

The daily brief reports **exceptions only**. This file defines what counts: ten conditions applied to every client, plus a per-client threshold table. A run tests every condition against every active client; only the trips get written, and the coverage footer proves the silence was real. Report *shape* → `System/Templates.md` "Daily section skeleton"; this file is *what to report*.

*(Origin: the client-state table this replaced took zero edits from its reader in six weeks and repeated the task board in 8 of 11 rows. Management-by-exception + CCIR: name the critical facts in advance; only a change gets reported.)*

## How a report run uses this file

1. Load on any report trigger. For each `active` client, resolve its threshold row.
2. Each per-client agent returns, per condition: **tripped** (+ evidence) / **clear** / **unverifiable** (+ reason). C7 returns candidates; the main thread decides.
3. The main thread ranks trips by severity, writes only the trips, and computes the coverage footer from the manifests.
4. A condition that could not be evaluated is **never** reported as quiet — it goes in the footer as unverifiable.

**Previous values come from git, not a state file.** C1, C5, C6 compare against the last report run-commit: `git show <commit>:"<path>"`. Every run commits, so history is the state store.

## The ten conditions

| # | Name | Trips when | Default |
|---|---|---|---|
| C1 | **Date moved or passed** | A stored date changed since the last report, or a stored date is ≤ today with no recorded outcome | 🟡 → 🔴 inside 7 days or money-bearing |
| C2 | **Money state changed** | An invoice, refund, payment or unspent budget changed state, or is at risk with a date | 🔴 |
| C3 | **Client silence** | `today − last client-side contact` > the client's silence limit | 🟡 → 🔴 at 2× |
| C4 | **Blocker aged** | An open blocker is older than the client's blocker limit | 🟡 → 🔴 at 2× |
| C5 | **Health colour changed** | `## Health` colour differs from the last report | 🟡 → 🔴 on a drop to red |
| C6 | **Trajectory arc changed** | `## Trajectory` arc differs from the last report | 🟡 → 🔴 on at-risk / winding-down |
| C7 | **Authority or scope changed** | New decision-maker, scope reversal, contact departure, approval-route change | 🔴 |
| C8 | **Delivery slipped** | A committed ETA passed with no Delivery-log row | 🟡 → 🔴 if client-visible or slipped twice |
| C9 | **Client waiting on you** | Newest unanswered client-side message older than the reply limit | 🔴 |
| C10 | **Coverage broke** | A meeting has no note, a surface read failed, a Brain pull is stale/off, an agent skipped a surface | 🟡, never silent |

**Detail.** C1 reads Scope / Contract & terms / Notes / Trajectory + `📅` on `#deliverable` tasks; it absorbs the §8 stale-fact guard, and a contract end inside 7 days is always 🔴. C2 reads Contract, Notes and the swept comms for invoice / refund / payment / budget language — no movement past a due date also trips; money has no quiet tier. C3 reads the absolute `Last client-side contact` date in `## Health`; no stored date = unverifiable, not quiet. C4 reads `#waiting` tasks, `[>]` tasks and blockers in Notes; age runs from first appearance. C5/C6 are a mechanical diff against the last report commit; the value is quoted, never re-judged. C7 is the one judgment-assisted condition — bias toward tripping (a missed authority change is expensive, a false one costs three lines). C8 pairs with the sweep-time delivery row: ETA passed and no row = slipped, or the log is wrong; both earn a line. C9 reads client-side channels (client Slack, Brain Telegram) for the newest message with no agency reply after it. C10 is computed from the manifests and the Brain registry; it is what makes the other nine trustworthy, so it fires even on a silent day.

## Severity

Two tiers plus a projection line — no middle bucket.

- 🔴 **Act today** — money at risk, a date inside 48h, a client waiting past the limit, an authority change, or any 🟡 at 2× its threshold.
- 🟡 **Watch** — tripped, real, not today's problem.
- **Your day** — dated events inside 7 days, one line each; the projection layer the task board cannot give you.

**Decisions escalate on their own:** an unanswered `⚖️` is 🟡 at 7 days, 🔴 at 14, and at 21 trips in its own right naming what it blocks. No nagging prose. Answers may land in chat instead of the backtick; either way the next run harvests them.

## Per-client thresholds

**Silence** = days without client-side contact before C3 · **Blocker** = days before C4 · **Reply** = days an unanswered client message may sit before C9. `off` = the condition does not apply.

| Client | Cadence | Silence | Blocker | Reply | Note |
|---|---|---|---|---|---|
| **[Agency internal]** | internal | off | 7 | off | C3/C9 do not apply |
| **Acme Protocol** | weekly, Tue | 3 | 5 | 2 | Lead tier. If the client's Telegram is unmapped, C9 is verifiable only through the client-side Slack channel — say so |
| **Nova** | 3 workstream calls | 5 | 7 | 2 | PM account |
| **[an account you support]** | weekly | 7 | 10 | 3 | Non-lead tier — someone else leads; you contribute inside their lead |
| **[a parked account]** | parked YYYY-MM-DD | 7 | 5 | 2 | Live thresholds kept on purpose — idle limits (`30 / off / off`) let a re-engagement pass unseen |
| **[a blocked-unsigned account]** | blocked-unsigned | 7 | 5 | 3 | Non-lead limits while the block stands. C3/C9 are measurable only once a client-side channel is readable — until then `off`, and say so in the footer. Blocker stays tight: the live blocker *is* the stop-work |
| **[Client C]** | standby | off | off | off | Light sweep only |

*When a client archives, remove its row in the same edit and note here what its row was tripping on at removal and where those loops went (an archive that removes an actively-tripping row costs real visibility — say so).*

**Thresholds follow the role, not the client.** When you drop to support on an account, its limits move to the non-lead tier (`7 / 10 / 3`) in the same edit — lead-tier limits on someone else's account fire every day on work you are not doing, and a condition that fires every day is one you stop reading. If you take an account back, tighten in the same breath.

**A parked account keeps its thresholds and its agent.** Report silence is bought with `red-accepted:` in the Health block, never by loosening a threshold or dropping the sweep.

**A client absent from this table is a lint failure, not a default** — its conditions would silently never trip.

## The coverage footer

Every entry ends with one line: *Checked 4 of 4 clients, 38 of 40 conditions. 2 unverifiable (Acme Protocol, Nova — detail in the log). Ledger: 2 offered.* The per-condition detail (which, why) is a required part of the run's `/System/Log.md` entry. Without the footer, "3 of 4 quiet" is indistinguishable from a broken run. **A saved entry with no footer is `protocol-incomplete`.**

## Friday tuning

Inside the Friday pass, alongside the Surfaces registry confirmation:

1. Count trips per condition over the week.
2. A condition that fired every day on the same client is mis-set — raise the threshold or fix the underlying fact.
3. A condition that never fired anywhere in three weeks is dead or too loose — say which.
4. Confirm the table against any cadence that changed.
5. Bump `last_tuned`. Untuned >14 days = a lint flag.

## Rulebook gaps — the learning loop

Anything the ten conditions miss becomes condition eleven. When a material event surfaces late, ask whether any condition should have caught it; if none would, record the gap and propose the condition. Two gaps found in a real deployment, kept as worked examples:

| Found | Event | Proposed condition |
|---|---|---|
| YYYY-MM-DD | **An unanswered legal question.** A creator asked the agency's KOL manager whether the client's product was legal in a target market; nobody answered; nineteen days later the agency was running creators, publications and SEO into that market on top of it. C1 needs a stored date, C2 money movement, C7 an authority change, C4 a *recorded* blocker — an unanswered legal question is none of those, and more dangerous than most trips. | **C11 — Unanswered material question.** Trips when a question with legal, financial or contractual consequence sits on any swept surface with no recorded answer past the client's blocker limit. *Not yet implemented — your call at a Friday tuning pass.* |
| YYYY-MM-DD | **A dormant account woke up unseen.** A partner-side call opened a paid scope with a deadline four days out while the client sat at `idle` with `30 / off / off`; nothing could trip. | **C12 — Dormant account woke up.** Trips when a `standby` / `idle` / `paused` client shows any client- or partner-side activity, regardless of thresholds. *Not yet implemented.* |

*Validate the set whenever a condition is added: list every material event of the last two weeks and map each to a condition. An event no condition catches is the next row of this table.*
