# Tasks

Active task board. One `## [Client]` section per account, in board-rank order (see `System/ClientRoster.md`). Each client splits into `### Overdue` / `### Today` / `### Tomorrow` / `### This Week` / `### Coming Up` / `### Backlog` (omit an empty bucket; keep the client heading). States: `[ ]` open · `[/]` in progress, yours · `[>]` in progress, waiting on someone else · `[x]` done (swept on the next report). Full rules → `System/CLAUDE.md` §3; format + tags → `System/Schemas.md` "Task format + tags". After every write, `python3 .scripts/validate_tasks.py` must pass (the example below is frozen at 2026-06-24 — validate it with `--date 2026-06-24`). Done history → `Archive/Tasks Archive.md`.

> The Acme Protocol section below is a **fictional example** showing the format. Delete it and add your own clients.

## [Agency internal]

No outstanding tasks

## Acme Protocol

### Today

- [ ] Confirm the signed contract covers the clipping spend ⏫ 📅 2026-06-24
    - Contract signed yesterday; the 15:00 sync never covered clipping. **Confirm before the next invoice.** Source: Sam DM, Jun 23
    - `chased Sam — he'll confirm tomorrow`
- [>] Get Dana's sign-off on the launch KOL list #waiting 🔼 📅 2026-06-24
    - **Owner: Dana** — list sent Jun 22; waiting on her approval before the briefs go out. Source: [[Acme Protocol weekly sync, 2026-06-20]]
    - 2026-06-23 — nudged in the client Telegram; she said Wednesday
- [/] Draft the launch-week KOL brief 🔼 📅 2026-06-24
    - In progress; **blocked on the final creative from Design**. Source: Acme kickoff note
    - `[/]` and `[>]` roll their 📅 to the run date each Ingest, so they always sit in Today

### This Week

- [ ] Send Dana the weekly usage-metrics recap 📅 2026-06-26
    - **Weekly Scope item** (Deliverables.md → Scope). Source: [[Acme Protocol weekly sync, 2026-06-20]]

### Backlog

- [ ] Nudge Dana on the Nova scope ruling #waiting
    - Waiting on Dana — **advisory vs full management**; owed since Jun 9
- [ ] Launch-week teaser thread #deliverable
    - **Owner: Alex** — Client ETA: 2026-06-30 — promised to Dana on the Jun 20 sync. Team-owned; tracked for awareness, not execution.

## Nova

No outstanding tasks
