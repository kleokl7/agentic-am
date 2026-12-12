# Set up your private vault

## 1. Start with the example

Clone the template, then disconnect its public remote **before adding any private information**. For a new clone, run `git remote remove origin`. Keep it local or add a private remote you control. Verify its owner and visibility before any push.

Run the [offline checks](README.md#try-it-offline) while the example is intact. Open the folder as an Obsidian vault and install the Tasks community plugin if you want checkbox controls. Open Claude Code from that folder. The root `CLAUDE.md` imports [the operating instructions](System/CLAUDE.md).

## 2. Personalize the rules

- Set your name, agency and working timezone in `System/CLAUDE.md`. Use explicit report dates and capture timestamps with UTC offsets.
- In `System/State/settings.json` set `internal` to the exact internal heading, brackets included. Keep its roster status `active (internal)`. Leave `sources` empty for local use.
- In `System/State/calendar.json` list inclusive leave ranges. For example, `{"leave":[["2027-01-11","2027-01-15"]]}` excludes those five days. Routine schedules use weekdays. A promised deadline keeps its original date.
- Private paths default to `Private/` and `Quick note.md`. Keep the exclusions in the instructions, `.gitignore`, `lint.py` and `writer.py` consistent. Store secrets and raw exports outside the vault.
- Use [Aliases](System/Aliases.md) for names. Only set `CLIENT_ALIASES` in `.scripts/validate_tasks.py` when two separate board sections deliberately share a task identity.

## 3. Replace the fictional records once

Use these steps only in a new copy. Existing vaults should follow the migration section below.

1. Replace the example rows in [the roster](System/ClientRoster.md). Keep its table headings and column order. Set the role, thresholds in working days, contacts, coverage and rank. Register active, internal and light accounts. Keep archived clients separate.
2. Replace the example accounts, people, aliases, source rows, meeting notes, archive items and advice entries. Keep the schema files. For each external client create `[Client]/Deliverables/Deliverables.md` using [Templates](System/Templates.md). Use real dates and sources. List standup cadences in Scope, for example `- Social · Daily post · Mon–Fri`.
3. Replace the contents of `Tasks.md` with a title, a `## Brief` callout ending in `No full sync` and a `## Client name` heading for each roster row in order. Write `No outstanding tasks.` under an empty account. Use [Task rules](System/Task%20rules.md) for any actual tasks.
4. For an empty start, replace the fictional data in `System/State/tasks.json` and `commitments.json` with `{}` and `occurrences.json` with `[]`. Keep the empty history arrays and untouched checkpoint. If adding real tasks now, give each a local ID. Keep the state files in your private vault under version control.
5. Review and commit this initial replacement locally before the first audit. The audit compares against HEAD and will flag removed identities if the last commit still contains the examples. Generate fresh views in a private temporary folder with `python3 .scripts/workflow.py views --output /absolute/path/outside/the/vault`. Review the four files and replace the corresponding example views. Use actual dates after this point.

## 4. Connect only the sources you use

Local Inbox and meeting notes are always available. The [registry](System/Surfaces.md) supplies channel IDs and optional destinations. Remove unused examples. Keep the helper scripts for the offline tests.

| Source | Configuration |
|---|---|
| Calendar and recorder | Add `"calendar"` and/or `"recorder"` to the `sources` array in settings. Connect the corresponding read tools. |
| Slack | Replace example IDs in the relevant tables. Use one row per channel, `client` for a direct channel and `✓` for an active DM. Check older thread replies. |
| Telegram | Follow the setup at the top of `.scripts/telegram_read.py`. Use a separate Telethon environment and private session folder. Register only authorized numeric IDs. |
| Content calendar and reports | Set the standup sources in the registry. Match `calendar:` and `link:` names in Scope. Run `python3 .scripts/standup.py --date YYYY-MM-DD`. Exit 4 means no configured sources. Use the cadence lines alone when offline. |
| Secondary task app | Follow [Task app](System/Task%20app.md). Leave it off to work entirely in the vault. |
| Private client repositories | Follow [BrainSync](System/BrainSync.md). Keep `Push` off until you verify the remote, permissions, allowed content and schedule. |

Copy `.claude/settings.example.json` to the ignored `.claude/settings.local.json` if useful. Replace or remove all placeholder permissions. Connect your own tools in Claude Code. Grant only the specific reads and writes you intend to allow.

## 5. First run

Review `python3 .scripts/sweep.py plan --mode daily`. Check the actual read list and destinations. No configured direct contact route means silence and reply coverage remain unknown. The first window starts seven days back with a 30-minute overlap. Set an earlier ISO timestamp with offset in the fresh checkpoint's `bootstrap` if needed.

Ask Claude Code for `sync`. Review the Brief, [daily view](System/Index.md), coverage gaps and hygiene findings. Reports are prepared on request. [Sync](System/Sync.md) explains retries, evidence and the local commit. Nothing here creates a timer.

## Migrating an existing vault

Back up your private data first. Bring over the operating rules, helpers and tests separately. Preserve your records, configuration and annotations. Keep existing IDs and thresholds. Map each action, pause and pending decision using [Task rules](System/Task%20rules.md). Import unresolved questions and deliveries with their original evidence. Never replace live state with the example JSON. Reconcile the first read against the last verified coverage for each source. Review all differences before enabling any mirror or push.
