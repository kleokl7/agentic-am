# Client roster

Canonical home for client **status**, **sweep tier**, **thresholds**, your **role**, key contacts, board rank, message scope, client-brain push and the archived list. Read at run time. Client history and open loops live on `/Companies/[Client].md`. Table cells are capped at 200 characters (lint); anything longer belongs on the Companies page, in `Deliverables.md` or in the Log. **This is the file you personalize most.**

> The rows below are a **fictional worked example**: clients **Acme Protocol** and **Nova**, a parked account **[Client C]**, contact **Dana**, leadership **Morgan**, co-lead **Riley**. Replace them with your own portfolio; keep the columns and the rules.

## Status → what the sync does

| Status | Sweep | Execution proposals | Typical roles |
|---|---|---|---|
| `active` | one full agent | yes, inside the role | PM · AM lead · support (someone else leads) · single deliverable |
| `light` | the shared light agent: registered channel + new notes; escalates on any signal | none | parked · blocked-unsigned · no engagement |
| `archived` | none | none | listed below |

**Role** is free text: what you do on the account. **Thresholds follow the role:** lead **3 / 5 / 2** · non-lead **7 / 10 / 3** · internal **off / 7 / off** (silence / blocker / reply, in days; `off` = the condition does not apply). Retier in the same edit as a role change. **Msgs** = message-scoped: you hold client-facing comms and get Client + Team blocks in the weekly digest. **Push** = client-brain repo push (optional module: `System/BrainSync.md`; registry in `System/Surfaces.md`). **Focus** = what the client is, the shape of the engagement and its folder. It holds no live state ("unanswered", "unsigned", "waiting on"): that goes stale here, and its home is `Deliverables.md` Trajectory.

**A narrowed role never narrows the sweep.** Support scope, a single deliverable, a parked arc all keep their agent; silence is bought with `red-accepted:` in Health, never by loosening the tier (`System/CLAUDE.md` §1).

## Board rank — `Tasks.md` client order

You set it; Claude never re-ranks silently. The accounts taking your active attention sit at the top. Slots are held when a client archives.

1. [Agency internal] — always top. Your own projects that are not clients may take sections right after it, with no roster row or agent; the agency-internal agent carries their signal.
2. Acme Protocol — AM lead
3. Nova — support; Riley leads
4. [Client C] — light (parked); keeps its section with `No outstanding tasks` until it signs or archives

A ranked client with no tasks shows `## [Client]` + `No outstanding tasks`. An unranked client that gets a task is appended last and you are asked where to slot it.

## Active clients

| Client | Status | Silence / Blocker / Reply | Msgs | Push | Role | Key contacts | Focus |
|---|---|---|---|---|---|---|---|
| [Agency internal] | active (internal) | off / 7 / off | no | ⊘ no client-brain repo | Team member | [[Morgan]] (leadership), [[Riley]] | Internal ops and the `Tasks.md` catch-all for non-client one-offs. |
| Acme Protocol | active | 3 / 5 / 2 | yes | optional: `[brain-org]/acme-protocol-client-brain` when the module is on | **AM — lead.** [[Riley]] co-leads Mon–Thu and is off Fridays; you are sole lead on Fridays. | [[Dana]] (day-to-day, approves) · [[Morgan]] (contract, renewal) | *(example)* Launch campaign, KOL program, PR, daily posts + replies. `term_end: 2026-08-31`. Folder `/Acme Protocol/`. |
| Nova | active | 7 / 10 / 3 | no | ⊘ no client-brain repo | **Support** — [[Riley]] leads; your named contribution is the community workstream. | [founder] (decides) · [day-to-day contact] | *(example)* Site build, content and community toward a launch. Riley's items are watch, not tasks. Folder `/Nova/`. |
| [Client C] | light | 7 / 10 / 3 | no | ⊘ no client-brain repo | **Parked** — nothing signed; you would lead on signature. | [client contact] | *(example)* Proposal sent, no signature. Light sweep only; a client-side message, a signature or a payment escalates it. Folder `/[Client C]/`. |

**Row conventions:** a status or role change is written into the cell with its date and the instruction or evidence that drove it. A flip made on evidence rather than on your instruction carries `[confirm: ratify the status flip]` until you ratify it. An ambiguous answer of yours is recorded as `[confirm: read as …]`, never silently interpreted.

## Archived — skip in sweeps

One line each, newest first; open loops and owners live on the Companies page. **Archive ≠ churn** unless stated: name the kind of ending (churn · non-renewal · wind-down · handoff · book change), every open loop that crossed the boundary with its receiver (`⚠️ leaves with NO owner` where none), and the money state.

- **[Client E]** (2026-05-30) — *(example)* handoff, not churn: live under [[Riley]]. Two loops crossed to Riley (the launch date, the unfunded moderators); one refund question left with no owner and went to [[Morgan]]. → `/Companies/[Client E].md`

A page for an account you touch but do not hold carries `book: other-am` in its frontmatter (Templates "Companies page schema"), which exempts it from the roster-completeness lint.

## Team routing

Senior tasking comes from [[Morgan]] (list your other senior stakeholders here). A senior naming you in an internal meeting or DM is a task, no role triage (Schemas "Ownership"). [[Riley]] co-leads Acme Protocol Mon–Thu, is off Fridays and leads Nova. Who covers which account during leave goes here, with the hand-back trigger. Detail → `/People/`.

## Maintenance

A new client, a status or role change, or a contact swap is **one edit across three places:** this table (row + board rank), `System/Surfaces.md` (channel, Telegram and client-brain repo rows) and, for a new client, the folder + `Deliverables.md`. Thresholds follow the role the client arrives at. A new arrival gets no agent until you say it is an account.

- **A returning client is a restore, not a create:** check `/Archive/<Client>/` first and `git mv` the folder back. A create splits the account's history across two paths.
- **An archive moves the folder too:** `git mv "<Client>" "Archive/<Client>"` in the same run, then repoint any path-style `[[<Client>/…]]` link. A root folder left behind keeps raising lint triage lines.
- **Handover rule:** a handover moves open loops, not account names. Name every open item and who receives it, in the row or the archived line. An item that crosses unowned is written `⚠️ leaves with NO owner`, never dropped.
