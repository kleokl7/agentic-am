# Advice ledger

One row per idea, coaching note, upsell, nudge or call-out ever offered in a report (spec → `System/Intelligence.md`). **The dedup + follow-through store: check before writing any 💡 card; update on every response from you.** States: `open` → `taken` / `declined` / `expired` / `superseded`. Open >14 days → expired on the next weekly. Append-only ids — never renumber.

> The three rows and the run notes below are a **fictional worked example** (clients **Acme Protocol** / **Nova**, leadership **Sam**, co-lead **Alex**). Delete them before your first report; the table header and the rules stay.

## Columns

| Column | Holds |
|---|---|
| `#` | Row id, integer, append-only. A card carries it as `*(#N)*`; a card without a row does not exist (lint fails it). Never renumber, never reuse. |
| `Offered` | Date the card first appeared in a report (`YYYY-MM-DD`). |
| `Client` | The `## [Client]` it was offered against; `[Agency internal]` for agency-level advice; `(×N)` when one row spans several clients. |
| `Lens` | The lens tag from `System/Intelligence.md`: `idea` `unblock` `coach` `upsell` `free-value` `flag` `spend` `ping` `prep` `win` `quality` `renewal` `push`. |
| `Advice (short)` | The substance, evidence-anchored, one or two sentences. This is the dedup key together with Client + Lens. |
| `State` | `open` → `taken` / `declined` / `expired` / `superseded`. A closed state carries its date and one-line reason inline (`**taken 2026-06-27** — …`). |
| `Next` | The check-back gate: a date, or an event (`after the Fri sync`). Updated on every run that touches the row. |

## Rules

- **Dedup before writing.** A new card must not match an existing row on client + lens + substance. Match → the old row either **escalates** (the premise materially changed — update `Next`, note the change, re-offer **under its own id**, never as a new row) or **stays silent** (a repeat blocked). Both outcomes are written in the run notes below the table.
- **Held ≠ repeated.** A row whose `Next` gate has not arrived is *held*, and the run note names it once. A row re-fired on an unchanged premise is a repeat — the exact failure this file exists to block.
- **Follow-through.** `taken` rows get a check-back date; the follow-up is a card only if the result is worth one. `declined` twice on the same substance → `expired`, permanently silent unless you reopen it.
- **Expiry.** `open` and untouched for 14 days → `expired` on the next weekly, silently. Lint flags overdue expiries.
- **A closed row can be closed as "re-homed", not "resolved".** When a client is archived while a row is live, the advice stops but the loop may not — name who now holds it (`System/Index.md` + the roster's archived block) rather than marking it resolved.
- **You answer in the daily's backticks or in chat;** either channel updates the row on the next run.

| # | Offered | Client | Lens | Advice (short) | State | Next |
|---|---|---|---|---|---|---|
| 1 | 2026-06-24 | Acme Protocol | idea | Borrow Nova's launch-week teaser cadence (three teasers → reveal thread) for Acme's late-August launch — same move, already road-tested on Nova | open | check Fri 2026-06-26 |
| 2 | 2026-06-24 | Acme Protocol | renewal | Contract ends ~2026-08-31, no auto-renewal → ~68 days out; start the value log now (KOL reach numbers are the first entry) so renewal opens from evidence, not memory | **taken 2026-06-25** — value log opened in `Deliverables.md` Notes | check-back 2026-07-24 (≤30d → daily card) |
| 3 | 2026-06-24 | [Agency internal] | ping | [[Sam]] has held the clipping-spend contract question 8 days; [[Alex]] escalated once. Draft: *"Sam — Acme's clipping line is still unconfirmed and the first invoice goes out Mon; need your yes/no by Fri."* | **expired 2026-06-29** — declined twice on the same substance | permanently silent unless you reopen |

## Run notes (below the table — one dated paragraph per run that touched the ledger)

Each report run that added, escalated, closed or held a row appends **one dated paragraph**: rows added (and why they are not repeats of an existing row), rows escalated / expired / superseded with the reason, and **`Repeats blocked (N)`** naming each held row and why it stays silent. Rows held on their own check-back gates are listed once, tersely. This is the audit trail that proves a quiet card section was a choice, not a miss.

*(Example — delete:)*

**2026-06-26 — one row escalated, one repeat blocked.**
- **#1 Acme teaser cadence → escalated under its own id, not repeated.** The premise sharpened: the launch date is now fixed and the KOL list is locked, so the card is no longer "consider the cadence" but "the cadence has to be scheduled this week". `Next` moved to *before the Mon content call*.
- **Repeats blocked (1):** **#3** [Agency internal] ping — held; declined twice, so it stays silent even though the clipping line is still unconfirmed. The open question is now carried as a `⚖️` binary in the daily, which is its correct home.
- **Held on their own gates:** #2 (Acme renewal — value log opened, check-back 2026-07-24).
