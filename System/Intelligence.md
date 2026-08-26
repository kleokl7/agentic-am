# Intelligence — the judgment layer of the reports

spec v1 · load on every report trigger with `System/Watchboard.md`, `System/Templates.md`, `System/Advice ledger.md`

The Watchboard keeps reports **honest** (nothing slips silently). This file makes them **useful**: fourteen lenses that capture what an account manager actually wants from a brief — *"100% focus on intelligence rather than just a different place to list tasks."* Alarms detect state; lenses produce judgment. Output: **💡 cards** in the daily (max 4), fuller sections in the weekly, every card deduped against the ledger.

## The fourteen lenses

| # | Lens | What it looks for | Main sources |
|---|---|---|---|
| L1 | **Client value / idea transfer** | A playbook another client already ran that fits this one now; a best practice, platform change or market observation the client would thank you for | Team Brain `clients/index.md` **"Notable / reusable" column across ALL the agency's clients**, not just yours; industry watch |
| L2 | **Unblock advice** | Any blocked item with a route out: different owner, smaller version, forcing deadline | C4 trips, `[>]`/`#waiting` tasks, Deliverables Notes |
| L3 | **AM coaching + delivery excellence** | Where account handling can improve; where a delivery needs reinforcement | Transcripts, client replies, the weekly pattern |
| L4 | **Deliverables on track** | C8 covers the alarm; the lens adds the *pattern* — the same deliverable slipping twice is coaching material | C8 history, Delivery log |
| L5 | **Upsell — or free value instead** | A named client need mapping to an agency capability. **Give it free when small; pitch only when substantial.** Max 1 upsell card per client per week | Transcripts, Telegram, `#upsell` evidence |
| L6 | **Red flags (soft signals)** | Reply latency doubling, the decision-maker skipping two calls, tone cooling, a competitor named warmly (hard events are C1/C2/C5/C6/C7) | Brain Telegram, attendance, reply timing |
| L7 | **Deadline discipline** | The look-ahead C1/C8 lack: an important date nobody is preparing for | Calendar, Scope, `Your day` |
| L8 | **Procrastination call-out** | A task rolled 3+ times with no blocker note; a small send/reply/ping task >7 days old; a push annotation whose stated condition has passed. Named plainly, never moralised | `/Tasks.md` git history, backticks |
| L9 | **Spend awareness** | External costs + held budgets per account — what moved, what is unreconciled, what sits idle | `## Spend` blocks, money mentions |
| L10 | **Exec ping** | An item above AM authority (pricing, contract terms, legal), or a blocker with an exec 3+ days. The card names the person and drafts the one-line ping | All surfaces; §9 senior list |
| L11 | **Call prep** | On a day with client calls: one line per call — the thing to raise before they do | shared-calendar manifest + client state |
| L12 | **Win amplification** | A deliverable performed → share it with the client the same day (free value) + park as case-study material | Metrics in sweeps, dashboards |
| L13 | **Quality gate** | A visible deliverable shipping inside 48h with review risk: unreviewed, unverified claims, brand rules unchecked | Deliverable state, approval threads |
| L14 | **Renewal runway** | 60 days before any contract end: assemble the renewal case (value delivered, numbers, what to send). Escalates at 30 | Contract dates, Delivery log |

**Trips vs cards:** a card never restates a trip. If a condition fired, the trip carries the action; the card is only what the lens *adds*. L2 is the designed exception — its advice attaches under the trip it serves as a fourth line.

## The 💡 card

```
💡 **[[Client]] · lens-tag** — the observation, evidence-anchored → the move. *(#N)*
```

- One per client per day unless something exceptional fires twice. **Max 4 per daily**, ranked by leverage, not recency; a card that can only run today outranks one that keeps.
- Lens tags: `idea` `unblock` `coach` `upsell` `free-value` `flag` `spend` `ping` `prep` `win` `quality` `renewal` `push`.
- **`*(#N)*` = the advice-ledger row id, mandatory.** A card without a ledger row does not exist; lint fails it.
- Zero cards → no card section. Cards are earned, never filled.

## The advice ledger — `System/Advice ledger.md`

One row per card ever offered: id · date · client · lens · advice (short) · state · next.

- **States:** `open` → `taken` / `declined` / `expired` / `superseded`.
- **Dedup before writing:** a new card must not match an existing row (client + lens + substance). Match → the old row escalates (material change, noted) or stays silent.
- **Follow-through:** `taken` rows get a check-back date; `declined` twice on the same substance → `expired`, permanently silent unless you reopen.
- **Expiry:** `open` and untouched 14 days → `expired` on the next weekly. Lint flags overdue expiries.
- You answer in the daily's backticks or in chat; either updates the row on the next run.

## Detectors (mechanical inputs to the lenses)

**Procrastination (L8):** from the `/Tasks.md` history diff — count per-task `📅` rolls across run-commits; flag ≥3 rolls, any send/reply/ping/message-verb task >7 days old, and any backtick push whose stated condition has passed. One card at most — the worst offender. **Three exclusions** (6 of 8 first-run hits were false without them): `🔁` recurring tasks roll by design (a recurring task past more than one full cycle does count) · a task carrying a blocker (`#waiting`, `[>]`, a who-it-waits-on bullet) is C4's job · a mass re-bucket (leave return, catch-up run) is one bookkeeping event, not a roll.

**Exec ping (L10):** pricing / contract terms / legal / refunds / contract-risk with no exec engaged on-surface, or an exec-owned blocker ≥3 days. The card drafts the ping.

**Renewal runway (L14):** days-to-contract-end per active client every run: ≤60d runway opens (weekly builds the value log) · ≤30d daily card · ≤14d it is a C1 alarm anyway. **Read the date from `## Trajectory` → `Through`**, fall back to `## Contract & terms` (`term_end:` if present), then the SOW note. *(On its first real run this lens was silently blind — none of the end dates was parseable from Contract & terms; they all lived in Trajectory prose. Store `term_end: YYYY-MM-DD` explicitly so this stops depending on prose parsing.)* Unresolvable from all three → `unverifiable` in the footer, never "no renewal due".

**Soft signals (L6):** per-client agents return reply-latency and attendance anomalies raw (fanout prompt step 7); the main thread judges.

## Industry watch (feeds L1)

- **Monday:** a bounded WebSearch pass — platform/algo changes and market moves relevant to active clients' channels (X, LinkedIn, TikTok, YouTube, Discord/Telegram, SEO/AI search) → `📡 Industry watch`, ≤4 bullets, each ending in which client cares and why.
- **Daily:** no standing search. An urgent change reaches the daily only via the sweeps or a same-day client impact — then a card, not a section.
- WebSearch only — never an on-demand external read tool (`System/CLAUDE.md` §2).

## Spend (L9)

Every active `Deliverables.md` carries `## Spend` (schema → Templates). Evidence-based, no invoice feed, gaps named. Reconciled Fridays; the weekly `💸 Spend` reports movement and idle balances, never totals.

## Analysis triggers — pattern → surface

Scanned every report run from the **merged view**; surface only on evidence, empty stays silent. Most map onto Watchboard conditions (mechanical); the rest are card judgment.

| Trigger | Surface as |
|---|---|
| 2+ open tasks blocked on the same upstream entity | **C4** on every client it gates; 🔴 at 3+. *"Blocker convergence: [[X]] gates N items."* |
| Same blocker / pattern in 2+ client meeting notes within 7 days | `💡` card (L1); `🧠` on a weekly. |
| Same intervention pattern (engagement mechanic, PR posture, cadence, structural fix) at 2+ clients with consistent outcomes | `💡` card — *"Cross-client playbook candidate."* |
| Two clients receive the same KOL / partner / vendor activation | Index "vendor / partner activations" row; aggregate spend + reuse learnings. |
| Entity Timeline gains 3+ entries in 7 days | Entity Updates block: **propose a Current Understanding rewrite** (deterministic, not "may need"). |
| Done task title implies an obvious follow-up | a task; shows in the weekly `Next thing` cell. |
| Done task with no visible outcome event 7+ days after closure | *"Result unconfirmed"* — verify before any Timeline entry. |
| Invoice / payment named in Daily.md with no `/Tasks.md` task or Deliverables Notes entry | **C2**; `⚖️` if it needs your call, else a task. |
| Entity role transition (departure, handover) | *"Handoff to track: [[X]] → [[Y]]"* → Deliverables team line + roster proposal. |
| New task tag beyond `#waiting` / `#upsell` / `#deliverable` | Vault hygiene (tag drift → Schema Update), never the report body. |
| `Deliverables.md ## Health` drops a level | **C5** trip — the trip is the report line; the `❤` column catches up on the next weekly. |
| `## Trajectory` arc changes since last report | **C6** trip + the `Next thing` cell; the new arc owns that client's next team-message ⭐. |
| Material transcript / note / Slack / **Telegram** detail reflected in no task or prior report | `💡` card — *"Hidden: [[X]] said/did [detail] → [move]."* Transcripts and Brain Telegram are the prime sources. |
| An open loop a client owns, or a topic they will raise next | `💡` card (L11 when a call is booked) — *"Get ahead."* |
| Client names an unmet need / recurring pain / adjacent goal mapping to an agency capability, or a cross-client playbook applies | `💡` card (L5) — *"Opening: [evidence] → [value-add framing]"*; optional `#upsell` task. Never a reactive discount. |
| Same blocker / theme in 3+ reports across 21 days, or any thread carried 14+ days with no decision | **the age counter**, never prose: 7d+ `You owe` names a next action · 14d+ a `⚖️ Your call` binary (push / kill / accept) that stays until answered · 21d+ trips in its own right. Feeds `🧠 Coach`. |
| `/Inbox.md` non-empty ≥48h | *"Inbox aging: process Inbox."* |
| A meeting with no note · a failed surface read · a stale/off Brain pull · a skipped surface | **C10** — fires even on an otherwise silent day. |

Routing follows `System/CLAUDE.md` §7: a trip in its meaning section, age counters + `⚖️` for stuck threads, `💡` cards for what no condition catches, `Your day` for dates, `📋` + `🧠` on weeklies. Never a standalone intelligence H3, never a second prose pass over a thread already argued.

## What good looks like (the test before saving)

Each card must pass: *"Would the reader plausibly say 'glad I didn't miss that' — or is this a task they already see?"* A card that fails becomes nothing. The lenses are a menu, never a quota — **the worst version of this system is fourteen manufactured insights a day.**
