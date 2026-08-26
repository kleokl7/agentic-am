# Intelligence — the judgment layer of the reports

`spec v1` · load on every report trigger, together with `System/Watchboard.md` and `System/Templates.md`

The Watchboard keeps reports **honest** (nothing slips silently). This file makes them **useful**: the fourteen lenses below are what an AM actually wants from a brief — the design principle is *100% intelligence, not another place to list tasks*. Alarms detect state; lenses produce judgment. **A report with clean alarms and empty lenses has done half its job.**

Output form: **💡 intelligence cards** in the daily (max 4), fuller sections in the weekly. Every card is deduped against `System/Advice ledger.md` before it is written — repetition is what killed the prose brief, and the ledger is the structural guarantee it cannot return.

## The fourteen lenses

Ten operator-specified lenses (L1–L10) plus four approved additions (L11–L14).

| # | Lens | What it looks for | Main sources |
|---|---|---|---|
| L1 | **Client value / idea transfer** | A playbook another client already ran that fits this client now; a shareable best practice, platform change, or market observation the client would thank you for | If your team runs a shared brain: its daily agency snapshot's **"Notable / reusable" column across the WHOLE agency book**, not just your clients; industry watch (below) |
| L2 | **Unblock advice** | Any blocked item — with a route out: different owner, smaller version, forcing deadline | C4 trips, `[>]`/`#waiting` tasks, Deliverables Notes |
| L3 | **AM coaching + delivery excellence** | Where account handling can improve per client; where a delivery needs reinforcement to be top-notch | Transcripts, client replies, the weekly pattern |
| L4 | **Deliverables on track** | Covered mechanically by C8. The lens adds the *pattern*: the same deliverable slipping twice is coaching material, not just an alarm | C8 history, Delivery log |
| L5 | **Upsell — or free value instead** | A named client need mapping to an agency capability. **Default framing: give it free as extra value when small; pitch it only when substantial.** Max 1 upsell card per client per week — never spam | Transcripts, client Telegram, `#upsell` evidence |
| L6 | **Red flags (contract risk)** | Hard events are alarms (C1/C2/C5/C6/C7). The lens catches **soft signals**: reply latency doubling, the decision-maker skipping two calls, tone cooling in Telegram, a competitor named warmly | Client-side Telegram pulls, call attendance, reply timing |
| L7 | **Deadline discipline** | Covered mechanically by C1/C8. The lens adds the look-ahead: an important date nobody is preparing for yet | Calendar, Scope, `Your day` |
| L8 | **Procrastination call-out** | A task rolled 3+ times with **no blocker note**, or a small task (send / reply / ping / message verbs) older than 7 days, or a push annotation whose stated condition has passed. Named plainly, never moralised | `/Tasks.md` git history, backtick annotations |
| L9 | **Spend awareness** | External costs and held client budgets per account — what moved, what is unreconciled, what sits idle | `## Spend` blocks (Deliverables.md), money mentions in sweeps |
| L10 | **Exec ping** | An item above AM authority (pricing, contract terms, legal, contract-risk), or a blocker sitting with an exec 3+ days. Card names the person and drafts the one-line ping | All surfaces; §9 senior-tasking list |
| L11 | **Call prep** | On a day with client calls: one line per call — the thing to raise before they raise it | shared-calendar manifest + client state |
| L12 | **Win amplification** | A deliverable performed → share it with the client the same day (free value, warm) + park it as case-study material | Performance metrics in sweeps, dashboards |
| L13 | **Quality gate** | A visible deliverable shipping inside 48h with review risk: unreviewed, factual claims unverified, brand rules unchecked. *(A quality failure flagged after the client complains is the wrong tense.)* | Deliverable state in sweeps, approval threads |
| L14 | **Renewal runway** | 60 days before any contract end: start assembling the renewal case — value delivered, numbers, what to send, when. At 30 days it escalates. *(A term lapsing while the value doc sits written and unsent is the failure this lens exists for.)* | Contract & terms dates, Delivery log |

**Trips vs cards:** a card never restates a trip. If a condition fired, the trip already carries the action; the card is only for what the lens *adds* (the unblock route, the pattern, the idea). L2 is the designed exception — its advice attaches under the trip it serves as a fourth line, not as a separate card.

## The 💡 card

```
💡 **[[Client]] · lens-tag** — the observation, evidence-anchored → the move. *(#N)*
```

- **One per client per day**, unless something exceptional fires twice. No word cap — the Simplified Technical English rules in `System/Templates.md` "Report voice" govern it.
- **Max 4 cards per daily.** Rank by leverage, not recency. More than 4 candidates → the rest wait; a card that can only run today outranks one that keeps.
- Lens tags: `idea` `unblock` `coach` `upsell` `free-value` `flag` `spend` `ping` `prep` `win` `quality` `renewal` `push`.
- **`*(#N)*` is the advice-ledger row id — mandatory.** A card without a ledger row does not exist; lint fails it.
- Empty is honest: **a day with 0 cards writes no card section.** Cards are earned, never filled.

## The advice ledger — `System/Advice ledger.md`

One row per card ever offered: id · date · client · lens · the advice (short) · state · next.

- **States:** `open` (offered, unanswered) → `taken` / `declined` / `expired` / `superseded`.
- **Dedup before writing:** a new card must not match an existing row (client + lens + same substance). Match → the old row either escalates (material change, note it) or stays silent.
- **Follow-through:** `taken` rows get a check-back date; the follow-up is a card only if the result is worth one. `declined` twice on the same substance → `expired`, permanently silent unless you reopen it.
- **Expiry:** `open` and untouched for 14 days → `expired` on the next weekly, silently. Lint flags overdue expiries.
- You respond in the daily's backticks or in chat; either channel updates the row on the next run.

## Detectors (mechanical inputs to the lenses)

**Procrastination (L8):** from the `/Tasks.md` history diff each report run — count per-task 📅 rolls across run-commits; flag ≥3 rolls, plus any send/reply/ping/message-verb task >7 days old, and any backtick push annotation whose stated condition has passed ("I'll do these on my last week" after that week ended). Output feeds one card at most — the worst offender, not a list.

**Three exclusions, or the detector is pure noise** *(learned on its first real run — 6 of its 8 top hits were false)*:
1. **`🔁` recurring tasks roll by design.** A daily monitoring task or a weekday reply sweep re-dates every single run; that is the task working, not slipping. *(Exception: a recurring task past **more than one full cycle** — a monthly report at 45 days — is a genuine miss and does count.)*
2. **A task carrying a blocker** (`#waiting`, `[>]`, or a sub-bullet naming who it waits on) is C4's job, not L8's. "Sign the Acme addendum **when Sam sends it**" is blocked, not avoided.
3. **A re-bucket is not a roll.** Dates moved en masse by a leave return or a catch-up run are one bookkeeping event; count the task's rolls *before* that boundary.

After the filter, what survives is the real signal: an **undated-cause** push — no recurrence, no blocker, just moved again.

**Exec ping (L10):** flag when evidence names pricing / contract terms / legal / refunds / contract-risk with no exec already engaged on-surface, or an exec-owned blocker ≥3 days stale. The card drafts the ping: *"[[Sam]] — Acme has no signed renewal and two end dates on record; need your call on terms before Sun."*

**Renewal runway (L14):** every report run computes days-to-contract-end per active client. ≤60d → runway opens (weekly builds the value log); ≤30d → daily card; ≤14d → it is a C1 alarm anyway.

**Read the date from `## Trajectory` → `Through`, not from `## Contract & terms`** *(learned on the first real run: a scan of every active client found **zero** parseable future end dates in Contract & terms, so the lens was silently blind. The dates existed — they lived in Trajectory prose.)* Fall back to Contract & terms, then to the client's SOW note. **A client whose end date cannot be resolved from any of the three is `unverifiable` and says so in the footer — never silently "no renewal due".** Standing proposal: add an explicit `term_end: YYYY-MM-DD` line to Contract & terms so this stops depending on prose parsing.

**Soft signals (L6):** per-client agents return reply-latency and attendance anomalies as raw candidates (fanout prompt step 7); the main thread judges whether one becomes a card.

## Industry watch (feeds L1)

- **Weekly (Monday):** a bounded WebSearch pass — platform/algo changes and market moves relevant to active clients' channels (X, LinkedIn, TikTok, YouTube, Discord/Telegram, SEO/AI-search). Output: a **≤4-bullet industry digest** in the Monday report, each bullet ending in *which client cares and why*. Nothing generic survives.
- **Daily:** no standing search. An urgent platform change reaches the daily **only** when the sweeps surface it or it lands mid-week with a same-day client impact — then it is a card (`idea`/`flag`), not a section.
- **This does not touch the on-demand external read-tool rule** (e.g. an X search client) — that stays manual-only per CLAUDE.md §2. Industry watch uses WebSearch only.

## Spend (L9) — the `## Spend` block

Every active-client `Deliverables.md` carries `## Spend` (schema → Templates.md). **Evidence-based and honest about gaps: there is no invoice feed.** Rows record committed external costs and held client budgets as they appear in comms — each with a date, an amount (or `[confirm: amount]`), a status (committed / paid / held / disputed / refunded), and a source. Reconciled on the Friday pass; the weekly spend review reports movement and idle balances, not totals pretending to be complete.

## Weekly additions (Monday/Friday)

Beyond the daily shape + the `📋` table, the weekly carries:

- **🧠 Coach — per client where needed** (replaces the single-observation rule): up to one coaching note per client, evidence-cited or omitted. Most clients most weeks: omitted.
- **💸 Spend** *(named `Spend review` in earlier versions)* — per-client movement + idle balances from the `## Spend` blocks, ≤1 line each, only clients with movement or a flag.
- **📡 Industry watch** — the ≤4 bullets above (Monday only; named `Industry digest` in earlier versions).
- **Upsell / free-value review** — open L5 ledger rows + anything ripening; the place upsells are *considered* so the daily never becomes a sales feed.

## Length (word budgets retired)

Word budgets were retired on evidence: two consecutive entries where the cap bound hardest on the day the book needed most reporting. A word count measures the wrong thing.

**Length is governed by Simplified Technical English** (`System/Templates.md` "Report voice"): 20 words per descriptive sentence, 25 per instruction, active voice, one idea each, no noun cluster over three words. Quoted client material is exempt.

Structural counts survive, because they are about ranking rather than length: **max 4 💡 cards per daily**, one per client. The coverage footer carries one extra clause: `Ledger: N offered, N repeats blocked`.

## What good looks like (the test before saving)

Each card must pass: *"Would you plausibly say 'glad I didn't miss that' — or is this a task you already see?"* A card that fails becomes nothing. The lenses are a menu, never a quota — **the worst version of this system is fourteen manufactured insights a day.**
