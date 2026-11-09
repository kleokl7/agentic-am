# Tasks

Active task board, and the one place your tasks are tracked (a secondary app such as Todoist can mirror it: `System/Task app.md`). The `## Brief` callout comes first; then one `## [Client]` section per account in board-rank order (`System/ClientRoster.md`), each split into `### Overdue` / `### Today` / `### Tomorrow` / `### This Week` / `### Coming Up` / `### Backlog` (omit an empty bucket; keep the client heading). States: `[ ]` open · `[/]` in progress, yours · `[>]` in progress, waiting on someone else · `[x]` done (swept on the next sync). Rules → `System/CLAUDE.md` §3; format + tags → `System/Schemas.md` "Task format + tags"; shapes → `System/Templates.md` "Tasks.md skeleton". After every write, `python3 .scripts/validate_tasks.py` must pass. Done history → `Archive/Tasks Archive.md`.

*Everything below is a fictional example frozen at 2026-06-24 (validate it with `--date 2026-06-24`). Delete it and add your own clients.*

## Brief

> [!brief] 2026-06-24 09:40 · 1 new alarm · 1 carried
> **Acme's launch week starts with one money question still open.** Clear it before the next invoice goes out.
> **Do this first:** ask Morgan whether the signed contract covers the clipping spend. *(8 days · Morgan DM)*
> - 🟡 Nova — the client moved its v2 launch to Tue, Jul 7, and Riley replans the calendar. Know it.
> **Today:** 11:00 Acme marketing sync · 15:00 Nova weekly (Riley leads)
> **Ahead:** Fri, Jun 26 Acme usage recap due · Mon, Jun 29 Acme KOL wave starts · Tue, Jun 30 launch teaser thread out
> 💡 **[[Acme Protocol]] · idea** — Nova's three teasers before its reveal thread worked last month → use the same cadence for Acme's launch thread. *(#1)*
> *Checked 4 of 4 clients, 39 of 40 conditions. 1 unverifiable (Nova: client waiting, no client channel registered yet). Ledger: 1 offered, 0 repeats blocked.*

## [Agency internal]

### This Week

- [ ] Send Morgan the July capacity numbers for your accounts 🔼 📅 2026-06-26
    - **Morgan needs them before Friday's planning call.** One line per account: hours booked, hours free.
    - Since Jun 23 — Morgan in the AM channel. Source: `#am-coordination`, Jun 23

## Acme Protocol

*Launch month: the KOL wave starts Mon, Jun 29 and the term ends Aug 31, renewal unsigned. You lead; Riley covers Fridays. → `Acme Protocol/Deliverables/Deliverables.md`*

### Standup
**Daily Standup - Wed, Jun 24**
- Social · Daily post: [Launch countdown, day 5](https://[your-calendar-board]/p/<project_id>/a/<card_id>) · copy ready, design in progress
- Social · 10–15 replies

**In progress**
- SEO · Staking explainer article: draft 80%, Dana sees it Fri, Jun 26
- Social · Launch teaser thread: with Riley, out Tue, Jun 30

**Done**
- ✅ Creative · Launch banner set: done Tue, Jun 23

### Today

- [ ] Confirm with Morgan that the signed contract covers the clipping spend ⏫ 📅 2026-06-24
    - **Eight days without an answer, past the 5-day blocker limit.** Confirm it before the next invoice. Source: Morgan DM, Jun 23
    - Since Jun 16 — the contract review; the 15:00 sync never covered clipping. Source: Acme Deliverables Contract & terms
    - `chased Morgan, will confirm tomorrow`
- [>] Get Dana's sign-off on the launch KOL list #waiting 🔼 📅 2026-06-24
    - **Waiting on Dana since Jun 22; the first KOL brief needs it.** She said Wednesday in the client group.
    - Since Jun 20 — list agreed on the weekly sync. Source: [[Acme Protocol weekly sync, 2026-06-20]]
- [/] Write the staking explainer article for launch week 🔼 📅 2026-06-24
    - **Draft 80% done; Dana sees it Fri, Jun 26.** The vault mechanics section still needs the team's numbers.
    - Since Jun 20 — Scope item for launch week. Source: [[Acme Protocol weekly sync, 2026-06-20]]
- [ ] Decide: run the launch AMA on Telegram or on X Spaces? 🔼 📅 2026-06-24
    - **Dana wants the answer before Friday; it blocks the AMA invite.** Telegram reaches holders, Spaces reaches new users.
    - Since Jun 20 — Dana asked on the weekly sync. Source: [[Acme Protocol weekly sync, 2026-06-20]]
- [ ] Publish the Acme daily post ⏫ 🔁 every day 📅 2026-06-24

### This Week

- [ ] Send Dana the weekly usage-metrics recap 🔼 📅 2026-06-26
    - **Weekly Scope item; this one carries the launch-week baseline.** Pull the numbers on Thursday.
    - Since Jun 20 — Dana asked for a weekly recap on the sync; it became a Scope line. Source: Acme Deliverables Scope

### Backlog

- [ ] Get Dana's answer on the July creator-post budget #waiting 🔼
    - **Waiting on Dana for 5 days; it sets how many creator posts July carries.** Nudge her on Friday's recap.
    - Since Jun 19 — the budget question in the client group. Source: Acme client group, Jun 19
- [ ] Launch-week teaser thread #deliverable 🔼
    - **[[Riley]] owns it. Client ETA: 2026-06-30.** Promised to Dana on the Jun 20 sync; tracked for awareness, not execution.

## Nova

*You support the community workstream; Riley leads the account. → `Nova/Deliverables/Deliverables.md`*

### Tomorrow

- [ ] Confirm with Riley whether the AMA recap post is yours 🔼 📅 2026-06-25
    - **The transcript names you for the recap, outside your community scope.** Ask Riley before Thursday's weekly.
    - Since Jun 23 — the client named you on the Nova weekly. Source: Nova weekly, Jun 23

## [Client C]

No outstanding tasks
