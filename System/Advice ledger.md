# Advice ledger

One row per idea, coaching note, upsell, nudge or call-out ever offered in a Brief or weekly digest (spec → `System/Intelligence.md`). **The dedup + follow-through store: check before writing any 💡 line; update on every response from you and at every done-sweep that closes a linked task.** States: `open` → `taken` / `declined` / `expired` / `superseded` (a `closed <date>` state marks an account archived under the row). Review open ideas at 14 days. Expire stale ones or record `Updated YYYY-MM-DD` with a material change. Append-only ids — never renumber, never reuse.

**Live rows only.** This table keeps every `open` row, every `declined` row (a decline blocks a re-offer for good) and every row offered in the last 30 days. The Friday pass moves the rest to `/Archive/Advice ledger archive.md`, same columns, ids unchanged; grep that file by client before an old idea is offered again. The next id is the highest id in either file plus one.

**Rows are dedup keys, not stories — ≤200 characters each, lint-enforced.** Closure detail lives in the Log entry that closed the row. Columns: `#` (the id a 💡 line cites as `*(#N)*`) · `Offered` (`YYYY-MM-DD`) · `Client` (the `## [Client]` it was offered against; `[Agency internal]` for agency-level advice; `(×N)` when one row spans several clients) · `Lens` (a tag from `System/Intelligence.md`) · `Advice (short)` (with Client + Lens, the dedup key; no `|` inside it) · `State` · `Next` (the check-back gate: a date, an event, or `Brief` while it is live there).

> The three rows below are a **fictional worked example** (clients **Acme Protocol** / **Nova**, leadership **Morgan**). Delete them before your first sync; the header and the table stay.

| # | Offered | Client | Lens | Advice (short) | State | Next |
|---|---|---|---|---|---|---|
| 1 | 2026-06-24 | Acme Protocol | idea | Borrow Nova's launch teaser cadence (three teasers → reveal thread) for Acme's launch; the move already ran on Nova | open | Brief |
| 2 | 2026-06-22 | Acme Protocol | renewal | Term ends 2026-08-31, no auto-renewal: start the value log now so the renewal opens from evidence | taken | check 2026-07-24 |
| 3 | 2026-06-08 | [Agency internal] | coach | Two Friday handovers to Riley went out with no open-loop list; write the list before you sign off on Thursdays | expired | declined twice |
