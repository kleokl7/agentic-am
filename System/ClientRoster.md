# Client roster

Full client roster + archived list + client-report scope detail. `System/CLAUDE.md` §1 keeps only the mission summary, the role lens and the handover rule; this file holds the full lookup detail. **This is the file you personalize most — it defines who your clients are, what state each is in, and what your role on each one is.**

> The rows below are a **fictional worked example** (client **Acme Protocol**, second client **Nova**, teammate **Alex** = co-lead, **Sam** = leadership, contact **Dana**). Replace the whole table with your own portfolio.

## Board rank — `Tasks.md` client order

The order client sections appear in `/Tasks.md` (top-level, project-style; manual — you set it). Within a client, tasks bucket then sort by due, then priority (`System/CLAUDE.md` §3).

**Ordering principle:** the top of the board is the accounts taking your **active attention** — the accounts you lead sit above the accounts you support, and the support accounts sit above the single-deliverable and parked ones. Re-rank on your say-so only; Claude proposes, never re-ranks silently.

1. [Agency internal] — always top
2. Acme Protocol — **sole lead** (AM); the biggest number on the book
3. Nova — PM
4. [Client C] — standby

**Rank hygiene:**
- A ranked client with no tasks still shows its `## [Client]` heading + `No outstanding tasks`.
- Clients not in the rank carry no `Tasks.md` section while they have no tasks; if one gets a task, append it after the last ranked client and **ask where to slot it**.
- **When an account is archived, hold its slot (`~~strike~~` it) rather than renumbering** — the remaining ranks keep the positions you set. Note the archive date and who leads it now.
- **A new account under a stop-work / unsigned contract is appended at the bottom** — not a judgement about its importance; it reflects that nothing should be worked on it until the block clears. Re-slot when it does.
- **An archived client's heading may stay in `/Tasks.md` only while a close-out residual is open** (an unanswered refund question, a broken access handover). Drop the heading when the residuals close.

## Active clients

**Status column is canonical** (`System/CLAUDE.md` §1/§7 read it). What each status draws:

| Status | Meaning | Sweep tier | Execution |
|---|---|---|---|
| `active` | live engagement you lead, support, or hold a single deliverable on — **and parked accounts you must keep watching** | **full** per-client fanout agent | proposals per your role tier (below) |
| `standby` | engagement wound down, may return | light (combined) agent | none until reactivation |
| `idle` | contract paused, nothing moving | light agent | none |
| `temp-coverage` | you cover a colleague's account short-term | light agent (or full, if you're sole lead for the period) | as the arrangement says; record the hand-back trigger |
| `blocked-unsigned` | an account the agency is contractually stopped on (unsigned contract / no payment / a stop-work order) but which must still be watched | light agent | **none — no delivery work is proposed until the block clears** |
| archived | off your book (see the archived list) | **none** — skip in sweeps | none |

*`blocked-unsigned` exists to close a hole: a status that is neither `active` nor standby drew no agent at all, so a blocked account would have been swept by nothing while its stop-work aged. A status with no sweep tier is a client nobody is reading.*

| Client | Status | Role | Key contact | Focus |
|---|---|---|---|---|
| Acme Protocol | active | **AM — sole lead** (Alex co-leads Mon–Thu and is off Fridays, so Fridays you are sole lead) | Dana (client day-to-day); Sam (leadership, high-level) | *(example)* Launch campaign, KOL program, PR, weekly usage-metrics recap to Dana. Folder `/Acme Protocol/`; entity `/Companies/Acme Protocol.md`; tasks `## Acme Protocol`. |
| Nova | active | PM | — | *(example — a second client for cross-client illustration)* Full project visibility: board, access checklist, call scheduling. |
| [Client C] | standby (wound down YYYY-MM-DD — reason) | AM | — | Light-tier sweep only until reactivation. Folder archived to `/Archive/[Client C]/`; channels dropped from the sweep. |
| [Agency internal] | active (internal) | Team member | Sam (leadership) | Internal ops + the `Tasks.md` catch-all for non-client one-offs. |

**Row conventions:** when a status or role changes, write the change into the cell with its date and the instruction or evidence that drove it (*"on-call from YYYY-MM-DD — your own answer on the board"*); when a flip is made on evidence rather than on your instruction, carry a `[confirm: ratify the status flip]` marker until you ratify it. A garbled or ambiguous answer of yours is recorded with a `[confirm: read as …]` marker, never silently interpreted.

### Role lens — what your role on an account means

| Tier | Meaning | Sweep | Execution proposals |
|---|---|---|---|
| **PM** | full project visibility — you own the board, access, scheduling | full | everything on the project |
| **AM lead** | operational + delivery; you own the relationship | full | everything on the account, incl. grounded upsells |
| **Support** | someone else leads and you contribute inside their lead | full | only inside your named contribution; the lead's items are watch, not tasks |
| **Single-deliverable** | one named workstream and nothing else | full | that workstream only |
| **On-call** | not the AM of record; you step in when asked | full | none unless asked; chases on the account are not yours |

**A narrowed role never narrows the sweep.** Support scope, a single deliverable, a parked arc or an on-call posture all keep the full agent: the point of support is knowing, and **a parked account's whole risk is that nobody is watching it** — a live re-engagement can sit unseen for days on an account everyone assumed was idle. **Silence in the report is bought with `red-accepted:` in the client's Health block, never by demoting the tier.**

*Watch the support tier itself: if support-scope accounts on your book keep leaving by archive rather than by handover — still live under someone else's lead — ask whether support is a tier you actually operate or a label that precedes an archive.*

**The bar** on every tier you lead is account-management excellence — anticipate the client, fast turnaround, deliver value before it's asked, ground every upsell in a named need, catch balls before they drop, own the relationship.

### Handover rule (must-follow)

**A handover moves open loops, not account names.** When an account changes hands — to you, from you, or between teammates — the run names **every open item on it and who receives each one**, in the roster row and the archived block. The failure this prevents has two shapes: clients left waiting on a person who is on leave, and a wave of *"not for me to chase"* closures that name no successor for a renewal date, a budget conflict or an aging invoice. **An item that crosses the boundary unowned is written as unowned** — `⚠️ leaves with NO owner` — never dropped.

### Senior stakeholders (senior-tasking exception, `System/CLAUDE.md` §9)

The people whose direct tasking crosses roles — a directive from one of them naming you creates a task without role-triage. *(Example: **Sam**.)* List yours here.

### Temporary coverage

When you cover a colleague's account short-term, add a `temp-coverage` row above with the **hand-back trigger** (a date, a return from leave, a checkpoint call). At hand-back: record what was pending and uncoordinated, hand it over explicitly, and re-status or remove the row. The account then drops out of your sweep like any other AM's account.

### Other AMs' accounts — the `book: other-am` convention

A `/Companies/` page may exist for an account you touch but do not hold (a former temp-coverage client, a sister account in a group). Give its frontmatter `book: other-am` — `lint vault`'s roster-completeness check then exempts it from "active client entity with no roster row". Without the marker, every active-status company page must map to a roster row, a `Tasks.md` section, a client folder and a `Deliverables.md`.

## Archived / standby clients

**Archived clients (do not include in active reports / sweeps):** list them here, newest first, each as one dense block:

- **Name (archived YYYY-MM-DD — on whose instruction, quoted if yours).** **What kind of ending:** churn / genuine non-renewal (contract ended, no renewal) / wind-down (the agency closed it, e.g. refunded an unused budget; note whether the client ever acknowledged) / handoff (still live under `[teammate]`) / **book change** (still live and in term under someone else's lead — you simply stopped tracking it). **What left the sweep:** folder → `/Archive/[Name]/`, channel off-sweep (ID), Brain slug dropped, Watchboard row removed, `/Companies/[Name].md` status → archived, `## [Name]` removed from `/Tasks.md` (or kept while a named residual is open). **Health at archive.** **Open loops that crossed the boundary — each named to a receiver**, dated where they have dates, with `⚠️ leaves with NO owner` on any that do not. **Money state at archive** (last payment received, next invoice date, anything unconfirmed). **Aliases:** whether the client's alias rows stay live in `System/CLAUDE.md` §5 (they do if the account is still a live agency client that keeps appearing in transcripts).

*(Example: **[Client C] (standby YYYY-MM-DD).** Business model changing; folder archived to `/Archive/[Client C]/`; its Slack channels dropped from the sweep; light-tier only until reactivation. No open loops crossed — the board was clean.)*

Keep their `/Companies/[Name].md` entity + any `/Archive/[Name]/` deliverables as history; drop their channels from the sweep (move to `System/Surfaces.md` archived section). **An un-archive is possible** — a client can come back on the board in a narrower scope; when it does, reverse each of the sweep drops explicitly and record that the archive-time assumption ("involvement decays to zero") was wrong.

## Client-facing weekly + monthly reports — scope rule

You only submit client-facing weekly/monthly reports for clients you own as **AM lead with active delivery**. **List those clients here** *(example: Acme Protocol)*. PM/internal accounts, support scope, single-deliverable and on-call roles do **not** get client report submissions — **the report follows the lead AM**, so a support-scope account you rejoined does not put it back on your list. An idle client's report is dropped on your say-so (*"doesn't need one"*). Surface the cadence as recurring tasks in `/Tasks.md` when due.

*A reporting obligation can also be retired **upstream** without anyone telling you — an ops decision to move client reporting into dashboards or a shared Brain, a reminder bot that stops firing, a coordination channel archived. When the evidence says the obligation is gone, do not treat late reports as owed **and** do not treat them as retired until you confirm with leadership; record the doubt here, dated, until the answer lands, then record the resolution and keep the history.*

## Maintenance note

If Claude notices a new client folder, role change, contact swap, or a status flip made on evidence, propose updating this table (with the date + the evidence), and propose the matching `System/CLAUDE.md` §1 / `System/Surfaces.md` / `System/Watchboard.md` threshold-row updates in the same block — the four move together on every book change.
