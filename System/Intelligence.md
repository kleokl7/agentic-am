# Intelligence — the judgment layer of the sync

v2 · load on every sync with `System/Watchboard.md`, `System/Templates.md`, `System/Advice ledger.md`

The Watchboard keeps the sync **honest** (nothing slips silently). This file makes it **useful**: fourteen lenses that capture what an account manager actually wants from a brief — *"100% focus on intelligence rather than just a different place to list tasks."* Alarms detect state; lenses produce judgment. Output: **💡 lines in the Brief, max 2 per sync**, fuller sections in the weekly digest, every line deduped against the ledger.

## The fourteen lenses

| # | Lens | What it looks for | Main sources |
|---|---|---|---|
| L1 | **Client value / idea transfer** | A playbook another client already ran that fits this one now; a best practice, platform change or market observation the client would thank you for | Cross-client vault notes and Delivery logs; industry watch |
| L2 | **Unblock advice** | Any blocked item with a route out: different owner, smaller version, forcing deadline | C4 trips, `[>]` / `#waiting` tasks, Deliverables Notes |
| L3 | **AM coaching + delivery excellence** | Where account handling can improve; where a delivery needs reinforcement | Transcripts, client replies, the weekly pattern |
| L4 | **Deliverables on track** | C8 covers the alarm; the lens adds the pattern: the same deliverable slipping twice is coaching material | C8 history, Delivery log |
| L5 | **Upsell, or free value instead** | A named client need mapping to an agency capability. Give it free when small; pitch only when substantial. Max 1 upsell line per client per week | Transcripts, client chats, `#upsell` evidence |
| L6 | **Red flags (soft signals)** | Reply latency doubling, the decision-maker skipping two calls, tone cooling, a competitor named warmly (hard events are C1 / C2 / C5 / C6 / C7) | Client chats, attendance, reply timing |
| L7 | **Deadline discipline** | The look-ahead C1 / C8 lack: an important date nobody is preparing for | Calendar, Scope, the Brief's day line |
| L8 | **Procrastination call-out** | A task rolled 3+ times with no blocker note; a small send / reply / ping task >7 days old; a push annotation whose stated condition has passed. Named plainly, never moralised | `/Tasks.md` git history, backticks |
| L9 | **Spend awareness** | External costs + held budgets per account: what moved, what is unreconciled, what sits idle | `## Spend` blocks, money mentions |
| L10 | **Exec ping** | An item above AM authority (pricing, contract terms, legal), or a blocker with an exec 3+ days. The line names the person and drafts the one-line ping | All surfaces; the senior list (roster "Team routing") |
| L11 | **Call prep** | On a day with client calls: one line per call, the thing to raise before they do | shared-calendar manifest + client state |
| L12 | **Win amplification** | A deliverable performed → share it with the client the same day (free value) + park as case-study material | Metrics in sweeps, dashboards |
| L13 | **Quality gate** | A visible deliverable shipping inside 48h with review risk: unreviewed, unverified claims, brand rules unchecked | Deliverable state, approval threads |
| L14 | **Renewal runway** | 60 days before any contract end: assemble the renewal case (value delivered, numbers, what to send). Escalates at 30 | Contract dates, Delivery log |

**Trips vs 💡:** a 💡 never restates a trip. If a condition fired, the task or the trip line carries the action; the 💡 is only what the lens adds. L2 is the designed exception: its advice goes into bullet 1 of the task it serves.

## The 💡 line

```
💡 **[[Client]] · lens-tag** — the observation, evidence-anchored → the move. *(#N)*
```

- **Max 2 per sync**, ranked by leverage, not recency; a line that can only run today outranks one that keeps. One per client unless something exceptional fires twice.
- **Plain words, 280 characters or fewer** (Templates "The Brief"): name the place (`the client group`, `the weekly call`), not the message number or the timecode. Those stay on the linked task and in the ledger row.
- Lens tags: `idea` `unblock` `coach` `upsell` `free-value` `flag` `spend` `ping` `prep` `win` `quality` `renewal` `push`.
- **`*(#N)*` = the advice-ledger row id, mandatory.** A line without a ledger row does not exist; lint fails it.
- A 💡 that implies an action also becomes a task carrying `(#N)` in bullet 1.
- Zero lines → no 💡 in the Brief. **Lines are earned, never filled.**

## The advice ledger — `System/Advice ledger.md`

One row per idea, coaching note, upsell, nudge or call-out ever offered: id · date · client · lens · advice (short) · state · next.

- **States:** `open` → `taken` / `declined` / `expired` / `superseded`.
- **Dedup before writing:** a new line must not match an existing row (client + lens + substance). Match → the old row escalates (material change, noted) or stays silent.
- **Follow-through:** `taken` rows get a check-back date; `declined` twice on the same substance → `expired`, silent unless you reopen it.
- **Row cap: 200 characters**, the whole line. The row is a dedup key, not a story; closure detail goes in the Log entry that closed it.
- **Task linkage:** a task carrying `(#N)` updates the row's State at the done-sweep that closes it (`System/CLAUDE.md` §4). An `open` row on an archived client expires on the next lint.
- **Expiry:** `open` and untouched 14 days → `expired` on the next weekly.
- **Live table and archive.** The ledger loads on every sync, and after a few months most of its rows are closed. `System/Advice ledger.md` keeps every `open` row, every `declined` row (a decline blocks a re-offer for good), and every row offered in the last 30 days. The Friday pass moves the other rows to `/Archive/Advice ledger archive.md`, same columns, ids unchanged. The dedup reads the live table; when a candidate looks like an old idea for the same client, grep the archive for the client name before offering it. Ids are never reused: the next id is the highest id in the live table or the archive, plus one.
- You answer in chat or with a backtick on the linked task; either updates the row on the next sync.

## Detectors (mechanical inputs to the lenses)

**Procrastination (L8):** from the `/Tasks.md` history diff, count per-task `📅` rolls across run-commits; flag ≥ 3 rolls, any send / reply / ping / message-verb task >7 days old, and any backtick push whose stated condition has passed. One line at most, the worst offender. Three exclusions (most first-run hits were false without them): `🔁` recurring tasks roll by design (past more than one full cycle does count) · a task carrying a blocker (`#waiting`, `[>]`, a who-it-waits-on bullet) is C4's job · a mass re-bucket (leave return, catch-up run) is one bookkeeping event, not a roll.

**Exec ping (L10):** pricing / contract terms / legal / refunds / contract risk with no exec engaged on-surface, or an exec-owned blocker ≥ 3 days. The line drafts the ping.

**Renewal runway (L14):** days-to-contract-end per active client every sync: ≤ 60d the runway opens (the weekly builds the value log) · ≤ 30d a 💡 line · ≤ 14d it is a C1 alarm anyway. Read the date from `## Trajectory` → `Through`, then `## Contract & terms` (`term_end:`), then the SOW note. Store `term_end: YYYY-MM-DD` explicitly: on its first real run this lens was blind because every end date lived in prose. Unresolvable from all three → `unverifiable` in the coverage line, never "no renewal due".

**Soft signals (L6):** per-client agents return reply-latency and attendance anomalies raw (fanout prompt); the main thread judges.

## Industry watch (feeds L1)

- **Monday:** a bounded WebSearch pass on platform / algorithm changes and market moves relevant to active clients' channels (X, LinkedIn, TikTok, YouTube, Discord / Telegram, SEO / AI search) → `📡 Industry watch` in the weekly digest, ≤ 4 bullets, each ending in which client cares and why.
- **Daily sync:** no standing search. An urgent change reaches the Brief only via the sweeps or a same-day client impact, as a 💡 line.
- WebSearch only, never an external read tool such as an X API (`System/CLAUDE.md` §2).

## Spend (L9)

Every active `Deliverables.md` carries `## Spend` (schema → Templates). Evidence-based, no invoice feed, gaps named. Reconciled Fridays; the weekly `💸 Spend` reports movement and idle balances, never totals.

## Analysis triggers — pattern → surface

Scanned every sync from the merged view; surface only on evidence, empty stays silent. Most map onto Watchboard conditions (mechanical); the rest are 💡 judgment.

| Trigger | Surface as |
|---|---|
| 2+ open tasks blocked on the same upstream entity | **C4** on every client it gates; 🔴 at 3+. Bullet 1: *"Blocker convergence: [[X]] gates N items."* |
| Same blocker or pattern in 2+ client meeting notes within 7 days | 💡 (L1); `🧠` on a weekly |
| Same intervention pattern at 2+ clients with consistent outcomes | 💡 *"Cross-client playbook candidate."* |
| Two clients receive the same KOL / partner / vendor activation | Index "vendor / partner activations" row; aggregate spend + reuse learnings |
| Entity Timeline gains 3+ entries in 7 days | rewrite the Current Understanding (deterministic) |
| Done task title implies an obvious follow-up | a task; shows in the weekly `Next thing` cell |
| Done task with no visible outcome event 7+ days after closure | *"Result unconfirmed"*: verify before any Timeline entry |
| Invoice or payment named in a manifest with no `/Tasks.md` task or Deliverables Notes entry | **C2**; a `Decide:` task if it needs your call, else a task |
| Entity role transition (departure, handover) | *"Handoff to track: [[X]] → [[Y]]"* → the Companies `Agency team` line + roster row |
| New task tag beyond `#waiting` / `#upsell` / `#deliverable` | Vault hygiene (tag drift → Schema Update), never the Brief |
| `## Health` drops a level | **C5** trip; the `❤` column catches up on the next weekly |
| `## Trajectory` arc changes | **C6** trip + the `Next thing` cell; the new arc owns that client's next team-message ⭐ |
| Material transcript / note / Slack / Telegram detail reflected in no task | 💡 *"Hidden: [[X]] said [detail] → [move]."* Transcripts and client chats are the prime sources |
| An open loop a client owns, or a topic they will raise next | 💡 (L11 when a call is booked): *"Get ahead."* |
| Client names an unmet need mapping to an agency capability | 💡 (L5): *"Opening: [evidence] → [framing]"*; optional `#upsell` task. Never a reactive discount |
| A thread carried 14+ days with no decision | a `Decide:` task; the weekly `You owe` cell carries its age; feeds `🧠 Coach` |
| `/Inbox.md` holds an unprocessed bullet ≥ 48h | *"Inbox aging: process inbox."* |
| A meeting with no note · a failed read · a registered client chat not read · a skipped surface · a failed client-brain push | **C10**, even on an otherwise silent day |

## What good looks like (the test before saving)

Each 💡 must pass: *"Would you plausibly say 'glad I didn't miss that', or is this a task you already see?"* A line that fails becomes nothing. The lenses are a menu, never a quota; **the worst version of this system is fourteen manufactured insights a day.**
