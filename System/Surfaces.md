# Surfaces — Slack channel & DM registry

Canonical list of every Slack surface the per-client fanout sweeps. **Read by ID, not by search.** This registry only covers Slack channels + DMs. (Telegram, if you use it, is NOT a swept surface.)

> All IDs below are **fake placeholders** (`C0XXXXXXXXX` / `U0XXXXXXXXX`). Replace them with your real channel/user IDs. See `SETUP.md` for how to harvest IDs.

`last_confirmed: YYYY-MM-DD`  ← the Friday registry check bumps this; `lint vault` flags if >7 days stale.

## Root cause this fixes (must-read)

Private Slack channels are invisible to the default search. `slack_search_channels` **defaults to `channel_types=public_channel`** — so prefix-discovery never sees private channels. Two rules follow:
1. **Runtime: read by `channel_id`** (the IDs below) via `slack_read_channel` — no search dependency.
2. **Any discovery/mention-harvest search MUST pass `channel_types=public_channel,private_channel`** — otherwise private channels vanish silently.

## How the fanout uses this

- For each row: `slack_read_channel` with `channel_id=<ID>` + `oldest=<epoch>`.
- **`oldest` must be a Unix-epoch timestamp** (e.g. `1748390400.000000`), NOT ISO 8601 — convert `last_run_ts` first.
- **DMs:** pass the person's `user_id` as `channel_id`.
- Every row accounted for in the run manifest with one state — never silent: `✓ swept (N)` · `✗ read-OK-empty` · `⊘ read-FAILED (reason)` · `⊘ not-swept (reason)`. **`read-FAILED` ≠ `empty`.**
- **On a failed read: retry once by ID, then mark `⊘ read-FAILED (reason)`. NEVER fall back to `slack_search_channels` (it can't see private channels — the whole reason this registry exists), and NEVER record a failed read as empty.** The merge-step coverage gate (Templates.md) re-reads any `read-FAILED` row once before accepting it as a gap, and blocks the report until every row is accounted for.
- **Freshness:** (1) mention-harvest every run — capture `<#CID|name>` refs in read channels; any ID not below → flag for triage; (2) Friday confirmation — bump `last_confirmed`, add new channels.

## Agency-internal / cross-client coordination (agency-internal agent)

Where senior tasking + cross-client signal lands (§9 senior-tasking exception). Read once by the `shared-slack-dms` agent.

| Channel | channel_id | Type | Status |
|---|---|---|---|
| #your-team-general | C0XXXXXXXXX | public | replace |
| #account-managers | C0XXXXXXXXX | private | replace |
| #sales-closing | C0XXXXXXXXX | public | replace — where live deal loops land |

## Per active client

Each active client's Slack channels. Client-facing conversation often happens on Telegram + DMs, so don't assume a `#[client]-general` public channel exists — register the channels that are real.

| Client | Channel | channel_id | Type | Status |
|---|---|---|---|---|
| Acme Protocol | #acme-internal | C0XXXXXXXXX | private | replace |

## Archived (skip in sweeps)

List archived-client channels here so the sweep knows to skip them (don't delete — history). Also note: many other `*-internal` channels exist in a shared workspace that belong to other AMs' accounts, not yours — ignore those.

## DMs (read by `user_id` as `channel_id`)

Material decisions land in DMs routinely. Not deferrable for any report. Read once by the `shared-slack-dms` agent.

| Person | user_id | DM-relevant? |
|---|---|---|
| Sam (leadership) | U0XXXXXXXXX | ✓ DM-relevant (directives) |
| Alex (co-lead) | U0XXXXXXXXX | ✓ DM-relevant (shared accounts) |

*Mark a row ✓ only from evidenced DM activity. Drop a row when confirmed not an active thread; re-add if a trail reappears.*
