# Agentic AM

A replicable **account-manager / project-manager operating system** built on [Obsidian](https://obsidian.md) + [Claude Code](https://claude.com/claude-code). It turns a plain Markdown vault into a second brain that maintains your task board, sweeps every client surface (Slack, calendar, meeting transcripts, inbox, optionally a shared team-brain repo), writes an **exception brief** that only reports what changed, and keeps an entity graph of your people and companies current.

This repo is a **clone-and-go template**. It ships with the full system logic, an empty scaffold, four small Python scripts, and one fictional worked example (client **Acme Protocol**). Fill in your own portfolio and you're running. Nothing here is real client data.

> Originally one AM's personal setup; generalized so anyone on a team can run it for their own book of business. This is the second major cut, **leaned in Aug 2026** (the system files lost about half their bulk with no rule removed — one home per fact, no history) — see [What changed](#what-changed-in-this-cut) if you cloned the first.

## What it does

Run `daily report` (or `Monday report` / `Friday report`) and Claude will:

1. **Pull the shared team brain** (optional) and **fan out** one agent per active client + shared agents for Slack-internal, DMs, and calendar — reading every surface once, in full, by channel ID (private channels never fall out of the sweep).
2. **Ingest** — extract every action item from the raw evidence (transcripts win over AI summaries for ownership), reconcile against your board, **direct-write** tasks into `Tasks.md`, and run a read-only validator so a bad write fails loudly.
3. **Run two engines over the evidence** — the **Watchboard** (ten mechanical conditions per client: silence, money, deadlines, health, trajectory, coverage…) and the **Intelligence layer** (fourteen judgment lenses that produce at most four `💡` cards, deduped against an advice ledger so nothing is pitched twice).
4. **Write the brief** to `Daily.md` — *Do this first → Needs you today → What changed → Waiting on others → Gone quiet → Your day → 💡 Worth knowing → ⚖️ Your call*, closed by a coverage footer. A client that tripped nothing is a number in the header, not a line. Mondays and Fridays add the client table, spend review, coaching, industry watch, and ready-to-send client/team messages.
5. **Propose** entity-graph and deliverables updates in chat for your approval; delivery-log rows and the done-sweep write themselves.
6. **Lint** the vault, refresh a cross-cutting `System/Index.md`, commit the run locally, and verify its own write claims against the commit.

Other triggers: `help me refocus`, `prep [client]` (pre-call brief), `work on [task]` (execution with a send gate), `process meeting notes`, `process inbox`, `review tasks`, `lint vault`, `enrich [[entity]]`, `push brain` (optional). Full list → `System/CLAUDE.md §11`.

## The idea behind it

The design follows Andrej Karpathy's "LLM wiki" pattern — three layers:

- **Sources** (raw, append-only): meeting notes, Slack, calendar, inbox, the team brain.
- **Wiki** (curated state): `People/`, `Companies/`, `Deliverables.md`, `Tasks.md`, `System/Index.md`.
- **Schema** (the rules): `System/CLAUDE.md` + the rest of `System/`.

…run through three operations: **Ingest** (sources → wiki), **Query** (wiki → reports), **Lint** (wiki integrity). Every "remember to…" is turned into a structural check that fails loudly in `System/Log.md`, so nothing drops silently — a surface that failed to read is never recorded as empty, an unverifiable condition is never counted as quiet, and a claimed write is checked against the git commit that should contain it.

## Layout

| Path | What it is |
|---|---|
| `CLAUDE.md` | One-line import stub. **Never edit** — it loads `System/CLAUDE.md`. |
| `System/CLAUDE.md` | The orchestrator. Core protocols; loads the rest of `System/` on demand. Start here. |
| `System/Templates.md` | Canonical output shapes: report skeletons, agent prompts, manifest + Deliverables schemas, message blocks. |
| `System/Watchboard.md` | The ten conditions that earn a line in a report + **per-client thresholds** (you set these). |
| `System/Intelligence.md` · `System/Advice ledger.md` | The judgment layer: fourteen lenses → `💡` cards, the analysis-trigger catalogue (pattern → surface); the ledger that stops repeats and tracks follow-through. |
| `System/Schemas.md` | Task format + tags, the validator contract, the lint checklist, how rules evolve. |
| `System/Execution.md` | How `work on [task]` runs: task state, `/[Client]/Drafts/`, house style, the send gate. |
| `System/ClientRoster.md` | **Your portfolio.** Clients, roles, statuses, board rank, senior stakeholders. The file you edit most. |
| `System/Surfaces.md` | Slack channel + DM registry (read by ID) + the optional team-brain slug map. |
| `System/BrainSync.md` | Optional: vault → shared team-brain push. Delete if your team has no such repo. |
| `System/Log.md` · `System/Index.md` · `System/Vault hygiene.md` | Run-log, dashboard, lint output (all machine-written). |
| `.scripts/` | `validate_tasks.py` (read-only board validator), `lint.py` (mechanical lint — personal-boundary + internal-account names in its `CONFIG` block), `rotate.py` (30-day rotation), `resort_timeline.py` (entity timeline re-sort), `tests/`. Python 3, no dependencies. |
| `Tasks.md` | The active task board (per-client, bucketed by due date). |
| `Daily.md` · `Inbox.md` | Rolling report + quick-capture surface (your two daily hand-surfaces). |
| `Archive/Tasks Archive.md` | Done history. |
| `People/` · `Companies/` | The entity graph (Current Understanding + append-only Timeline). `_TEMPLATE.md` in each. |
| `Acme Protocol/` · `Nova/` | Fictional example client folders (Deliverables with Spend/Trajectory/Health; Acme also has a meeting note). Matching example pages in `People/` + `Companies/`. |
| `.claude/settings.example.json` | Sanitized settings — copy to `settings.local.json`, add your MCP tools. No secrets. |

## Get started

See **[SETUP.md](SETUP.md)** — about 30 minutes to make it yours.

## Requirements

- Obsidian (with the Tasks community plugin for the checkbox/emoji conventions).
- Claude Code.
- Python 3 (standard library only) for the four scripts.
- MCP connectors for the surfaces you sweep: Slack, Google Calendar, a meeting recorder (e.g. Fireflies, Fathom), optionally Google Drive. The system degrades gracefully — connect what you have; a surface you don't have is marked `not-swept`, never silently skipped.
- Optional: a shared team-brain git repo (client-side Telegram, transcripts, other AMs' notes) if your team runs one.

## What changed in this cut

If you cloned the first version (mid-2026), the main moves:

- **The report is an exception brief**, not a coaching essay. Ten mechanical conditions decide what earns a line; a judgment layer adds ≤4 cards; a coverage footer makes a quiet day distinguishable from a broken run.
- **`System/` holds the orchestrator and the machine files** (`Log.md`, `Index.md`, `Vault hygiene.md`); the root `CLAUDE.md` is a stub.
- **Tasks:** a `[>]` waiting-on-someone state, roll-forward for in-progress work, `#deliverable` trackers for team-owned work on your accounts, and a read-only validator that runs after every board write.
- **Deliverables:** `## Spend` and `## Trajectory` blocks, absolute dates only, a stale-fact guard, delivery-log rows written at sweep time.
- **Runs commit themselves** (local git, never pushed) and verify their own `Writes:` list against the commit.
- **Execution** (`work on [task]`) with drafts folders and a send gate; **handover rule** (a handover moves open loops, not account names); a **light tier** for standby / blocked accounts so nothing is swept by nobody.
- **Optional team-brain integration** as a read surface and a push target.
- **Lean system files.** Every protocol file was rewritten so each fact has one home: the roster holds portfolio state, `Templates.md` holds every shape and the Deliverables rules, `Intelligence.md` holds the analysis-trigger catalogue, `Surfaces.md` holds the one "Slack tool rule" the agent prompts copy. Read `System/CLAUDE.md` in one sitting; it is meant to fit.

## Safety

- **Never commit secrets.** `settings.local.json`, `.env`, and `*.token`/`*.key` are gitignored. The shipped `settings.example.json` has none.
- This template contains **no real client data**. Keep it that way — your live vault should be a separate private repo (or unversioned), not pushed back here.
