# Client roster

Canonical home for client **Status**, your **role**, key contacts, board rank, senior stakeholders and the archived list. Client history lives on `/Companies/[Client].md`; `System/CLAUDE.md` §1 defines the status vocabulary and role tiers. **This is the file you personalize most.**

> The rows below are a **fictional worked example** — client **Acme Protocol**, second client **Nova**, teammate **Alex** (co-lead), **Sam** (leadership), **Dana** (Acme's contact). Replace the whole table with your own portfolio.

## Board rank — `Tasks.md` client order

You set it; Claude proposes, never re-ranks silently. **The accounts taking your active attention sit at the top** — leads above support, support above single-deliverable and parked. Slots are held rather than renumbered when a client archives.

1. [Agency internal] — always top
2. Acme Protocol — sole lead; the biggest number on the book
3. Nova — PM
4. [Client C] — standby
5. [Client D] — blocked-unsigned; appended at the bottom until the block clears, then re-slotted

A ranked client with no tasks shows `## [Client]` + `No outstanding tasks`. An unranked client that gets a task is appended after the last ranked client and you are asked where to slot it. An archived client's heading may stay in `/Tasks.md` only while a named close-out residual is open (an unanswered refund question, a broken access handover) — drop it when the residuals close.

## Active clients

**Status is canonical** (`System/CLAUDE.md` §7 reads it): `active` → full fanout agent; `standby` / `idle` / `temp-coverage` / `blocked-unsigned` → the combined light agent, zero execution proposals. `blocked-unsigned` = contractually stopped but still watched — a status with no sweep tier is a client nobody reads. **Msgs** = message-scoped: you hold client-facing comms and draft the Monday/Friday Client block for them.

| Client | Status | Role | Key contacts | Focus | Msgs |
|---|---|---|---|---|---|
| [Agency internal] | active (internal) | Team member | Sam (leadership) | Internal ops + the `Tasks.md` catch-all for non-client one-offs | no |
| Acme Protocol | active | **AM — sole lead** (Alex co-leads Mon–Thu and is off Fridays) | Dana (client day-to-day); Sam (high-level) | *(example)* Launch campaign, KOL program, PR, weekly usage-metrics recap to Dana. In term to YYYY-MM-DD; renewal proposed YYYY-MM-DD, unsigned. Folder `/Acme Protocol/`; `## Acme Protocol` in Tasks. | yes |
| Nova | active | PM | [founder]; [day-to-day contact] | *(example)* Full project visibility — board, access checklist, call scheduling; three workstreams. Arc `steady`, health 🟢. | yes |
| [Client C] | standby (since YYYY-MM-DD — reason) | AM | — | Light-tier sweep only until reactivation. Folder archived to `/Archive/[Client C]/`; channels off-sweep. | no |
| [Client D] | blocked-unsigned | AM ([YOUR NAME] from YYYY-MM-DD) | [client contact]; [contracts owner] | Unsigned, unpaid, stop-work issued YYYY-MM-DD. Set up so nothing is lost; **no delivery work until the block clears.** | no |

**Row conventions:** when a status or role changes, write the change into the cell with its date and the instruction or evidence that drove it. A flip made on evidence rather than on your instruction carries `[confirm: ratify the status flip]` until you ratify it; a garbled or ambiguous answer of yours is recorded with `[confirm: read as …]`, never silently interpreted. A contract that bars you from leading a competitor is recorded on the row.

### Role lens — what your role on an account means

| Tier | Meaning | Sweep | Execution proposals |
|---|---|---|---|
| **PM** | full project visibility — you own the board, access, scheduling | full | everything on the project |
| **AM lead** | operational + delivery; you own the relationship | full | everything on the account, incl. grounded upsells |
| **Support** | someone else leads; you contribute inside their lead | full | only inside your named contribution; the lead's items are watch, not tasks |
| **Single-deliverable** | one named workstream and nothing else | full | that workstream only |
| **On-call** | not the AM of record; you step in when asked (Watchboard thresholds at the non-lead tier) | full | none unless asked; chases on the account are not yours |
| **Parked** | live account, arc `paused`, nothing signed | full | none until a signature, an agreed figure or direct client contact |

**A narrowed role never narrows the sweep** (`System/CLAUDE.md` §1). Report silence is bought with `red-accepted:` in the Health block, never by demoting the tier.

### Handover rule

A handover moves **open loops, not account names** (`System/CLAUDE.md` §1). On every book change, name each open item and its receiver in the row or the archived block; an item that crosses unowned is written `⚠️ leaves with NO owner`, never dropped.

### Senior stakeholders (senior-tasking exception, `System/CLAUDE.md` §9)

The people whose direct tasking crosses roles — a directive from one of them naming you creates a task without role-triage. *(Example: **Sam**.)* List yours here.

### Temporary coverage

Covering a colleague's account short-term → a `temp-coverage` row with the **hand-back trigger** (a date, a return from leave, a checkpoint call). At hand-back: record what was pending, hand it over explicitly, re-status or remove the row.

### Other AMs' accounts — `book: other-am`

A `/Companies/` page may exist for an account you touch but do not hold. Give its frontmatter `book: other-am` — `lint vault`'s roster-completeness check then exempts it. Without the marker, every active-status company page must map to a roster row, a `Tasks.md` section, a client folder and a `Deliverables.md`.

## Archived — skip in sweeps

One line each, newest first; detail on the Companies page. **Archive ≠ churn** unless stated — name the kind of ending: **churn** · **non-renewal** (contract ended) · **wind-down** (the agency closed it; note whether the client acknowledged) · **handoff** (live under a teammate) · **book change** (live and in term under someone else's lead; you stopped tracking it). Each line carries: what left the sweep (folder → `/Archive/`, channel ID off-sweep, Brain slug dropped, Watchboard row removed, entity status → archived, `## [Name]` removed from `/Tasks.md` or kept for a named residual) · health at archive · **every open loop that crossed the boundary, named to a receiver** (`⚠️ leaves with NO owner` where none) · money state (last payment, next invoice, anything unconfirmed) · whether its alias rows stay live (they do if the name keeps appearing in transcripts).

- *(Example)* **[Client E]** (YYYY-MM-DD, your instruction: *"no longer chasing this actively"*) — book change: live to YYYY-MM-DD under [teammate]. Open loops crossed to [teammate] (client-agreed launch date · unfunded moderators · term end with no review point); **one commercial item left with no owner** — never raised with leadership. → `/Companies/[Client E].md`
- *(Example)* **[Client C]** (standby YYYY-MM-DD) — business model changing; folder archived; channels off-sweep; light tier until reactivation. Board was clean — no loops crossed.

An un-archive is possible: when a client comes back in a narrower scope, reverse each sweep drop explicitly and record that the archive-time assumption ("involvement decays to zero") was wrong.

## Client-facing weekly + monthly reports

List the clients you owe a client-facing weekly/monthly report for *(example: Acme Protocol)*. Only AM-lead accounts with active delivery qualify; the report follows the lead AM, so a support / single-deliverable / on-call / PM account never gets one. An obligation can be **retired upstream** without anyone telling you (reporting moved into dashboards, a reminder bot that stopped) — when the evidence says so, treat the reports as neither owed nor retired until you confirm with leadership; record the doubt here, dated, then the resolution.

## Maintenance

New client folder, role change, contact swap or a status flip made on evidence → propose updating this table, with the date + evidence, and the matching `System/Watchboard.md` threshold row, `System/Surfaces.md` rows and `System/BrainSync.md` mapping in the same block — they move together on every book change.
