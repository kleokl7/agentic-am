# Brain sync — vault → Team Brain push (OPTIONAL module)

> **Optional.** This file applies only if your team runs a **shared client-brain repo** — a git repo where every AM's client sources (client-side Telegram, meeting-recorder transcripts, Slack captures, other AMs' synthesis, a daily agency snapshot) land, usually via a nightly runner. If your team has no such repo, **delete this file, the `push brain` rows in `System/CLAUDE.md` §11, and the "Team Brain" section of `System/Surfaces.md`.** Nothing else depends on it.

Weekly push of your vault state into the team's shared client-brain repo (`[path-to-shared-brain]`, remote `[brain-remote]`). **The vault stays the working truth; the Brain receives it.** The Brain's own contract (its root `CLAUDE.md`) governs everything written inside that repo — its layers, citation discipline, append-only `sources/`, per-run `log/` entries. You follow *its* rules inside *its* repo, not the vault's.

**Core rule: vault synthesis enters the Brain as a *source*, never pasted into its wiki.** A well-built Brain requires every wiki/delivery claim to cite a `sources/` file — so the vault's curated state lands as dated, attributed source files, and a Brain-side `update brain` pass (per ITS contract) reconciles wiki + delivery from them, citing the new files.

## Trigger + cadence

- **`push brain`** — the full weekly push, **manual**. Runs **after the Friday report completes** (post proposal-block approvals), so the export captures settled, reconciled state (the Friday Deliverables write pass feeds it directly). Friday = the settled, week-complete push.
- **Monday auto-push** — the `Monday report` workflow ends with a full `push brain`, fired automatically **after the Entity + Deliverables proposal blocks resolve** (approved/skipped) in the same session — no separate ask. Delta since `last_push` (normally Friday's push) is typically small: weekend + Monday-morning client movement (agency-internal Monday transcripts stay out of Brain scope). The auto top-up keeps the Brain from running half-a-week stale by Thursday.
	- **Loud-failure guard:** the Monday report's `/System/Log.md` entry logs `brain-push: queued`; the push logs `brain-push: done <hash>` (or `brain-push: skipped (operator)` on an explicit skip). Next report run's pre-flight: a `queued` with no follow-up entry → `protocol-incomplete`.
- **`push brain [client]`** — ad-hoc single-client push after a major meeting. Same lanes, one client.
- Daily / Update / refocus reports never trigger it; **Friday stays manual — you ask.** The Monday auto-push above is the one codified exception.

## Client mapping (vault → Brain slug)

**The slug map is canonical in `System/Surfaces.md` "Team Brain — read surface"** (one home — it serves both the read fanout and this push). This table adds only the push disposition.

| Vault client | Brain folder | In weekly push? |
|---|---|---|
| Acme Protocol | `clients/acme-protocol/` | ✅ |
| Nova | `clients/nova/` | ✅ (when changed) |
| [Client C] | — | ⊘ standby, no Brain folder |
| [an account you support but do not lead] | `clients/<slug>/` | ⊘ **the lead AM's account** — you push nothing; the lead does |
| [an archived account] | ~~`clients/<slug>/`~~ | ⊘ **archived YYYY-MM-DD — dropped from the push.** The Brain folder stays as history and the runner may keep ingesting it for whoever leads it now; it is *your* push that stops, not the client's brain |
| [Agency internal] | `[agency]/` (not under `clients/`) | ⊘ not in scope (the company brain has its own intake) |

Book changes update this table + `System/Surfaces.md` + the workspace `My clients` list together. **Never create a client folder from the vault side** — an active client with no Brain folder is BrainSync's "unmapped active client" fail-loudly condition, and creating one in a shared org repo is a structural change (PR territory under the Brain's own contract). Flag it to `[brain owner]`; park the client's exports until the folder exists. **The slug is not the client name** — resolve through the table, never by guessing (a client's Brain folder is often named for a product or legal entity, not the brand you use internally).

## The four lanes (per client, delta since `last_push`)

1. **Meeting notes → `sources/meetings/` — RETIRED as a routine lane. Exception path only.** Once the Brain runs its own central recorder intake, transcripts land there by themselves, usually **before** they reach the vault — the lane shrinks to dedup work. **Default: push nothing here.** Push a note only when the dedup check proves the Brain is genuinely missing a call the vault holds (a manually written note, a call the recorder missed, a note you authored yourself). When that fires: `<recorder>-YYYY-MM-DD-<slug>.md` with the Brain's source header (`date` / `origin: <recorder>` / `added_by: [your-email]` / `title`), Summary + Transcript **verbatim** (Brain rule: don't clean transcripts), and **strip before it leaves the vault: `### My notes` sections, backtick sub-bullets, the line-1 `[[Client]]` routing link**. Log the lane as `⊘ nothing missing` when the dedup check comes back clean — that is the expected result, not a skip.
   - **The traffic reversed.** This lane used to be vault → Brain. The live direction is **Brain → vault**: the note auto-fill in `System/CLAUDE.md` §9 copies transcripts the *vault* is missing out of `clients/<slug>/sources/meetings/`. Check that direction first.
2. **Vault export → `sources/docs/YYYY-MM-DD-<slug>-deliverables-vault-export.md`** — verbatim capture of the client's `Deliverables.md` (backtick bullets stripped), with the provenance header + "supersedes the previous export" note. This is the citable carrier for scope/contract/delivery-log/health state.
3. **Brain-side `update brain`** per touched client, under the Brain's contract — reconciles `delivery/deliverables.md` + material wiki pages, refreshes `wiki/index.md` TLDRs + the client's `clients/index.md` row, writes a `log/` entry. Parallel per-client agents are fine, but **only the main thread edits `clients/index.md`** (agents return their proposed row — no write races on the shared file). If the Brain's contract says synthesis runs centrally on a schedule, land sources + log deliverables and leave this lane to the central run — log `Lane 3 deferred to central run`.
4. **Workspace refresh → `clients/workspaces/[your-handle]/`** — `tasks.md` gets a per-client open-task snapshot (backticks stripped, states legend kept); its `CLAUDE.md` "My clients" list updated on any book change. Snapshot is explicitly non-canonical — the vault board rules between pushes.

## Redaction policy (every push)

Apply the Brain's redaction policy on every lane, and if it has none, apply this one: **PII, personal billing details, individuals named in KYC/legal contexts, and owner-restricted deal / merger / leadership / HR lines get `[redacted — … held vault-side]`**; finance beyond commercial terms is redacted; a raw transcript saturated with restricted material is **withheld** with the full copy kept vault-side only, and the withholding is logged. Redact *before* the file leaves the vault — a name pushed unredacted once lives in the Brain's git history until `[brain owner]` scrubs it, so flag any past leak rather than silently fixing the current file.

## Git mechanics

- **Pull first** (`git pull` on the target branch) — the Brain moves fast under other people's hands; never write onto a stale tree.
- Content pushes commit **directly to main** when the Brain treats source drops as daily use (PRs only for schema/structural changes per its contract). Exception: while an unmerged `[your-handle]/*` branch is in flight, add to that branch instead. A branch the Brain owner has merged and closed is **retired** — never reuse it.
- Push via `[brain-remote]`. If your CLI's PR command fails on account mismatch, open PRs via the web URL git prints.
- Never force-push, never rewrite Brain history, never edit landed `sources/` files.

## Vault-side bookkeeping

- Non-Ingest run: `/System/Log.md` one-line entry + **full `git add -A` run-commit** (commit-everything rule — `Tasks.md` committed as-is, not reconciled; the next Ingest run reconciles via the history diff).
- Fail loudly (`protocol-incomplete` in `/System/Log.md`): pull conflict, push rejection, unmapped active client, missing Brain folder, a meeting note that can't be exported cleanly.
- Personal boundary holds absolutely: `/[Private]/`, `/Quick note.md`, `### My notes`, backtick bullets never leave the vault.

## State

Newest first. Each entry: date · trigger (Friday manual / Monday auto / ad-hoc `[client]`) · commit hash + branch · delta window · **lanes run** · per-lane result (files landed, exports, dedup outcome — verified per file, never assumed) · **redactions applied** (count + what class) · **withheld** (file + reason) · **not pushed** (client + the fail-loudly condition that stopped it, and whose decision unblocks it) · pull-first result.

- `last_push: YYYY-MM-DD` — *(no push yet; the first entry replaces this line)*

*Keep the entries. When a "not pushed" or "mapping stale" item resolves, append `✅ RESOLVED YYYY-MM-DD — how` to the same bullet rather than deleting it — the state block is the audit trail for what the Brain does and does not hold from your vault.*
