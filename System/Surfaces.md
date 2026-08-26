# Surfaces — Slack, DM & Team Brain registry

`last_confirmed: YYYY-MM-DD` ← the Friday registry check bumps this; `lint vault` flags >7 days.

> Every ID below is a placeholder (`C0XXXXXXXXX` / `U0XXXXXXXXX`) and the rows are a **fictional worked example** (Acme Protocol, Nova, Dana, Sam, Alex). Replace them with your real channels — see `SETUP.md` §3 for harvesting IDs.

Canonical list of every surface the fanout sweeps. **Read by ID, not by search.** Active tasks are not a surface here (`/Tasks.md` is read by the main thread). **Telegram** is read second-hand from the Team Brain (below), never via a Telegram MCP, and the system never posts to it; a client whose Brain pull is `off`/`stale` is an owned gap you relay yourself. Without a Brain, client Telegram is an owned gap for every client — say so in every coverage footer.

## Slack tool rule

- **Primary:** `[your-slack-mcp-server]`'s `slack_read_channel`.
- **Fallback:** the account-linked Slack connector's `slack_read_channel`. Two or more Slack MCP servers may be exposed to a session, and **which one actually exposes the tool is environment state that changes between runs** — treat the tool name as state, not a fact.
- **Never** an auth-gated server that fails headless — one such server once burned every shared-surface row on a single run.
- Agent prompts carry both names with this order; each agent **reports which one worked** — that reporting is how a flip gets caught. When the exposed tool changes, update this block first.

## Read rules

- `slack_read_channel` with `channel_id=<ID>` + `oldest=<Unix epoch of last_run_ts>` (never ISO). DMs: the person's `user_id` as `channel_id`. `last_run_ts` is the newest *sweep-bearing* `/System/Log.md` entry (`System/CLAUDE.md` §3).
- **Private channels are invisible to `slack_search_channels` by default** — that is why this registry exists. Any discovery search must pass `channel_types=public_channel,private_channel`.
- Every row gets one state in the manifest — `✓ swept (N)` · `✗ read-OK-empty` · `⊘ read-FAILED (reason)` · `⊘ not-swept (reason)` · `⊘ no-channel`. **`read-FAILED` ≠ `empty`.** Failed read → retry once by ID → mark failed. Never fall back to search; never record a failed read as empty. The merge gate re-reads any failed row once before accepting it as a gap.
- **Freshness:** mention-harvest every run (`<#CID|name>` refs not below → triage); **Friday confirmation** bumps `last_confirmed` and runs a **channel-discovery search** (`slack_search_channels`, both channel types, against each active client's name, its brand/product names and the bare term `internal`) cross-checked against the tables. *Coverage-incident lesson: in one real deployment six active client channels sat unregistered for up to eleven weeks — and the team's real coordination channel for three months — while every run reported a clean coverage gate, because the gate checked only the rows that existed and the "no channel yet" list was hand-maintained and never re-searched.* Channels are not reliably named after the client (a channel may carry the product or legal-entity brand) — search the brand names too. Discovery-by-search is safe *for discovery*; the private-channel bug only ever affected relying on search **instead of** reading by ID.

## Team Brain — read surface (`[path-to-shared-brain]`) — OPTIONAL

> Delete this section (and `System/BrainSync.md`) if your team runs no shared client-brain repo.

`brain_state_confirmed: YYYY-MM-DD` ← the Friday check re-verifies pull states and bumps this.

The team's shared client-brain (remote `[brain-remote]`, owned by `[brain owner]`); a runner ingests nightly — Telegram, Slack and recorder transcripts land as dated files under `clients/<slug>/sources/`. The only surface carrying client-side Telegram, and it lands your own call transcripts without you. It gets the same ✓/✗/⊘ accounting as a Slack channel. `System/BrainSync.md` governs what the vault writes back.

**Pull-first (blocking):** every report run's pre-flight runs `git -C [path-to-shared-brain] pull --rebase` before the fanout. Failed pull = `protocol-incomplete`; a tree that hasn't moved in >36h is a finding. If the Brain posts a daily status digest to a Slack channel (`#team-brain-updates` below), route its runner-degradation lines to C10 — the git-tree age check cannot see a runner that keeps committing while its ingest aborts.

| Path | Who reads | What |
|---|---|---|
| `clients/<slug>/sources/telegram/` | per-client agent | nightly Telegram pull — client-side comms |
| `clients/<slug>/sources/slack/` | per-client agent | second copy of Slack (live MCP read stays authoritative) |
| `clients/<slug>/sources/meetings/` | per-client agent | recorder transcripts — the note auto-fill source (`System/CLAUDE.md` §9) |
| `clients/<slug>/wiki/`, `delivery/` | on demand | other AMs' synthesis — read when a fact is contested, never copied, never task-extracted |
| `clients/index.md` | main thread, once per run | daily agency snapshot; "Notable / reusable" column feeds L1 |
| `clients/workspaces/[your-handle]/` | — | your push target, not a read source |

Read files whose date ≥ `last_run_ts` (filename carries the date); return verbatim.

### Client → Brain slug + pull state

`on` = current within ~48h · `stale` = pulling but behind · `off` = no pull · `excluded` = removed by owner decision (a permanent owned gap, not a stalled pull — say so). **The slug is not the client name** (a Brain folder is often named for a product or legal entity) — resolve here, never guess; **never create a `clients/<your-name-for-it>/` folder from the vault side.**

| Vault client | Slug | Telegram | Slack | Notes |
|---|---|---|---|---|
| Acme Protocol | `acme-protocol` | ✅ on | ✅ on | *(example)* |
| Nova | `nova` | ⚠️ stale (YYYY-MM-DD) | ✅ on | *(example)* Telegram behind — **owned gap, tracked as a `[>]` task on `[brain owner]`**; a stale pull nobody owns is where a client's "updates offline" message lands unread |
| [a parked account] | `<slug>` | ⊘ none (`.gitkeep`) | ⊘ none | `wiki/` + `delivery/` may still be live — a folder whose `sources/` are placeholders but whose wiki is being rewritten is **not dormant**; that is how a re-engagement sits unseen |
| [a blocked-unsigned account] | — | — | — | **No slug** — flag the missing destination to `[brain owner]`; its channels show as unmapped in the Brain's fetch report |
| [Client C] | — | ⊘ off | ⊘ off | standby — no Brain folder; light tier |
| [Agency internal] | `[agency]/` (not under `clients/`) | — | — | company brain (departments / services / people); read on demand, not swept |
| [account led by another AM] | `<slug>` | ✅ | ✅ | **not yours** — do not sweep |

*Dropped on archive: list the slug + date here. Record the pull state at drop — an archive that removes the richest client-side surface on the book costs real visibility; say so.*

**Coverage-gate rows:** each active client gets one Brain row per manifest — `✓ swept (N files)` / `✗ read-OK-empty` / `⊘ pull-off (client)` / `⊘ read-FAILED (reason)`. A client whose Telegram is `off`, `stale` or `excluded` carries that into the gate as a **named gap**.

## Agency-internal / cross-client coordination (`shared-slack-dms`)

Where senior tasking + cross-client signal lands (`System/CLAUDE.md` §9 senior-tasking exception).

| Channel | channel_id | Type | Note |
|---|---|---|---|
| **#account-managers** | C0XXXXXXXXX | private | **The AM coordination channel** — you are @-mentioned by name here; a missed sweep means missed directives. Sweep every run |
| #team-brain-updates | C0XXXXXXXXX | public | *(only with a Team Brain)* the runner's daily status digest. Route `channel-stale` / `aborted` lines to C10 |
| #general | C0XXXXXXXXX | public | |
| #marketing | C0XXXXXXXXX | public | |
| #sales-closing | C0XXXXXXXXX | public | live deal loops land here — critical (new accounts arrive here first, sometimes before anyone tells you) |

Not found / never existed (do not treat as live): list channel names from old prompts or catalogues that search cannot find, so nobody re-adds them. A coordination channel can be **archived upstream** without anyone telling you (its reminder bots simply stop firing) — move the row to the archived list and record what superseded it.

## Standby client — not swept

Re-add to the sweep only if the client reactivates. The light-tier agent reads only what the roster's Status column says.

| Channel | channel_id |
|---|---|
| #client-c-general | C0XXXXXXXXX |

## Per active client

Most clients have a single `-internal` channel; client-facing conversation is on Telegram or in a client-side Slack Connect channel. Register the channels that are real — don't assume a `#[client]-general` exists.

| Client | Channel | channel_id | Type | Note |
|---|---|---|---|---|
| Acme Protocol | #acme-internal | C0XXXXXXXXX | private | agency-side |
| Acme Protocol | **#acme-external** | C0XXXXXXXXX | private (Slack Connect) | **Client-side** — Dana posts here directly. A readable client-side channel makes C9 **verifiable**; without one, C9 is `unverifiable`, never `clear` |
| Nova | #nova-internal | C0XXXXXXXXX | public | |

**No Slack channel yet:** *(list active clients with no registered channel here — and re-verify each by search every Friday.)* A registered internal channel does **not** close the client-comms gap when the client actually talks on Telegram; that stays an owned gap until a Brain pull or a Slack Connect channel covers it.

**New accounts:** an account handed to you draws a per-client agent **only once you confirm it is yours**; until then read its channel once as a discovery pass, not as a fanout row. A `blocked-unsigned` account stays on the light tier because of its status, not because ownership is unclear.

## Archived (skip in sweeps)

List archived-client channels here with the ID, the archive date and who leads the account now — don't delete, it's history. Spell out **both** names when a channel is named for a brand other than the vault's client name (that mismatch is why keyword discovery misses channels). Take one **final closing read** on the archive run and record it. Other `*-internal` channels in a shared workspace belong to other AMs' accounts — ignore.

| Channel | channel_id | Archived | Note |
|---|---|---|---|
| #[archived-client]-internal | C0XXXXXXXXX | YYYY-MM-DD | *(example)* book change, not churn — [teammate] leads it now |

## DMs (read by `user_id` as `channel_id`)

Material decisions land in DMs routinely — **never deferrable.**

| Person | user_id | Sweep | Note |
|---|---|---|---|
| Sam (leadership) | U0XXXXXXXXX | ✓ | directives |
| Alex (co-lead) | U0XXXXXXXXX | ✓ | shared accounts — read-verified YYYY-MM-DD |
| [finance] | U0XXXXXXXXX | ✓ | invoices, payment chases; an empty read costs nothing |
| Dana (client-side, Slack Connect) | U0XXXXXXXXX | ✓ | *(example)* a live Slack Connect DM resolves via `user_id` — the only direct client DM on the book; sweep every run |
| [teammate] | U0XXXXXXXXX | candidate | id harvested, thread not yet verified active — confirm before sweeping |

Mark a row ✓ only from evidenced DM activity (a real read that returned history). Drop a row when confirmed not an active thread or when the person leaves the team (record the date); re-add if a trail reappears. **A candidate row costs nothing to read and everything to leave unverified** — a client's invoice-routing instruction once sat six days unread in a DM still marked "candidate." Candidates are confirmed or dropped at the Friday pass.
