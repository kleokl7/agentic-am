# Agentic AM

An account management template for [Obsidian](https://obsidian.md) and [Claude Code](https://claude.com/claude-code). Keep personal work, client commitments and evidence together in a private folder. The board is Markdown. Small Python scripts check its consistency and generate the daily view.

**Try the [fictional board](Tasks.md) and [daily view](System/Index.md) before connecting anything.** [Setup](SETUP.md) walks through making your own private copy.

## What a sync does

Suppose you ask finance to verify an invoice. You can finish that task today. The invoice stays open with its owner and next review until a payment record confirms settlement. The same rule applies to client questions, approvals and deliveries.

| Ask Claude Code | Result |
|---|---|
| `quick sync` | Read changes, check open promises and refresh priorities. Preserve the day’s standups. |
| `sync` or `daily report` | Add client health, the calendar review, a Brief, standup drafts and the hygiene review. |
| `Monday report` | Add a weekly digest, scope and spend checks, upcoming decisions and an industry watch. |
| `Friday report` | Review the week, deliveries, missed sources, roles and thresholds. Check the rules and tests. |
| `process inbox` or `process meeting notes` | Route requests and update the board without moving sync positions. |
| `work on [task]` | Prepare a draft or work product for review. |

The agent reads authorized sources and prepares reports. The scripts plan the work and verify the records. They do not schedule jobs, log in or send messages. The optional Telegram reader and standup helper use your own configured connections.

## What changed in December

- Each source gets its own read position. A failed read remains due while a verified source can advance. Reports show coverage gaps and avoid repeating work already completed for the date.
- The daily view picks up to three actions and separates deadlines, waiting items and routines. Leave dates affect workday checks. It also shows relationship, delivery, commercial and communication risks.
- Each part of a question gets an ID. Each recurring event has its own date and evidence. A draft, a sent item and a published item have different meanings.
- A single writer checks for concurrent edits, applies only approved files and matches the run log to the commit.

## Read the system

| Question | Guide |
|---|---|
| What deserves a task? | [Task rules](System/Task%20rules.md) and [open commitments](System/State/Open%20commitments.md) |
| What gets checked? | [Sync](System/Sync.md), [Watchboard](System/Watchboard.md) and [source registry](System/Surfaces.md) |
| What goes into a report? | [Reporting](System/Reporting.md) and [delivery evidence](System/State/Delivery%20review.md) |
| How do I connect my tools? | [Setup](SETUP.md), [optional task mirror](System/Task%20app.md) and [private client repositories](System/BrainSync.md) |
| How are changes checked? | [Validation and lint](System/Schemas.md) and [working on a task](System/Execution.md) |

## Try it offline

Use Git and Python 3.10 or newer. Run from the repository root. The example is frozen on June 24, 2026.

```sh
python3 .scripts/validate_tasks.py --date 2026-06-24 --strict-warnings
python3 .scripts/workflow.py audit --date 2026-06-24
python3 .scripts/workflow.py index --date 2026-06-24
python3 .scripts/lint.py --date 2026-06-24
python3 -m unittest discover -s .scripts/tests
```

Use your own private repository for live work. Keep the public template free of client details, credentials, logs, local settings and exports.
