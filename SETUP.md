# Setup — make it yours

About 20 minutes. You'll replace the fictional **Acme Protocol** example with your real portfolio, register your surfaces, and wire up Claude. Work top to bottom.

## 0. Get the vault open

1. Copy this repo's contents into a new folder, and **open that folder as an Obsidian vault** (Obsidian → Open folder as vault).
2. Install the **Tasks** community plugin (the `- [ ]` / `📅` / `🔺` conventions in `Tasks.md` come from it).
3. Open the folder in Claude Code (`claude` from inside it). Claude reads `CLAUDE.md` automatically.

## 1. Set who you are — `CLAUDE.md §1`

- Replace `[YOUR NAME]` with your name; set your title (AM / PM).
- **Co-lead coverage rule:** if you share accounts with a teammate who's off on a recurring day, record the arrangement (whose account, which day you're sole lead). Delete the rule if it doesn't apply to you.
- **Personal boundary (§2):** if you keep a private folder or scratch note in the vault, name its path so Claude never reads it.

## 2. Fill in your portfolio — `System/ClientRoster.md`

This is the file you'll touch most. It's canonical — the fanout, reports, and sweeps all derive from it.

- Replace the example rows with your real clients. For each: **Status** (`active` / `standby` / `idle` / `temp-coverage`), **Role** (PM / AM / support / internal), **Key contact**, **Focus**.
- Set the **board rank** (the order clients appear in `Tasks.md`).
- List your **senior stakeholders** (the people whose direct tasking creates a task without role-triage — CLAUDE.md §9 exception).
- Note the clients you submit **client-facing weekly/monthly reports** for.

Then mirror the client set into `Tasks.md` (one `## [Client]` heading each, `No outstanding tasks` under empty ones) and give each active client a folder like `Acme Protocol/` with a `Deliverables/Deliverables.md` (copy the Acme one as a starting point).

## 3. Register your surfaces — `System/Surfaces.md`

Reports read Slack **by channel ID**, not by search (private channels are invisible to search — this is the #1 thing that silently breaks sweeps).

- **Harvest channel IDs:** in Slack, open a channel → channel name → "About" → copy the ID at the bottom (`C0…`). Or use the Slack MCP `slack_search_channels` with `channel_types=public_channel,private_channel`.
- **Harvest user IDs** for DMs (`U0…`): a person's profile → "Copy member ID".
- Replace every `C0XXXXXXXXX` / `U0XXXXXXXXX` placeholder. Fill the three sections: agency-internal channels, per-client channels, DMs.
- Set `last_confirmed:` to today. The Friday registry check re-confirms it.

## 4. Set up competitor watch (optional) — `System/CompetitiveWatch.md`

For each active client with a competitive angle, add a block: watch-list (competitors), sector keywords, watch sources. Skip clients where market watch isn't relevant. Deeper per-client analysis lives in `/[Client]/Competitive landscape.md` if you want it.

## 5. Wire up Claude + MCP — `.claude/`

1. Copy the example settings to your local (gitignored) file:
   ```
   cp .claude/settings.example.json .claude/settings.local.json
   ```
2. **Connect the MCP servers** you use, in an interactive Claude session (`claude mcp` or `/mcp`): Slack, Google Calendar, a meeting recorder (e.g. Fathom), optionally Google Drive.
3. Add the read tools you'll use to the `permissions.allow` list in `settings.local.json` (e.g. `mcp__<server>__slack_read_channel`, `list_events`, `get_meeting_transcript`). Names appear once a server is connected.
4. **Never put API tokens or keys in a committed file.** `settings.local.json` is gitignored for this reason.

## 6. Clear the example, then first run

- Delete the fictional bits: the Acme rows in `ClientRoster.md`, `CompetitiveWatch.md`, `Tasks.md`, `Archive/Tasks Archive.md`, and the whole `Acme Protocol/` folder (once you've copied its shape).
- Run your first report:
  ```
  daily report
  ```
  Claude fans out, ingests, writes `Daily.md`, and proposes entity/deliverables updates in chat. Then try `help me refocus` and `prep [client]`.

## How the system stays honest

- Every required step that gets skipped is logged as `protocol-incomplete` in `Log.md` — never a silent pass.
- Tasks are **direct-written** (no approval gate); entity + deliverables changes are **proposed in chat** for your `update all` / `skip`.
- The schema is meant to **evolve**: when Claude sees you do something 3+ times, or you say "from now on…", it proposes a Schema Update. Run `review schema` quarterly.

## Keeping the template clean

If you push your own live vault anywhere, make it a **separate private repo** — don't commit real client data, transcripts, or IDs back into this template. This repo should stay generic so the next teammate can clone it fresh.
