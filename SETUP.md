# Setup — make it yours

About 30 minutes. You'll replace the fictional **Acme Protocol** example with your real portfolio, register your surfaces, set your alert thresholds, and wire up Claude. Work top to bottom.

## 0. Get the vault open

1. Copy this repo's contents into a new folder, and **open that folder as an Obsidian vault** (Obsidian → Open folder as vault).
2. Install the **Tasks** community plugin (the `- [ ]` / `📅` / `🔺` conventions in `Tasks.md` come from it).
3. Make sure `python3` is on your path — the four scripts in `.scripts/` use only the standard library.
4. Open the folder in Claude Code (`claude` from inside it). Claude reads the root `CLAUDE.md` stub, which imports `System/CLAUDE.md`. **Edit `System/CLAUDE.md`, never the stub.**
5. `git init` if the folder isn't a repo yet — every run commits itself locally (never pushes), and the between-run diff is read from that history.

## 1. Set who you are — `System/CLAUDE.md §1`

- Replace `[YOUR NAME]` and `[Your Agency]`; set your title (AM / PM).
- **Co-lead coverage rule:** if you share accounts with a teammate who's off on a recurring day, record the arrangement (whose account, which day you're sole lead). Delete the rule if it doesn't apply.
- **Personal boundary (§2):** if you keep a private folder or scratch note in the vault, name its path in §2, in `.gitignore` (the shipped default is `Private/` + `Quick note.md`), and in the `CONFIG` block at the top of `.scripts/lint.py` so lint never reads it.
- **House style (`System/Execution.md §4`):** if you produce client-facing documents, note where your agency's design system / voice rules live.

## 2. Fill in your portfolio — `System/ClientRoster.md`

This is the file you'll touch most. It's canonical — the fanout, reports, and sweeps all derive from it.

- Replace the example rows with your real clients. For each: **Status** (`active` / `standby` / `idle` / `temp-coverage` / `blocked-unsigned`), **Role tier** (PM / AM lead / support / single-deliverable / on-call), **Key contact**, **Focus**. Status decides the sweep tier; role decides what execution Claude may propose. **A narrowed role never narrows the sweep.**
- Set the **board rank** (the order clients appear in `Tasks.md`).
- List your **senior stakeholders** (the people whose direct tasking creates a task without role-triage — `System/CLAUDE.md §9` exception).
- Note the clients you submit **client-facing weekly/monthly reports** for.
- Read the **handover rule**: when an account changes hands, every open loop is named to a receiver. Archived clients keep a line here with the date, the reason, and where their loops went.

Then mirror the client set into `Tasks.md` (one `## [Client]` heading each, `No outstanding tasks` under empty ones; keep the `## [Agency internal]` catch-all) and give each active client a folder like `Acme Protocol/` with a `Deliverables/Deliverables.md` (copy the Acme one — it shows Scope / Contract / Spend / Delivery log / Notes / Trajectory / Health).

## 3. Register your surfaces — `System/Surfaces.md`

Reports read Slack **by channel ID**, not by search (private channels are invisible to search — this is the #1 thing that silently breaks sweeps).

- **Harvest channel IDs:** in Slack, open a channel → channel name → "About" → copy the ID at the bottom (`C0…`). Or use the Slack MCP `slack_search_channels` with `channel_types=public_channel,private_channel`.
- **Harvest user IDs** for DMs (`U0…`): a person's profile → "Copy member ID".
- Replace every `C0XXXXXXXXX` / `U0XXXXXXXXX` placeholder. Fill the three sections: agency-internal channels, per-client channels, DMs.
- Set `last_confirmed:` to today. The Friday registry check re-confirms it.
- **Team brain (optional):** if your team runs a shared client-knowledge repo, fill the slug map + local path; otherwise delete that section, `System/BrainSync.md`, and the Brain rows in the orchestrator's loader table.

## 4. Set your alert thresholds — `System/Watchboard.md`

The daily brief only reports what trips one of ten conditions, and each condition reads a **per-client threshold row** (silence limits, reply limits, money aging, deadline horizons). Copy the Acme / Nova example rows for every client on your roster — **a client with no row is `protocol-incomplete`, not a default.** Set `last_tuned:` to today. Start loose; the Friday tuning pass tightens them from real trips.

## 5. Set up competitor watch (optional) — `System/CompetitiveWatch.md`

For each active client with a competitive angle, add a block: watch-list, sector keywords, watch sources. It runs **only** when you ask (`market watch [client]`); reports never nudge it.

## 6. Wire up Claude + MCP — `.claude/`

1. Copy the example settings to your local (gitignored) file:
   ```
   cp .claude/settings.example.json .claude/settings.local.json
   ```
2. **Connect the MCP servers** you use, in an interactive Claude session (`claude mcp` or `/mcp`): Slack, Google Calendar, a meeting recorder (e.g. Fireflies, Fathom), optionally Google Drive.
3. Add the read tools you'll use to the `permissions.allow` list (e.g. `mcp__<server>__slack_read_channel`, `list_events`). Names appear once a server is connected. If two Slack servers are connected, name the one you want in `System/Templates.md` (the fanout prompts carry a `[your-slack-mcp-server]` placeholder) — agents otherwise grab whichever answers first.
4. **Never put API tokens or keys in a committed file.** `settings.local.json` is gitignored for this reason.
5. Sanity-check the scripts once: `python3 .scripts/validate_tasks.py --date 2026-06-24` should report `0 errors` on the scaffold board (the example is frozen at June 2026 dates, so without `--date` it warns about buckets — that is the validator working); `python3 .scripts/lint.py` should print its sections, listing the frozen scaffold dates as offenders until you delete the example; `python3 .scripts/rotate.py --dry-run` should do nothing yet; `python3 -m unittest discover -s .scripts/tests` should pass.

## 7. Clear the example, then first run

- Delete the fictional bits: the Acme / Nova rows in `ClientRoster.md`, `Watchboard.md`, `CompetitiveWatch.md`, `Surfaces.md`, `BrainSync.md`, `Tasks.md`, `Archive/Tasks Archive.md`, the example rows in `System/Advice ledger.md`, the example pages in `People/` and `Companies/` (keep `_TEMPLATE.md`), and the `Acme Protocol/` + `Nova/` folders (once you've copied their shape).
- Run your first report:
  ```
  daily report
  ```
  Claude pulls the brain (if configured), fans out, ingests, validates the board, writes `Daily.md`, and proposes entity/deliverables updates in chat. Read the coverage footer — on day one, expect `unverifiable` where thresholds or surfaces are still missing. Then try `help me refocus`, `prep [client]`, and `work on [task]`.

## How the system stays honest

- Every required step that gets skipped is logged as `protocol-incomplete` in `System/Log.md` — never a silent pass. A failed read is never recorded as empty; an unverifiable condition is never counted as quiet.
- Tasks are **direct-written** (no approval gate) and then **validated** (`.scripts/validate_tasks.py`, read-only — errors block, warnings need a logged disposition). Entity + deliverables changes are **proposed in chat** for your `update all` / `skip`; delivery-log rows and the done-sweep write themselves.
- Every writing run **commits itself locally** and checks its `Writes:` list against `git show --stat` — a claimed write that never happened is logged as a mismatch.
- The `💡` cards are deduped against `System/Advice ledger.md`, so you are never pitched the same idea twice; `⚖️ Your call` lines escalate on their own if you don't answer.
- The schema is meant to **evolve**: when Claude sees you do something 3+ times, or you say "from now on…", it proposes a Schema Update. Run `review schema` quarterly; the Friday report tunes the Watchboard from real trips.

## Keeping the template clean

If you push your own live vault anywhere, make it a **separate private repo** — don't commit real client data, transcripts, or IDs back into this template. This repo should stay generic so the next teammate can clone it fresh.
