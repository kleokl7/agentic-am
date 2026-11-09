# Agentic AM

A replicable **account-manager / project-manager operating system** built on [Obsidian](https://obsidian.md) + [Claude Code](https://claude.com/claude-code). It turns a plain Markdown vault into a second brain that keeps your task board, sweeps every client surface (Slack, calendar, meeting recordings, inbox, optionally Telegram), writes a short **Brief** that reports only what changed, and keeps an entity graph of your people and companies current.

This repo is a **clone-and-go template**. It ships with the full system logic, an empty scaffold, a small set of Python scripts, and a fictional worked example (clients **Acme Protocol** and **Nova**). Fill in your own portfolio and you're running. Nothing here is real client data.

> Originally one AM's personal setup, generalized so anyone on a team can run it for their own book of business. This is the **October 2026 cut**: the board-first Brief, direct-write everywhere, a daily standup, a recorder sweep, and four optional modules. If you cloned the August cut, read [What changed in this cut](#what-changed-in-this-cut).

## What it does

Say `sync` (or `daily report`, `Monday report`, `Friday report`) and Claude will:

1. **Fan out** one agent per active client, one light agent for parked accounts, and shared agents for agency-internal Slack + DMs, the calendar, and your meeting recorder — reading every surface once, in full, **by channel ID** (private channels never fall out of the sweep). Optional: a read-only Telegram sweep first.
2. **Copy new recordings into the vault** (the recorder sweep): every call from the trailing 7 days that you were on becomes a meeting note with its summary and transcript, never overwriting a note.
3. **Ingest** — extract every action item from the raw evidence (transcripts beat AI summaries for ownership), dedup it against the board and the last 30 days of done/refused tasks, **direct-write** it into `Tasks.md`, and run a read-only validator so a bad write fails loudly.
4. **Run two engines over the evidence** — the **Watchboard** (ten mechanical conditions per client, with thresholds on the roster row: silence, blocked asks, unanswered replies, money, deadlines, health, trajectory, coverage…) and the **Intelligence layer** (fourteen judgment lenses that produce at most two `💡` lines a sync, deduped against an advice ledger so nothing is pitched twice).
5. **Write the Brief** — a ≤ 15-line `> [!brief]` callout at the top of `Tasks.md`, printed in chat too, headed by the count of new alarms (`N new alarms · N carried`) and closed by a coverage line (`Checked N of M clients, X of Y conditions…`). A condition that trips on an existing task rewrites that task; a decision only you can make becomes a `Decide: A or B?` task you answer in a backtick. Mondays and Fridays add a weekly digest in chat: client table, next week, coaching, spend, industry watch, ready-to-send client and team messages.
6. **Write the standup** — on the day's first sync, a `### Standup` block per client (today's cadence deliverables, in progress, done) for you to send to the team.
7. **Direct-write** entity-graph, Deliverables and registry updates, then show a **"Changed this run"** list (one line per file). `revert <item>` undoes any of it.
8. **Lint** the vault (`lint.py --write`, after the Brief is written, so it checks the day's Brief), refresh a cross-client `System/Index.md` of open items only, write one Log entry, make **one commit**, verify its own `Writes:` list against that commit, and push to your vault's **private** remote (never to a public repo).

Other triggers: `work on [task]` (execution with drafts and a send gate), `process meeting notes`, `process inbox`, `lint vault`, `review schema`, and for the optional modules `pull task app` and `push brain`. Full list → `System/CLAUDE.md §11`.

## Where your tasks live

**Always in the vault.** `Tasks.md` is the task tracking location in every setup: the sync reads and writes it, the validator gates it, and the dedup, done-sweep and archive run on it.

**A second app is your choice.** If you would rather work from a task app on your phone or desktop, turn on the optional **secondary task app** module (`System/Task app.md`, Todoist as the worked example). Then you can act in either place: every sync pulls what you did in the app (completions, date moves, comments, new tasks) into `Tasks.md`, and every task Claude creates goes to the app in the same run. Leave it `status: off` (the default) and the vault is all there is.

## The idea behind it

The design follows Andrej Karpathy's "LLM wiki" pattern — three layers:

- **Sources** (raw, append-only): meeting notes, Slack, calendar, inbox, Telegram dumps.
- **Wiki** (curated state): `People/`, `Companies/`, `Deliverables.md`, `Tasks.md`, `System/Index.md`.
- **Schema** (the rules): `System/CLAUDE.md` + the rest of `System/`.

…run through three operations: **Ingest** (sources → wiki), **Query** (wiki → the Brief), **Lint** (wiki integrity). Every "remember to…" is turned into a structural check that fails loudly in `System/Log.md`, so nothing drops silently — a surface that failed to read is never recorded as empty, an unverifiable condition is never counted as quiet, and a claimed write is checked against the git commit that should contain it.

## Layout

| Path | What it is |
|---|---|
| `CLAUDE.md` | One-line import stub. **Never edit** — it loads `System/CLAUDE.md`. |
| `System/CLAUDE.md` | The orchestrator. Core protocols; loads the rest of `System/` on demand. Start here. |
| `System/Templates.md` | Every output shape: the Brief, the standup, the weekly digest, the change list, agent prompts, manifests, the Deliverables schema, Log entries. |
| `System/Watchboard.md` | The ten conditions that earn a line, severity, the coverage line, Friday tuning. |
| `System/Intelligence.md` · `System/Advice ledger.md` | The judgment layer (fourteen lenses → `💡` lines, the analysis-trigger catalogue) and the ledger that stops repeats and tracks follow-through. |
| `System/Schemas.md` | Task format (states, priorities, the two-bullet context contract), the ownership decision table, the validator contract, the lint checklist, how rules evolve. |
| `System/Execution.md` | How `work on [task]` runs: task state, `/[Client]/Drafts/`, house style, the send gate. |
| `System/ClientRoster.md` | **Your portfolio.** Status (`active` / `light` / `archived`), role, thresholds, contacts, board rank, message scope. The file you edit most. |
| `System/Surfaces.md` | Slack channel + DM registry (read by ID), and the registries for the optional modules: Telegram chats, client-brain repos, standup sources. |
| `System/Aliases.md` | Name resolution: nicknames, recorder mis-hearings, two people with one first name, brand vs legal entity. |
| `System/Task app.md` · `System/Task app map.md` | Optional: the secondary task app (Todoist example) and its ID map (looked up by grep, never loaded in full). Ships `status: off`. |
| `System/BrainSync.md` | Optional: push each client's context to a private per-client "client brain" repo. Delete if you have none. |
| `System/Log.md` · `System/Index.md` · `System/Vault hygiene.md` | Run log, cross-client dashboard, lint output (all machine-written). |
| `.scripts/` | Python 3, standard library only (Telegram read excepted): `validate_tasks.py` (read-only board validator), `lint.py` + `lint_rules.py` (mechanical lint; private paths and the internal account in its `CONFIG` block), `rotate.py` (14-day Log rotation), `resort_timeline.py` (entity Timeline re-sort), `confirm_ages.py` (ages of `[confirm:]` markers), `standup.py` (standup sources), `telegram_read.py` + `telegram_read.sh` (optional read-only Telegram sweep, needs Telethon), `tests/`. |
| `Tasks.md` | The task board: the Brief callout on top, then per-client sections bucketed by due date. |
| `Inbox.md` | Quick-capture surface. |
| `Archive/Tasks Archive.md` | Done history. |
| `People/` · `Companies/` | The entity graph (Current Understanding + append-only Timeline). `_TEMPLATE.md` in each. |
| `Acme Protocol/` · `Nova/` | Fictional example client folders (Deliverables with Scope, Spend, Delivery log, Trajectory, Health; Acme also has a meeting note). Matching example pages in `People/` + `Companies/`. |
| `.claude/settings.example.json` | Sanitized settings — copy to `settings.local.json`, add your MCP tools. No secrets. |

## Optional modules

Each one is off or empty in the template; turn on only what you have.

| Module | What it adds | Lives in |
|---|---|---|
| Secondary task app | Your tasks in an app as well as the vault, kept in step every sync | `System/Task app.md` |
| Client brain repos | A private repo per client that each sync pushes the day's screened context to | `System/BrainSync.md` + Surfaces "Client brain repos" |
| Telegram read | A read-only sweep of your client Telegram groups through your own Telethon session | Surfaces "Telegram chats" + `.scripts/telegram_read.*` |
| Content-calendar standup source | Today's cards from your content-calendar board (and daily pipeline reports) in each client's standup | Surfaces "Standup sources" + `.scripts/standup.py` |

## Get started

See **[SETUP.md](SETUP.md)** — about 30–45 minutes to make it yours.

## Requirements

- Obsidian (with the Tasks community plugin for the checkbox/emoji conventions).
- Claude Code.
- Python 3 for the scripts (standard library only, except the optional Telegram read, which needs Telethon in its own venv).
- MCP connectors for the surfaces you sweep: Slack, Google Calendar, a meeting recorder (e.g. Fireflies, Fathom), optionally Google Drive and a task app. The system degrades loudly, not silently — a surface you don't have is marked `not-swept`, never skipped without a trace.

## What changed in this cut

If you cloned the August 2026 cut, the main moves:

- **`Daily.md` is gone.** The Brief is a ≤ 15-line callout at the top of `Tasks.md` (and in chat), replaced on the day's first sync and updated in place on a same-day `sync`. Weeklies are a chat-only digest. The old section-by-section daily (`Do this first`, `Needs you today`, `⚖️ Your call`…) is retired.
- **Direct-write everything.** Entity, Deliverables and registry updates no longer go through proposal blocks; each run shows a "Changed this run" list and `revert <item>` undoes a line. Only `System/CLAUDE.md` and `System/Schemas.md` changes are still proposed first.
- **Decisions are tasks.** `⚖️ Your call` lines became `Decide: A or B?` tasks with escalation by age.
- **Tasks:** a two-bullet context contract (bullet 1 = state + next move, rewritten in place; bullet 2 = `Since <date> —` origin), a priority marker on every open task with fixed meanings, an ordered ownership decision table, 30-day memory of refused tasks, and 🔁 tasks for daily cadence deliverables.
- **Status is `active` / `light` / `archived`**, and the thresholds moved onto the roster row (they follow your role: lead · non-lead · internal).
- **The daily standup** per client, from the Scope cadence lines and an optional content-calendar board.
- **The recorder sweep** runs every sync (it replaced "never auto-fetch from the recorder").
- **Aliases** have their own file, `System/Aliases.md`.
- **One commit per run**, and sync runs **push to your private vault remote** — with a guard that refuses to push to a public repo or to this template.
- **Modules:** the shared "Team Brain" read surface is gone; in its place are optional per-client **client brain repos** (write targets), an optional **Telegram read**, and an optional **secondary task app** — with the vault always the task tracking location.
- **Retired triggers:** `help me refocus`, `prep [client]`, `review tasks`, `enrich [[entity]]`, `Update daily report`.
- **Fictional cast renamed:** leadership is now **Morgan**, the co-lead is **Riley**.

## Safety

- **Never commit secrets.** `settings.local.json`, `.env`, and `*.token`/`*.key` are gitignored. The shipped `settings.example.json` has none. The board and Telegram scripts read their tokens and sessions in place and never print them.
- **Your live vault must not push here.** Right after cloning, remove or replace the `origin` remote (see SETUP step 0). The sync's push guard also refuses to push to the template or to any public repo, but don't rely on it alone.
- This template contains **no real client data**. Keep it that way — your live vault should be a separate private repo.
