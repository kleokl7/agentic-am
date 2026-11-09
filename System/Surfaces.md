# Surfaces — Slack, DM, Telegram & client-brain registry

`last_confirmed: 2026-06-24` · `client_brains_confirmed: 2026-06-24` ← the Friday sync bumps both dates; lint flags >7 days.

> Every ID below is a placeholder (`C0XXXXXXXXX` / `U0XXXXXXXXX` / `-100XXXXXXXXXX`) and the rows are a **fictional worked example** (Acme Protocol, Nova, Dana, Morgan, Riley). Replace them with your real surfaces — `SETUP.md` §3 shows how to harvest the IDs. The two OPTIONAL modules (Telegram, client-brain repos) and the standup sources can be deleted whole if you don't use them.

Every surface the fanout sweeps. **Read by ID, not by search.** Tasks are not a surface here: the main thread reads `/Tasks.md`, and an optional secondary task app has its own module (`System/Task app.md`). Client Telegram, when set up, is read live and read-only ("Telegram chats" below), never posted to; a Desktop export is the fallback. Table cells are capped at 200 characters (lint); registry history lives in the Log.

## Slack tool rule

- **Primary:** `[your-slack-mcp-server]`'s `slack_read_channel`.
- **Fallback:** the account-linked Slack connector's `slack_read_channel`.
- Two or more Slack MCP servers may be exposed to a session, and **which one exposes the tool is environment state that changes between runs**: re-read it every run. Agents carry both names, try the primary first, and report which worked; that report is how a flip gets caught. When the exposed tool changes, update this block first.
- **Never** an auth-gated server that fails headless (one such server once burned every shared-surface row in a single run).

## Read rules

- `slack_read_channel` with `channel_id=<ID>` + `oldest=<Unix epoch of last_run_ts>` (never ISO). DMs: the person's `user_id` as `channel_id`. `last_run_ts` is the newest sweep-bearing `/System/Log.md` entry (`System/CLAUDE.md` §2).
- Private channels are invisible to `slack_search_channels` by default (that is why this registry exists); a discovery search must pass `channel_types=public_channel,private_channel`.
- Every row gets one state in the manifest: `✓ swept (N)` · `✗ read-OK-empty` · `⊘ read-FAILED (reason)` · `⊘ not-swept (reason)`. **`read-FAILED` ≠ `empty`.** Failed read → retry once by ID → mark failed. Never fall back to search. The merge gate re-reads a failed row once before accepting it as a gap.
- **Threads:** a top-level read misses in-window replies inside older threads. Where the tool allows, read threads carrying in-window replies; C3 and C9 take the later of the top-level and thread dates.
- **Freshness:** mention-harvest every sync (`<#CID|name>` refs not registered → "Un-triaged"). The Friday sync bumps `last_confirmed` and runs channel discovery (both channel types; each active client's name and brand names; the bare term `internal`). Channels are not reliably named after the client (a channel may carry the product or legal-entity name), so search the brand names too. Discovery by search is safe for discovery; the private-channel bug only bites when search replaces the read by ID.

## Telegram chats

**OPTIONAL module.** Delete this section (and `.scripts/telegram_read.*`) if your clients don't talk to you on Telegram; client Telegram is then an owned gap, named in every coverage line.

The read runs through a Telethon login of `[your-telegram-account]` (session folder and Python venv set in the CONFIG block of `.scripts/telegram_read.py` or by env var). It reads; it never posts, and it does not mark messages read. Your own messages appear from your own handle.

- **Run:** the main thread runs `.scripts/telegram_read.sh --since <last_run_ts ISO>` once in pre-flight, before the fanout (allow rule in `.claude/settings.local.json`). It reads every row below by `chat_id` and writes one dump per chat plus `manifest.json` to `~/.cache/agentic-am-telegram/<YYYY-MM-DD-HHMM>/`, outside the vault. Each client agent reads its own dump.
- **States:** `ok` with a count (0 = read-OK-empty) or `read-FAILED (reason)`, never collapsed. Exit 2 = the session is logged out: `protocol-incomplete: telegram — session not authorized`, C10 for every row, and a task for you to log in again. A denied run = `protocol-incomplete: telegram — <reason>`; then run the same command yourself with `!`.
- **Discovery:** `manifest.json` → `unregistered` lists active groups not in this table. Name a client-looking one in the Log for triage; a new account still needs your word (`System/CLAUDE.md` §1).
- **Fallback:** if the session read fails, a Telegram Desktop export of the chat (the `messages.html` inside its `ChatExport_YYYY-MM-DD` folder in your downloads, folder date ≥ `last_run_ts`) counts as the read.

The script reads this table by its column order (Client | Chat | chat_id | Read | Note) and only takes rows whose `chat_id` is a number, so **the two placeholder rows below are ignored until you replace them with real ids** (a group id starts `-100`, a small group's is a shorter negative number).

| Client | Chat | chat_id | Read | Note |
|---|---|---|---|---|
| Acme Protocol | Acme Protocol <> [Your Agency] | `-100XXXXXXXXXX` | every sync | *(example)* Dana is the client voice; finance asks land here too. |
| — | [a chat outside your book] | `-100XXXXXXXXXX` | skip | *(example)* known chat, not on the roster. |

`skip` rows are known chats outside the book: the script does not read them and discovery does not flag them. A client joining the roster flips its row to `every sync`. Name any active client that has no chat on this account below the table (a named gap, not a quiet one).

## Client brain repos — write targets

**OPTIONAL module.** Delete this section and `System/BrainSync.md` if your team keeps no per-client brain repos.

Private per-client repos owned by `[brain owner]`, each under its own `AGENTS.md`: screened raw sources with hashed manifests, cited knowledge pages, delivery trackers with stable ids, a dated `log/`, and a validator script. They are **write targets** for the sync (push procedure → `System/BrainSync.md`), **not a sweep surface**: read one on demand for history, never for a sync window, and never treat it as the truth for `/Tasks.md`.

| Vault client | Repo | Local clone | Push | Note |
|---|---|---|---|---|
| Acme Protocol | `[brain-org]/acme-protocol-client-brain` | `~/[path-to-clones]/acme-protocol-client-brain` | every sync | *(example)* |
| Nova | none | — | — | *(example)* no repo; skipped and named in the Log. |
| [an offboarded client] | `[brain-org]/<client>-client-brain` | `~/[path-to-clones]/<client>-client-brain` | frozen | *(example)* final update pushed; read-only history from then. |

`Push` is `every sync`, a set of days (e.g. `Mon, Wed, Fri`), or `frozen`. Record which account holds push rights and when you last checked it; the Friday sync confirms each repo is reachable and bumps `client_brains_confirmed`.

**Telegram:** a client-brain push may carry the screened Telegram lines from that run's dump ("Telegram chats" above).

## Standup sources — content calendar + pipelines

Read-only sources for the per-client `### Standup` (`System/CLAUDE.md` §7a). `.scripts/standup.py` parses this section, so keep its shape: the `- Board:` line (board URL in backticks, then the token clause exactly as written) and a four-column table whose Kind is `calendar` or `newsroom`. A sync never writes to the calendar. Delete the section (and skip `standup.py`) if you have no content-calendar board; the standup then runs from the `**Daily standup**` cadence lines alone.

- Board: `https://your-calendar-board.example` · token: `BOARD_API_TOKEN` in `~/[your-board-project]/.env.local` (read in place, never copied or printed) · card link: `<board>/p/<project_id>/a/<card_id>`

| Vault client | Source | Kind | Id or state file |
|---|---|---|---|
| Acme Protocol | Acme Protocol | calendar | [calendar-project-id] |
| Acme Protocol | Acme daily report | newsroom | ~/[your-pipeline]/pipeline/state/last_ping.json |

A `calendar` row is one project on your content-calendar board (`[your-calendar-board]`), by its project id. A `newsroom` row is any automated daily pipeline that writes a last-ping state file linking that day's report (a newsroom is one example); it gives the day's report link only when the stamp is that day's. A new calendar project for a client → one row here, in the same edit as its cadence lines. The Friday registry confirmation reads `standup.py`'s `unregistered` list (live board projects with no row here): a project of an active client gets its row; other AMs' projects stay off.

## Agency-internal channels (`shared-slack-dms`)

Where senior tasking and cross-client signal land (`System/Schemas.md` "Ownership").

| Channel | channel_id | Type | Note |
|---|---|---|---|
| **#account-managers** | C0XXXXXXXXX | private | The AM coordination channel; you are @-mentioned here. Sweep every run. |
| #general | C0XXXXXXXXX | public | company-wide asks land here (Ownership table) |
| #marketing | C0XXXXXXXXX | public | |
| #sales-closing | C0XXXXXXXXX | public | live deal loops; new accounts appear here first |
| #announcements | C0XXXXXXXXX | public | company OOO + announcements; an OOO here explains an unanswered senior |

Not found / never existed: list channel names from old prompts that search cannot find, so nobody re-adds them. A coordination channel can be archived upstream without notice (its bots simply stop); move the row to "Archived" with what superseded it.

## Per active client

Most clients have one agency-side `-internal` channel; the client conversation runs on Telegram or in a Slack Connect channel. Register the channels that are real; don't assume a `#[client]-general` exists.

| Client | Channel | channel_id | Type | Note |
|---|---|---|---|---|
| Acme Protocol | #acme-internal | C0XXXXXXXXX | private | *(example)* agency-side |
| Acme Protocol | **#acme-external** | C0XXXXXXXXX | private (Slack Connect) | *(example)* client-side, Dana posts here; makes C9 verifiable (without one, C9 is `unverifiable`, never `clear`) |
| Nova | #nova-internal | C0XXXXXXXXX | public | *(example)* Riley leads the account |

**No Slack channel yet:** list active clients with no registered channel, and re-search each on Friday. A multi-person group DM is not a channel and no discovery will surface it: register it here by its id with a note. A registered internal channel does not close the client-comms gap when the client talks on Telegram.

**New accounts:** an account handed to you draws a per-client agent only once you confirm it is yours (`System/CLAUDE.md` §1); until then read its channel once as discovery, not as a fanout row. `light` roster rows keep their registered channel; the shared light agent reads it.

## Un-triaged (surfaced, not swept)

Channels found by mention-harvest, discovery or a forwarded permalink, not yet registered or ruled out. **A row waits 14 days at most** (rows once waited for months on "register or rule out", with no step that forced the call). At the Friday pass each row older than that is read once by ID and decided:

- dead, unreadable, a duplicate, or another AM's account → the Archived list, with its reason;
- a live agency-internal channel → one line in the weekly digest that asks you, with what the channel holds; Archived if you say no or do not answer by the next Friday;
- a channel that would add a client → one `Decide:` task, because a new account needs your word (`System/CLAUDE.md` §1).

**Claude never registers a channel on its own judgment:** a registered channel is read on every sync and feeds your reports, so the call is yours. A channel you ruled out is named in Archived with "ruled out" and is not raised again from a mention-harvest. Lint fails a row past 14 days (**un-triaged aging**).

| Channel | channel_id | Found | Disposition owed |
|---|---|---|---|
| `[name unknown]` | C0XXXXXXXXX | 2026-06-24 | *(example)* permalink in a forwarded message; `channel_not_found` twice, so private to others or gone. Ask the forwarder, or drop. |

## Archived (skip in sweeps)

List archived-client channels with the ID, the archive date and who leads the account now; never delete, it's history. Spell out both names when a channel is named for a brand other than the vault's client name. Take one final closing read on the archive run and record it. Other `*-internal` channels in a shared workspace are other AMs' accounts.

`#[archived-client]-internal` C0XXXXXXXXX (2026-06-24, *example*: book change, not churn; [teammate] leads it now)

## DMs (read by `user_id` as `channel_id`)

Material decisions land in DMs routinely; never deferrable.

| Person | user_id | Sweep | Note |
|---|---|---|---|
| Morgan (leadership) | U0XXXXXXXXX | ✓ | directives |
| Riley (co-lead) | U0XXXXXXXXX | ✓ | shared accounts |
| [finance] | U0XXXXXXXXX | ✓ | contracts, invoices, payment chases |
| Dana (client-side, Slack Connect) | U0XXXXXXXXX | ✓ | *(example)* a Slack Connect DM resolves by `user_id`; the only direct client DM on the book |
| [teammate] | U0XXXXXXXXX | candidate | id harvested, thread not yet verified active |

Mark a row ✓ only from evidenced DM activity (a real read that returned history). Drop a row when it proves inactive or the person leaves (record the date); re-add it if a trail appears. A candidate row costs nothing to read and everything to leave unverified: confirm or drop candidates at the Friday pass.
