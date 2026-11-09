# Setup — make it yours

About 30–45 minutes. You'll replace the fictional **Acme Protocol** / **Nova** example with your real portfolio, register your surfaces, decide where you track tasks, turn on the optional modules you want, and wire up Claude. Work top to bottom.

## 0. Get the vault open — and cut it loose from this repo

1. Clone or copy this repo into a new folder.
2. **Remove or replace the `origin` remote right away.** A clone still points at this public template, and sync runs push. Run one of:
   ```
   git remote remove origin                                  # local only for now
   git remote set-url origin <your-private-vault-repo-url>   # your own PRIVATE repo
   ```
   Your vault will hold client names, transcripts and IDs; it must only ever push to a private repo you own. The sync also has a push guard (`System/CLAUDE.md §3`) that refuses a public remote — treat it as a backstop, not the plan. If you copied the files instead of cloning, run `git init` (every run commits itself, and the between-run diff is read from that history).
3. **Open the folder as an Obsidian vault** (Obsidian → Open folder as vault) and install the **Tasks** community plugin (the `- [ ]` / `📅` / `🔺` / `🔁` conventions come from it).
4. Make sure `python3` is on your path. The scripts in `.scripts/` use only the standard library (the optional Telegram read is the exception, step 7).
5. Open the folder in Claude Code (`claude` from inside it). Claude reads the root `CLAUDE.md` stub, which imports `System/CLAUDE.md`. **Edit `System/CLAUDE.md`, never the stub.**

## 1. Set who you are — `System/CLAUDE.md §1–§2`

- Replace `[YOUR NAME]` and `[Your Agency]`; set your title (AM / PM). Replace `[your-work-email]` in §9 — the recorder sweep finds your calls by it.
- **Co-lead coverage:** if you share accounts with a teammate who's off on a recurring day, keep the rule and record the arrangement in the roster's Role cell. Delete it if it doesn't apply.
- **Personal boundary (§2):** if you keep a private folder or scratch note in the vault, name its path in §2, in `.gitignore` (the shipped default is `Private/` + `Quick note.md`), and in the `CONFIG` block at the top of `.scripts/lint.py` so lint never reads it.
- **Design system (`System/Execution.md §4`):** if you produce client-facing documents, note where your agency's design system / voice rules live.

## 2. Fill in your portfolio — `System/ClientRoster.md`

This is the file you'll touch most. It's canonical — the fanout, the Brief, the thresholds and the board order all derive from it.

- Replace the example rows with your real clients. For each: **Status** (`active` → one full sweep agent · `light` → the shared light agent for parked, blocked-unsigned or quiet accounts · `archived` → skipped, listed with its date and where its loops went), **Role** (what you do on the account: AM lead, PM, support, single deliverable…), **thresholds**, **Msgs** (whether you hold the client-facing comms and get Client + Team message blocks in the weekly digest), **Push** (client-brain repo, step 7), **Key contacts**, **Focus**.
- **Thresholds live on the roster row** (silence / blocker / reply, in days) and **follow your role, not the client:** lead `3 / 5 / 2` · non-lead `7 / 10 / 3` · internal `off / 7 / off`. Retier in the same edit as a role change. **An active row with no thresholds is `protocol-incomplete`, not a default.** A parked account keeps its thresholds and its agent — silence is bought with `red-accepted:` in its Health block, never by loosening the tier.
- Set the **board rank** (the order clients appear in `Tasks.md`; `[Agency internal]` always first).
- Fill **Team routing**: the senior people whose direct tasking creates a task without role triage (the example uses Morgan), and who leads or covers which account.
- Read the **handover rule** (`System/CLAUDE.md §1`): when an account changes hands, every open loop is named to a receiver.

Then mirror the client set into `Tasks.md` (one `## [Client]` heading each in rank order, `No outstanding tasks` under empty ones; keep `## [Agency internal]` first) and give each active client a folder like `Acme Protocol/` with a `Deliverables/Deliverables.md` (copy the Acme one — it shows Scope / Contract / Spend / Delivery log / Notes / Trajectory / Health).

## 3. Add your standup cadence — each `Deliverables.md` Scope

The day's first sync writes a `### Standup` block per client: today's deliverables, what's in progress, what's done. It builds "today" from the `**Daily standup**` lines in each client's Scope:

```
**Daily standup** — the sync builds Acme Protocol's `### Standup` from these lines (CLAUDE.md §7a):
- X post · one post on the client account · Mon–Fri
- Newsletter · the weekly send · Thu
```

Give every recurring daily or weekly deliverable a line, and give each line its matching 🔁 recurring task in the client's `Tasks.md` section (`System/Schemas.md` "Task format"). A client with no recurring deliverables needs no lines.

## 4. Register your surfaces — `System/Surfaces.md`

The sync reads Slack **by channel ID**, not by search (private channels are invisible to search — the #1 thing that silently breaks sweeps).

- **Harvest channel IDs:** in Slack, open a channel → channel name → "About" → copy the ID at the bottom (`C0…`). Or use the Slack MCP `slack_search_channels` with `channel_types=public_channel,private_channel`.
- **Harvest user IDs** for DMs (`U0…`): a person's profile → "Copy member ID".
- Replace every `C0XXXXXXXXX` / `U0XXXXXXXXX` placeholder: agency-internal channels, per-client channels, DMs.
- Fill the **"Slack tool rule"** block (primary `[your-slack-mcp-server]`, fallback). The fanout prompts copy it, and agents report which server worked, so a flip between connected servers gets caught.
- Set `last_confirmed:` to today. The Friday sync re-confirms the registry and runs channel discovery.

## 5. Choose where you track tasks

**`Tasks.md` in the vault is always the tracking location** — the sync reads and writes it, the validator gates it, the done-sweep archives from it. What you choose is whether a second app mirrors it.

- **(a) Vault only — the default.** Leave `System/Task app.md` at `status: off` (or delete it). Nothing else to do.
- **(b) Vault + a secondary app** (Todoist is the worked example; any task app with an MCP connector works the same way):
  1. Connect the app's MCP server (step 8) and allow its read and write tools.
  2. In the app, create one project for this work and **one label per client**, in board-rank order; add the state labels (`waiting`, `deliverable`, `upsell`) and the filter view the module describes.
  3. In `System/Task app.md`, set `status: on`, `app:`, and `project_id:`.
  4. Run `pull task app` once. From then on every sync pulls your app actions (completions, date moves, comments, new tasks) into `Tasks.md`, and every task any run creates goes to the app in the same run; its ID lands in `System/Task app map.md`, which runs look up by grep.

  You can switch back at any time: set `status: off`. The vault board is complete either way.

## 6. Read the Watchboard once — `System/Watchboard.md`

The Brief reports only what trips one of ten conditions, each read against the thresholds you set on the roster (step 2). You don't need to edit this file to start. Start loose; the **Friday tuning** pass counts the week's trips, flags a condition that fires every day (mis-set) or never (dead), and bumps `last_tuned`.

## 7. Optional modules — turn on what you have, delete the rest

- **Client brain repos** (`System/BrainSync.md` + Surfaces "Client brain repos"): if you keep a private repo per client for its screened history, register each one (repo, local clone, push cadence) and set the roster's Push cell. Every sync pushes the day's context to repos with a cadence. **Don't use it?** Delete `System/BrainSync.md`, the Surfaces section and the Push column.
- **Telegram read** (Surfaces "Telegram chats" + `.scripts/telegram_read.py` / `telegram_read.sh`): a read-only sweep of your client Telegram groups through your own Telethon session (`[your-telegram-account]`). Create a venv with Telethon, log the session in once by hand outside Claude, set the session folder and the venv's python in the script's `CONFIG` block / the env vars it names, and add one row per chat (`chat_id`, `every sync` / `skip`). It never posts and never marks anything read. **Don't use it?** Delete the Surfaces section and the two scripts; the pre-flight step drops out.
- **Content-calendar standup source** (Surfaces "Standup sources" + `.scripts/standup.py`): if your content lives on a calendar board with an API, register the board URL (`https://[your-calendar-board]`), the token (`BOARD_API_TOKEN` in your board project's `.env.local`, read in place, never printed) and one row per client project; a "pipeline" row adds the link from any automated daily report that writes a last-ping state file. **Don't use it?** Delete the section; the standup is built from the cadence lines alone.
- **Secondary task app** — step 5.

## 8. Wire up Claude + MCP — `.claude/`

1. Copy the example settings to your local (gitignored) file:
   ```
   cp .claude/settings.example.json .claude/settings.local.json
   ```
2. **Connect the MCP servers** you use, in an interactive Claude session (`claude mcp` or `/mcp`): Slack, Google Calendar, your meeting recorder (e.g. Fireflies, Fathom), optionally Google Drive and your task app.
3. Add the read tools to the `permissions.allow` list (e.g. `mcp__<server>__slack_read_channel`, `list_events`, the recorder's list/get tools) — the recorder sweep and the fanout run headless, so a tool that asks for permission fails the read. Add `Bash(.scripts/telegram_read.sh *)` if you use the Telegram read.
4. **Never put API tokens or keys in a committed file.** `settings.local.json` is gitignored for this reason.

## 9. Sanity-check the scripts

The example board is frozen at **2026-06-24**, so pass that date where a script reads "today":

```
python3 .scripts/validate_tasks.py --date 2026-06-24     # 0 errors on the scaffold board
python3 .scripts/lint.py --date 2026-06-24               # prints its sections, exit 0 (the sync adds --write to replace System/Vault hygiene.md)
python3 .scripts/rotate.py --dry-run                     # nothing to rotate yet
python3 -m unittest discover -s .scripts/tests           # all pass
```

Without `--date`, the validator warns that the June tasks sit in the wrong buckets — that is the validator working.

## 10. Clear the example, then first run

- Delete the fictional bits: the Acme / Nova / `[Client C]` rows in `ClientRoster.md` and `Surfaces.md`, their sections and the example Brief + standup in `Tasks.md`, `Archive/Tasks Archive.md` entries, the example rows in `System/Advice ledger.md` and `System/Aliases.md`, the example pages in `People/` and `Companies/` (keep `_TEMPLATE.md`), and the `Acme Protocol/` + `Nova/` folders (once you've copied their shape).
- Run your first sync:
  ```
  sync
  ```
  Claude fans out (recorder sweep included), ingests, validates the board, writes the Brief at the top of `Tasks.md` and in chat, writes the day's standups, direct-writes entity and Deliverables updates with a "Changed this run" list, logs, commits, and pushes only if your remote is private. Read the coverage line — on day one expect `unverifiable` where thresholds or surfaces are still missing. Then try `work on [task]` and `process inbox`, and `Monday report` / `Friday report` on those days.

## How the system stays honest

- Every required step that gets skipped is logged as `protocol-incomplete` in `System/Log.md` — never a silent pass. A failed read is never recorded as empty; an unverifiable condition is never counted as quiet.
- Tasks are **direct-written** and then **validated** (`.scripts/validate_tasks.py`, read-only — errors block, warnings need a logged disposition). Entity, Deliverables and registry changes are **direct-written too** and listed in "Changed this run"; say `revert <item>` (or write `` `Revert` `` under the line) to undo one.
- Every run makes **one commit** and checks its `Writes:` list against `git show --stat`. A claimed write that never happened is logged as a mismatch.
- The `💡` lines are deduped against `System/Advice ledger.md`, so you are never pitched the same idea twice; `Decide:` tasks escalate on their own if you don't answer.
- The schema is meant to **evolve**: when Claude sees you do something 3+ times, or you say "from now on…", it proposes a Schema Update. Run `review schema` quarterly; the Friday sync tunes the Watchboard from real trips.

## Keeping the template clean

Your live vault is a **separate private repo**. Don't commit real client data, transcripts, or IDs back into this template — it should stay generic so the next teammate can clone it fresh.
