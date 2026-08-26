# Surfaces — Slack, DM & Team Brain registry

> **Task surface note:** there is no external task tool. Active tasks live in `/Tasks.md` (read directly by the main thread, not by any agent here). This registry covers Slack channels, DMs, and — if your team runs one — the Team Brain read surface.
>
> **Telegram — read-only, second-hand, and only via a Team Brain.** Never wire a Telegram MCP and never post to Telegram from this system. If your team runs a shared Brain whose runner pulls each client's Telegram group nightly into `clients/<slug>/sources/telegram/`, the fanout **reads Telegram history from the Brain** (see "Team Brain" below). Coverage is per-client and uneven — a client whose pull is `off` or `stale` is still an **owned gap**, and you relay those items yourself. Never claim Telegram coverage without checking the per-client pull state in the table below. Without a Brain, client Telegram is an owned gap for every client — say so in every coverage footer.
>
> **Slack server rule (must-follow).** Two or more Slack MCP servers may be exposed to your session, and **which one actually exposes `slack_read_channel` is environment state that changes between runs, not a fact to pin.** The durable rule: **use whichever server actually exposes `slack_read_channel`, name both candidates in the agent prompt with a fallback order (`[your-slack-mcp-server]` first, the account-linked connector second), and NEVER an auth-gated server that fails headless** — one such server once burned every shared-surface row on a single run. Agents **report which server worked**; that reporting is how a flip between servers gets caught. When the exposed tool changes, fix it here first, then in the prompts (`System/Templates.md`).

`last_confirmed: YYYY-MM-DD`  ← the Friday registry check bumps this; `lint vault` flags if >7 days stale.

> **Coverage-incident lesson (read before trusting any past coverage claim).** A registry only protects the rows it lists. In one real deployment, six active client channels sat outside the registry for up to eleven weeks while every run reported a clean coverage gate — the gate checked the rows that existed, and the "no channel yet" list was hand-maintained and never re-verified. The team's real coordination channel was missing for three months for the same reason: nobody searched. **Fix, now standing:** the Friday confirmation runs an explicit **channel-discovery sweep** (`slack_search_channels` with `channel_types=public_channel,private_channel` against each active client's name, its brand/product names, AND the bare term `internal`), cross-checked against this table. A client on the "No Slack channel yet" list is **re-verified by search each Friday**, never assumed. Discovery-by-search is safe *for discovery*; the private-channel bug below only ever affected relying on search **instead of** reading by ID.

Canonical list of every Slack surface the per-client fanout sweeps. **Read by ID, not by search.** Mark each ID `read-verified YYYY-MM-DD` once a real `slack_read_channel` on it has returned content.

## Root cause this fixes (must-read)

Private Slack channels are invisible to the default search. `slack_search_channels` **defaults to `channel_types=public_channel`** — so prefix-discovery never sees private channels. Two rules follow:
1. **Runtime: read by `channel_id`** (the IDs below) via `slack_read_channel` — no search dependency.
2. **Any discovery/mention-harvest search MUST pass `channel_types=public_channel,private_channel`** — otherwise private channels vanish silently.

## How the fanout uses this

- For each row: `slack_read_channel` with `channel_id=<ID>` + `oldest=<epoch>`.
- **`oldest` must be a Unix-epoch timestamp** (e.g. `1748390400.000000`), NOT ISO 8601 — convert `last_run_ts` first. **`last_run_ts` is the timestamp of the newest *sweep-bearing* `/System/Log.md` entry** (a run that actually read surfaces — daily / Update / Monday / Friday / refocus), never an ad-hoc execution or approval entry; opening the window at a drafting run silently drops everything since the last real sweep (`System/CLAUDE.md` §3).
- **DMs:** pass the person's `user_id` as `channel_id`.
- Every row accounted for in the run manifest with one state — never silent: `✓ swept (N)` · `✗ read-OK-empty` · `⊘ read-FAILED (reason)` · `⊘ not-swept (reason)` · `⊘ no-channel`. **`read-FAILED` ≠ `empty`.**
- **On a failed read: retry once by ID, then mark `⊘ read-FAILED (reason)`. NEVER fall back to `slack_search_channels` (it can't see private channels — the whole reason this registry exists), and NEVER record a failed read as empty.** The merge-step coverage gate (`System/Templates.md`) re-reads any `read-FAILED` row once before accepting it as a gap, and blocks the report until every row is accounted for.
- **Freshness:** (1) mention-harvest every run — capture `<#CID|name>` refs in read channels; any ID not below → flag for triage; (2) Friday confirmation — bump `last_confirmed`, run the discovery sweep, add new channels.

## Team Brain — read surface (`[path-to-shared-brain]`) — OPTIONAL

> Delete this section (and `System/BrainSync.md`) if your team runs no shared client-brain repo.

`brain_state_confirmed: YYYY-MM-DD` ← the Friday registry check re-verifies the pull states below and bumps this.

The team's shared client-brain (remote `[brain-remote]`, owned by `[brain owner]`). A **runner ingests every night** — Telegram groups, Slack channels, and meeting-recorder transcripts land as dated files under `clients/<slug>/sources/`. The vault reads it; `System/BrainSync.md` governs what the vault writes back.

**Why it is in this registry:** it is the only surface carrying **client-side Telegram**, and its recorder intake lands transcripts for your own calls without you doing anything. Skipping it is a real coverage gap, so it gets the same ✓/✗/⊘ accounting as a Slack channel.

### Pull-first rule (blocking)

Every report run's pre-flight runs `git -C [path-to-shared-brain] pull --rebase` **before** the fanout dispatches. A failed pull = `protocol-incomplete: team-brain — pull failed (reason)`. **Never read a stale Brain tree silently** — the runner pushes nightly, so a tree that hasn't moved in >36h is itself a finding (the runner stopped). If the Brain posts a **daily status digest** to a Slack channel (runner health, ingest counts, per-client `channel-stale` / unmapped warnings), register that channel below and route its degradation lines to Watchboard C10 — the git-tree age check cannot see a runner that keeps committing while its ingest aborts.

### What each agent reads

| Path | Who reads it | What it holds |
|---|---|---|
| `clients/<slug>/sources/telegram/` | per-client agent | nightly Telegram pull — **client-side comms** |
| `clients/<slug>/sources/slack/` | per-client agent | Slack history the runner captured (second copy; the live MCP read stays authoritative) |
| `clients/<slug>/sources/meetings/` | per-client agent | recorder transcripts — the **note auto-fill** source (`System/CLAUDE.md` §9) |
| `clients/<slug>/wiki/`, `delivery/` | per-client agent, on demand | other AMs' synthesis — read when a fact is contested, never copied wholesale; **never a task-extraction source** |
| `clients/index.md` | **main thread, once per run** | daily agency-state snapshot, one row per client — cross-client signal → `💡` cards |
| `clients/workspaces/[your-handle]/` | — | your own push target, not a read source (BrainSync Lane 4) |

Read files whose **date ≥ `last_run_ts`** (the filename carries the date: `YYYY-MM-DD-telegram-<id>.md`). Return excerpts **verbatim**, same rule as Slack.

### Client → Brain slug map + pull state

Pull state as verified **YYYY-MM-DD**. `on` = current within ~48h · `stale` = pulling but behind · `off` = no pull configured · `excluded` = removed by owner decision (not a stalled pull — treat as a permanent owned gap and say so).

| Vault client | Brain slug | Telegram | Slack | Notes |
|---|---|---|---|---|
| Acme Protocol | `acme-protocol` | ✅ on (YYYY-MM-DD) | ✅ on (YYYY-MM-DD) | *(example)* |
| Nova | `nova` | ⚠️ stale (YYYY-MM-DD) | ✅ on (YYYY-MM-DD) | *(example)* Telegram behind — **owned gap, tracked as a `[>]` task on `[brain owner]`**; a stale pull that nobody owns is where a client's "updates offline" message lands unread |
| [Client C] | — | ⊘ off | ⊘ off | standby — no Brain folder; light tier |
| [Agency internal] | `[agency]/` (not under `clients/`) | — | — | company brain: departments / services / people. Read on demand, not swept |
| [account led by another AM] | `<slug>` | ✅ on | ✅ on | **not yours** — do not sweep |
| [archived account] | ~~`<slug>`~~ | — | — | **Dropped YYYY-MM-DD — account archived.** Out of the per-client Brain rows and the coverage gate. Record the pull state at drop (an archive that removes the richest client-side surface on the book costs real visibility — say so) |

**Naming caution:** the slug is not the client name — a client's Brain folder is often named for its product or legal entity, not the brand you use internally. Resolve through this table, never by guessing. **Never create a `clients/<your-name-for-it>/` folder from the vault side** (BrainSync.md).

**Coverage-gate rows:** each active client gets one Brain row in its manifest — `✓ swept (N files)` / `✗ read-OK-empty` / `⊘ pull-off (client)` / `⊘ read-FAILED (reason)`. A client whose Telegram is `off`, `stale` or `excluded` carries that state into the gate as a **named gap**, not a silent pass. A client folder whose `sources/` are placeholders but whose `wiki/` is being rewritten is **not dormant** — that is exactly how a live re-engagement can sit unseen.

## Agency-internal / cross-client coordination (shared `shared-slack-dms` agent)

Where senior tasking + cross-client signal lands (§9 senior-tasking exception). Read once by the `shared-slack-dms` agent.

| Channel | channel_id | Type | Status |
|---|---|---|---|
| #general | C0XXXXXXXXX | public | replace |
| #account-managers | C0XXXXXXXXX | private | replace — the AM coordination channel; **you are @-mentioned by name here**, so a missed sweep means missed directives |
| #sales-closing | C0XXXXXXXXX | public | replace — where live deal loops land (critical) |
| #marketing | C0XXXXXXXXX | public | replace |
| #team-brain-updates | C0XXXXXXXXX | public | replace — *(only with a Team Brain)* the runner's daily status digest; feeds Watchboard C10 |
| #[a channel the catalogue names] | — | — | ⊘ not-found YYYY-MM-DD (search returned 0; renamed or never existed — drop unless re-surfaced) |

**Searched-but-not-found — do NOT treat as live:** list channel names from old prompts or catalogues that search cannot find, so nobody re-adds them. A coordination channel can also be **archived** upstream without anyone telling you (its reminder bots simply stop firing) — when that happens, move the row to the archived list and record what superseded it.

## Standby client — DROPPED from the sweep

**Do NOT sweep.** When a client goes `standby`, its channels stay listed here but leave the sweep — they are not expected to see updates, and the light-tier agent reads only what the roster's Status column says. Re-add rows to the sweep only if the client reactivates.

| Channel | channel_id | Type | Status |
|---|---|---|---|
| #client-c-general | C0XXXXXXXXX | public | ⊘ not-swept ([Client C] standby YYYY-MM-DD) |

## Per active client

Each active client's Slack channels. Client-facing conversation often happens on Telegram + DMs, so don't assume a `#[client]-general` public channel exists — register the channels that are real. **Channels are not reliably named after the vault's client name** (a channel may carry the product or legal-entity brand) — search the brand names too.

| Client | Channel | channel_id | Type | Status |
|---|---|---|---|---|
| Acme Protocol | #acme-internal | C0XXXXXXXXX | private | replace — agency-side |
| Acme Protocol | #acme-external | C0XXXXXXXXX | private (Slack Connect) | replace — **client-side**; Dana posts here directly. A readable client-side channel makes Watchboard C9 (client gone quiet) **verifiable** for this client; without one, C9 is `unverifiable`, never `clear` |
| Nova | #nova-internal | C0XXXXXXXXX | public | replace |

**No Slack channel yet (⊘ no-channel in manifests, not a silent skip):** *(list active clients with no registered channel here — and re-verify each by search every Friday.)* A registered internal channel does **not** close the client-comms gap when the client actually talks on Telegram; that stays an owned gap until a Brain pull or a Slack Connect channel covers it.

**New accounts:** a client handed to you draws a per-client agent **only once you confirm it is your account**; until then read its channel once as a discovery pass, not as a fanout row. A `blocked-unsigned` account stays on the light tier because of its status, not because ownership is unclear (`System/ClientRoster.md`).

## Archived (skip in sweeps)

List archived-client channels here with the archive date + who leads the account now (don't delete — history). Spell out **both** names when a channel is named for a brand other than the vault's client name — that mismatch is why keyword discovery misses channels. Take one **final closing read** on the archive run and record it. Also note: many other `*-internal` channels exist in a shared workspace that belong to other AMs' accounts, not yours — ignore those.

| Channel | channel_id | Archived | Note |
|---|---|---|---|
| #[archived-client]-internal | C0XXXXXXXXX | YYYY-MM-DD | *(example)* account archived — book change, not churn; [teammate] leads it now |

## DMs (read by `user_id` as `channel_id`)

Material decisions land in DMs routinely. Not deferrable for any report. Read once by the `shared-slack-dms` agent.

| Person | user_id | DM-relevant? |
|---|---|---|
| Sam (leadership) | U0XXXXXXXXX | ✓ DM-relevant (directives) |
| Alex (co-lead) | U0XXXXXXXXX | ✓ DM-relevant (shared accounts — read-verified YYYY-MM-DD) |
| [finance] | U0XXXXXXXXX | ✓ DM-relevant (invoices, payment chases) |
| Dana (client-side, Slack Connect) | U0XXXXXXXXX | ✓ *(example)* a live Slack Connect DM resolves via `user_id` — the only direct client DM on the book; sweep every run |
| [teammate] | U0XXXXXXXXX | ⊘ **candidate** — id harvested, DM thread not yet verified active; confirm before adding to the every-run sweep |

*Mark a row ✓ only from evidenced DM activity (a real read that returned history). Drop a row when confirmed not an active thread; re-add if a trail reappears. **A candidate row costs nothing to read and everything to leave unverified** — a client's invoice-routing instruction once sat six days unread in a DM that was still marked "candidate". Verify candidates on the Friday check, not later.*

**Candidates for the next Friday confirmation:** list people whose `user_id` you have harvested (from mention-harvest or a channel member list) but whose DM thread is unconfirmed. Retire a person's DM relevance when they leave the team; add the successor's row when the handover lands.
