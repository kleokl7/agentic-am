---
status: off
app: Todoist
project_id: "[your-project-id]"
last_pull_utc:
---

# Task app — an optional secondary task app (OPTIONAL module)

**`/Tasks.md` in the vault is always the task tracking location.** The sync reads and writes it, the validator gates it, and the dedup, done-sweep and archive run on it, whether or not a second app is on. This module adds an optional **secondary task app** that mirrors the board, for people who would rather tick, reschedule and comment on a phone or in a dedicated app. Whether to use one is your choice; the vault works the same without it.

Todoist is the worked example below. Any app with an MCP connector that can read its activity, create and complete tasks, set labels, due dates and priorities, and write a description works the same way: swap the tool names.

## Turn it on or off

- **`status: off`** (shipped default): no step runs, nothing is logged about it, and the orchestrator does not load this file. Delete the file if you never want the option.
- **`status: on`**: the orchestrator loads this file on every sync and on any run that creates, rewrites or closes a task (execution, `process`, ad-hoc runs included). Fill `project_id`, follow "Setup", then run `pull task app` once.
- Turning it off later: set `status: off`. The app's project stays as it is; archive it by hand if you want. Nothing in the vault changes, because the vault already holds every task.

## Setup

- **Where:** one project in the app (frontmatter `project_id`). On Todoist Free the activity history is short: a read older than about a week fails (`PREMIUM_ONLY`), so a long gap between syncs needs the cross-check in the pull procedure to catch up.
- **Client = label**, one per client, named like the board's `## [Client]` sections. Active clients one colour, archived clients a muted one. Your own non-client project sections take the internal account's label unless you give them their own. **Label order = the `Tasks.md` client order**; a new client label goes into its board slot.
- **A "Today + Coming up" filter** (favourite) so the app opens on the same view the board gives: for Todoist, `today | overdue, !today & !overdue & !no date, #<project> & no date` — three lists in one view, with the undated list limited to the project.
- **State labels:** `waiting` (= `#waiting` or `[>]`), `deliverable` (= `#deliverable`), `upsell` (= `#upsell`). `[/]` shows as "In progress." at the start of the description.
- **Priority:** 🔺 p1 · ⏫ p2 · 🔼 p3 · 🔽 p4 (⏬ also reads as p4). The meaning of each level is the board's (`System/Schemas.md` "Task format"); every open task carries one marker, in the vault and in the app.
- **Due:** `📅` = the app's due date. `🔁` = a recurring due string (`every weekday`, `every mon, wed, fri`, `every other mon` …).
- **Description = your reading copy, not the vault's.** Dated entries, **newest at the top**, one blank line between them: `Jun 24 — **key phrase** rest of the sentence.` The oldest entry is the origin (bullet 2 on the board), told in words: who asked, where, when.
  - **Leave out everything that serves only the vault:** message numbers, call timecodes, ledger ids (`(#N)`), channel slugs, `Source:` clauses, `[[ ]]` links, and relative words like "today" (the entry's date carries the time). Name the place in plain words instead ("in the client group", "on the weekly call").
  - The references stay in `Tasks.md`, which keeps its own two-bullet format (`System/CLAUDE.md` §3).
  - **A context update adds a new dated entry at the top;** it never rewrites the older entries. Keep about the four newest; drop the oldest middle entries before the origin line.
- `Tasks.md` carries no app IDs on its lines; the ID map (`System/Task app map.md`) links them.

## Direction

You may act in either place. The vault stays the record: after a sync, the app never holds a task the vault lacks, and an app-only task is copied into `Tasks.md` on the next pull. If the same field changed in both places since the last pull, the later change wins and the chat names it.

### App → vault (your actions in the app, copied on every pull)

| Your action in the app | Vault edit in `Tasks.md` |
|---|---|
| Completes a task | `[x]` + `✅ <date>`; swept on the next sync as usual |
| Completes a recurring task | `📅` → the app's next date; no `[x]` |
| Changes the due date | `📅` → the new date, re-bucket |
| Removes the due date | drop `📅`, move to Backlog |
| Changes priority | the priority marker per "Setup" |
| Adds a comment | a backtick bullet under the task, verbatim: `` - `<comment>` ``; then the overrides apply (`System/CLAUDE.md` §10: Done, Moved to, Not mine, Waiting on …) |
| Adds or removes `waiting` / `deliverable` | `#waiting` / `#deliverable` on the line |
| Adds a task | a new task in the section its client label names, `📅` from the app; add its ID to the map file |
| Deletes a task | remove it from `Tasks.md`; treat it as `Not a task` for the 30-day dedup |
| Edits title or description | copy the title; a description edit is lost on the next bullet-1 rewrite, so use comments to talk to the vault |

### Vault → app (so the two stay duplicates)

- **Every task any run creates** (sync, execution, `process`, ad-hoc) goes to the app in the same run, with its client label, priority, due and description, and its ID joins the map file. A run that writes a task and skips the app is `protocol-incomplete: task app — <task> not pushed`.
- **A bullet-1 rewrite** adds a new dated entry at the top of the app description (format above), a day-count refresh included.
- **A task the vault closes** (backtick `Done`, a delivery event) is completed in the app.
- Nothing else is pushed: board order, buckets and the Brief stay vault-only.

## Pull procedure (every sync, before Ingest; also on "pull task app")

1. Read the app's activity from `last_pull_utc` to now for the project, all event types, paginated to the end (Todoist: `find-activity`). Then the comments for the same window (`find-activity` with `objectType: comment`).
2. For each event, look up the task ID in `System/Task app map.md` with grep and apply the "App → vault" table. An ID not in the map with `added` = a new task from you.
3. Cross-check: list the project's open tasks (all pages; Todoist: `find-tasks`) against the open tasks on the board, by count and by title (`N open = N on the board`). An open vault task with no match in the app and no event = flag it in chat, never guess.
4. Set `last_pull_utc` to the read time. Name the pull in the Log entry: `task app: N events · N completions · N comments · N new · N date moves`.
5. A failed or denied read = `protocol-incomplete: task app — <reason>` in the Log and a line in the Brief. Never a silent pass.

The pull runs before Ingest so your app actions count as your own edits (source precedence 1–2, `System/CLAUDE.md` §9a) before the sweep's candidates are reconciled.

## Friday drift check

The Friday sync checks the week from the Log entries and chat:

- a `task app:` line on every sync, and no `protocol-incomplete: task app`;
- comments that did not reach `Tasks.md`, and completions or date moves that drifted;
- tasks a run created that never reached the app;
- reads that failed on the activity-history limit;
- a task open in the app and closed in the vault, or the reverse (the count-and-title cross-check).

Each drift found is fixed in the same run and named in the Log entry.

## ID map

The map lives in its own file, `System/Task app map.md`, so this file stays small: the orchestrator loads the rules on every run that touches a task, and a map of a few hundred rows would ride along each time. **Look IDs up with grep; never load the map in full.** New rows go at its bottom, under a line that names the run. A closure, a retitle or a reopen is a dated line below the tables.
