# Brain sync — vault → Team Brain push (OPTIONAL module)

> **Optional.** This file applies only if your team runs a **shared client-brain repo** — a git repo where every AM's client sources (client-side Telegram, meeting-recorder transcripts, Slack captures, other AMs' synthesis, a daily agency snapshot) land, usually via a nightly runner. If your team has no such repo, **delete this file, the `push brain` rows in `System/CLAUDE.md` §11, and the "Team Brain" section of `System/Surfaces.md`.** Nothing else depends on it.

Push of your vault state into the team's shared client-brain (`[path-to-shared-brain]`, remote `[brain-remote]`). **The vault stays the working truth; the Brain receives it.** The Brain's own root `CLAUDE.md` governs everything written inside that repo (its layers, citation discipline, append-only `sources/`, per-run `log/` entries) — you follow *its* rules inside *its* repo.

**Core rule: vault synthesis enters the Brain as a *source*, never pasted into its wiki.** Curated state lands as dated, attributed source files; a Brain-side `update brain` (under ITS contract) reconciles wiki + delivery from them.

## Trigger + cadence

- **`push brain`** — the full push, **manual, Friday**: you ask after the Friday report (post proposal-block approvals) so the export captures settled state.
- **Monday auto-push** — the `Monday report` ends with a full `push brain` after the Entity + Deliverables blocks resolve. **Loud-failure guard:** the report entry logs `brain-push: queued`; the push logs `brain-push: done <hash>` or `brain-push: skipped (operator)`. A `queued` with no follow-up = `protocol-incomplete` at the next pre-flight.
- **`push brain [client]`** — ad-hoc single client after a major meeting.
- Daily / Update / refocus never trigger it.

## Client mapping

Slug map is canonical in `System/Surfaces.md` "Team Brain"; this table adds only the push disposition.

| Vault client | Brain folder | In push? |
|---|---|---|
| Acme Protocol | `clients/acme-protocol/` | ✅ |
| Nova | `clients/nova/` | ✅ when changed |
| [a client whose export is owner-restricted] | `clients/<slug>/` | ✅ — **Deliverables export withheld** while the file is saturated with restricted material (`[brain owner]` owns those redactions) |
| [a parked account] | `clients/<slug>/` | ⊘ parked — light note only if something moves |
| [a blocked-unsigned account] | — | ⊘ **no slug, unsigned, under stop-work** — pushing would publish a pre-signature client. Omit until you rule (or a folder PR lands) |
| [an account you support but do not lead] | `clients/<slug>/` | ⊘ the lead AM's account — you push nothing; the lead does |
| [Client C] / [Agency internal] | — / `[agency]/` | ⊘ standby, no folder / the company brain has its own intake |

*Dropped on archive: list them here with the date. Folders stay as history; the runner keeps ingesting live accounts for whoever leads them — it is **your** push that stops, not the client's brain.* Book changes update this table, `System/Surfaces.md` and the workspace `My clients` list together. **Never create a client folder from the vault side** — an active client with no Brain folder is the "unmapped active client" fail-loudly condition; creating one in a shared org repo is a structural change (PR territory). Flag it to `[brain owner]`; park the exports until the folder exists.

## The four lanes (per client, delta since `last_push`)

1. **Meeting notes → `sources/meetings/`** — **exception path only.** Once the Brain runs a central recorder intake, transcripts land there by themselves, usually before the vault has them (the live direction is Brain → vault via the §9 note auto-fill). Push a note only when the dedup check proves the Brain is missing a call the vault holds. Format: `<recorder>-YYYY-MM-DD-<slug>.md` with the Brain source header (`date` / `origin: <recorder>` / `added_by: [your-email]` / `title`), Summary + Transcript verbatim, **stripped of `### My notes`, backtick sub-bullets and the line-1 `[[Client]]` link**. Log `⊘ nothing missing` when clean.
2. **Vault export → `sources/docs/YYYY-MM-DD-<slug>-deliverables-vault-export.md`** — verbatim `Deliverables.md` (backticks stripped) with provenance header + "supersedes the previous export". The citable carrier for scope / contract / delivery-log / health.
3. **Brain-side `update brain`** per touched client under the Brain's contract — reconciles `delivery/deliverables.md` + wiki, refreshes `wiki/index.md` TLDRs + the `clients/index.md` row, writes a `log/` entry. **Only the main thread edits `clients/index.md`.** If the Brain's contract says synthesis runs centrally, land sources and log `Lane 3 deferred to central run`.
4. **Workspace refresh → `clients/workspaces/[your-handle]/`** — `tasks.md` open-task snapshot (backticks stripped; explicitly non-canonical) and `CLAUDE.md` "My clients" on any book change.

**Redaction policy (every push):** apply the Brain's policy, and if it has none, this one — M&A / deal / leadership / HR + finance beyond commercial terms → `[redacted — … held vault-side]` + a note in the client log. PII, personal billing details, wallet/account numbers and individuals named in KYC/legal contexts get redacted; a raw transcript saturated with restricted material is **withheld** with the full copy vault-side. Redact *before* the file leaves the vault — a name pushed unredacted once lives in the Brain's history until `[brain owner]` scrubs it; flag any past leak rather than silently fixing the current file.

## Git mechanics

- **Pull first** — the Brain moves fast under other hands; never write onto a stale tree.
- Content pushes commit **directly to `main`** (PRs only for schema/structural changes, per the Brain contract). A sync branch the Brain owner has merged and closed is retired — never reuse it.
- Push via `[brain-remote]`. If `gh pr create` cannot use your account token, open the PR via the URL git prints.
- Never force-push, never rewrite Brain history, never edit landed `sources/` files.

## Vault-side bookkeeping

- Non-Ingest run: one-line `/System/Log.md` entry + full `git add -A` run-commit (`Tasks.md` committed as-is, reconciled by the next Ingest).
- Fail loudly (`protocol-incomplete`): pull conflict, push rejection, unmapped active client, missing Brain folder, a note that can't be exported cleanly.
- Personal boundary holds absolutely: `Private/`, `Quick note.md`, `### My notes`, backtick bullets never leave the vault.

## State

Newest first. Each entry: date · trigger (Friday manual / Monday auto / ad-hoc) · commit hash + branch · delta window · lanes run · per-lane result (verified per file, never assumed) · redactions applied · withheld (file + reason) · not pushed (client + the fail-loudly condition + whose decision unblocks it).

- **`last_push: YYYY-MM-DD`** — *(no push yet; the first entry replaces this line)*
- **A skipped push carries its blockers forward.** When you skip a queued push (`brain-push: skipped (operator)`), record the blockers it set aside here — a month-stale delta that is now a full push, an unmapped client, a mapping row not yet struck, a redaction pass owed — and **surface them at the next `push brain` trigger, never unprompted.** Strike each with `✅ RESOLVED YYYY-MM-DD — how` rather than deleting it; this block is the audit trail for what the Brain does and does not hold from your vault.
