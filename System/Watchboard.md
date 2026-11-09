# Watchboard — what earns a line

`last_tuned: 2026-06-24` · `tuned_by: [YOUR NAME]` · rulebook v2

> The rulebook-gap rows below are **worked examples** retold from a real deployment, with the client details removed. Keep the conditions and the rules; your own gaps replace the rows.

The sync reports exceptions only. Ten conditions are tested against every active client's thresholds (its roster row). A trip becomes a board move or a Brief line (`System/CLAUDE.md` §7); the coverage line proves the silence was real. *(Origin: the client-state table this replaced took zero edits from its reader in six weeks and repeated the task board in most of its rows.)*

## How a sync uses this file

1. Load on any sync. Thresholds come from `System/ClientRoster.md` (Silence / Blocker / Reply; `off` = the condition does not apply).
2. Each per-client agent returns, per condition: **tripped** + evidence / **clear** / **unverifiable** + reason. C7 returns candidates; the main thread decides.
3. The main thread ranks trips by severity, routes each per `System/CLAUDE.md` §7, and computes the coverage line from the manifests.
4. A condition that could not be evaluated is never quiet; it goes in the coverage line as unverifiable.

**Previous values come from git, not a state file.** C1, C5, C6 compare against the last sync's run-commit: `git show <commit>:"<path>"`.

## The ten conditions

| # | Name | Trips when | Default |
|---|---|---|---|
| C1 | **Date moved or passed** | A stored date changed since the last sync, or a stored date is ≤ today with no recorded outcome | 🟡 → 🔴 inside 7 days or money-bearing |
| C2 | **Money state changed** | An invoice, refund, payment or held budget changed state, or is at risk with a date | 🔴 |
| C3 | **Client silence** | `today − last client-side contact` > the silence limit | 🟡 → 🔴 at 2× |
| C4 | **Blocker aged** | An open blocker is older than the blocker limit | 🟡 → 🔴 at 2× |
| C5 | **Health colour changed** | `## Health` colour differs from the last sync | 🟡 → 🔴 on a drop to red |
| C6 | **Trajectory arc changed** | `## Trajectory` arc differs from the last sync | 🟡 → 🔴 on at-risk / winding-down |
| C7 | **Authority or scope changed** | New decision-maker, scope reversal, contact departure, approval-route change | 🔴 |
| C8 | **Delivery slipped** | A committed ETA passed with no Delivery-log row | 🟡 → 🔴 if client-visible or slipped twice |
| C9 | **Client waiting on you** | Newest unanswered client-side message older than the reply limit | 🔴 |
| C10 | **Coverage broke** | A meeting has no note, a surface read failed, a registered Telegram chat was not read, an agent skipped a surface, a client-brain push failed | 🟡, never silent |

**Detail.** C1 reads Scope / Contract & terms / Notes / Trajectory + `📅` on `#deliverable` tasks; it absorbs the §8 stale-fact guard; a contract end inside 7 days is always 🔴. C2 reads Contract, Notes and the swept comms for invoice / refund / payment / budget language; no movement past a due date also trips; money has no quiet tier. C3 reads the absolute `Last client-side contact` date in `## Health`; no stored date = unverifiable. **Client-side contact counts a reply inside an older thread and a message in a client Telegram chat** (a top-level Slack read once missed an in-thread reply and would have scored a live client as six days silent).

C4 reads `#waiting` tasks, `[>]` tasks, blockers in Notes, **`[confirm:]` markers, and any unanswered question with legal, financial or contractual consequence**; age runs from first appearance. **A `[confirm:]` marker is edge-triggered:** it trips C4 only on the sync where its age crosses the blocker limit (🟡) or 2× the limit (🔴); between crossings it is carried, and the Log counts it (`carried open questions: N`). Its age is the `git blame` date of its line. The main thread computes it with `.scripts/confirm_ages.py`, never the agents (agents read "crossed since the last sync" as "older than the limit"). `#waiting`, `[>]` and Notes blockers stay level-triggered. (Why edge-triggered: once every client carried a dozen money or contract markers past the limit, a level trigger fired every day whatever the threshold.) **A `[confirm:]` marker older than 3× the blocker limit retires:** the sync rewrites it to `[unconfirmed since YYYY-MM-DD: …]` (the `git blame` date of its line, a conservative floor) and opens one `Decide:` task per client — keep chasing or drop the N unconfirmed facts — which carries them from then on. A retired marker never trips C4; a later fact that confirms or kills it replaces it.

C5 / C6 are a mechanical diff against the last sync commit; the value is quoted, never re-judged. C7 is the one judgment-assisted condition: bias toward tripping (a missed authority change is expensive, a false one costs a line). C8 pairs with the sweep-time delivery row: ETA passed and no row = slipped, or the log is wrong; both earn a line. C9 reads client-side channels (client Slack, client Telegram) for the newest message with no agency reply after it; the same thread rule as C3 applies. C10 is computed from the manifests, the Telegram read and the client-brain push results (each only where its module is on); it fires even on a silent day.

## Severity

- 🔴 **Act today** — money at risk, a date inside 48h, a client waiting past the limit, an authority change, or any 🟡 at 2× its threshold.
- 🟡 **Watch** — tripped, real, not today's problem.

A trip that has a task behind it lives on the task; a trip with nothing to do is one Brief line. Decisions escalate as `Decide:` tasks by overdue age (`System/CLAUDE.md` §3), not here.

## New and carried

A sync can count two dozen trips while almost nothing changed: most are the same blockers as on the day before. A count that reads the same every day carries no signal.

- A trip is **new** when the previous sweep entry in the Log shows that condition `clear` for that client, or shows it one colour lower (🟡 → 🔴). The main thread reads this from the previous entry's per-client condition line. No previous line (the first sync, or the first after an idle gap) → every trip is new.
- On every later sync the trip is **carried**. It stays on its task; bullet 1 keeps its age. It takes no Brief line and cannot be the first action, unless a date inside 48 hours makes it today's problem (that is a rise to 🔴, so it is new again).
- The Brief header and the Log count both: `N new alarms · N carried`.
- A carried 🔴 with no task behind it is a hole: give it a task or a `red-accepted:` line. It never rides along silently.

## Thresholds

Live on the roster row (`System/ClientRoster.md`). Tiers: **lead 3 / 5 / 2 · non-lead 7 / 10 / 3 · internal off / 7 / off** (silence / blocker / reply, days). **Thresholds follow the role, not the client:** retier in the same edit as a role change; lead-tier limits on someone else's account fire every day on work you are not doing, and a condition that fires every day is one you stop reading. **A parked account keeps its thresholds and its agent.** Silence is bought with `red-accepted:` in Health, never by loosening a threshold. An active row with no thresholds is a lint failure, not a default.

## The coverage line

Every Brief ends with one line: *Checked 4 of 4 clients, 38 of 40 conditions. 2 unverifiable (Nova). Ledger: 1 offered, 1 repeat blocked.* The per-condition detail (which, why) goes in the Log entry. Without the line, a header that says `quiet` cannot be told apart from a broken run.

## Friday tuning

Inside the Friday sync, alongside the Surfaces registry confirmation:

1. Count new and carried trips per condition over the week (from the trailing sweep entries in `/System/Log.md`).
2. A condition carried every day of the week on the same client needs a decision in this pass, written down, never "no rule change": close the task behind it, set a date on it, get the `red-accepted:` decided, or raise the threshold. A client-owed blocker (the client holds the next step) gets a dated nudge task or a `Decide:` (keep chasing or drop).
3. A condition that never fired anywhere in three weeks is dead or too loose; say which.
4. Confirm the roster thresholds against any cadence or role that changed.
5. Bump `last_tuned`. Untuned >14 days = a lint flag.

The pass's findings go in that run's Log entry, not in this file.

## Rulebook gaps — the learning loop

Anything the ten conditions miss becomes a proposal. When a material event surfaces late, ask whether any condition should have caught it; if none would, record the gap here and propose the condition at the next Friday pass.

| Found | Event | Result |
|---|---|---|
| month 1 | **Unanswered material questions** on one account (legal in a target market? which entity signs? which licence?): four instances, none caught, since C4 needed a recorded blocker | **Folded into C4.** A `[confirm:]` or an unanswered legal / financial / contractual question past the blocker limit is a blocker. |
| month 1 | **A parked account woke up unseen** under idle thresholds (`30 / off / off`): a partner-side call opened paid scope with a deadline days out | **Closed.** Parked accounts keep live thresholds and their agent. |
| month 2 | **C4 fired on every client every day:** dozens of `[confirm:]` markers per file, none ever expired, so the alarm read like a backlog report | **Retire rule.** A marker past 3× the blocker limit becomes `[unconfirmed since …]` + one `Decide:` task per client. |
| month 3 | **Two dozen trips a day, nearly all carried:** the same client-owed blockers tripped each morning, the Brief header read the same daily, and a Friday pass wrote "no rule change" | **New and carried.** Only a new trip earns a Brief line; the header counts new alarms; the Friday pass must decide every all-week carry. |

Validate the set whenever a condition changes: list every material event of the last two weeks and map each to a condition. An event no condition catches is the next row of this table.
