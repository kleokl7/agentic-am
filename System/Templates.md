# Templates

The fictional [[Tasks]] board demonstrates the layout. Follow [[System/Task rules]] for states and [[System/Reporting]] for the Brief, standup and digest. See [[System/Sync]] for run order.

## Changed this run

Printed in chat after every run that writes entity, Deliverables or registry files (CLAUDE.md §6). One line per file:

```
### Changed this run
- `Companies/Acme Protocol.md` — Timeline: 2026-06-23 contract signed; CU rewritten (renewal clause added). Source: Morgan DM, Jun 23
- `Acme Protocol/Deliverables/Deliverables.md` — Scope: launch-week KOL wave added with three dated obligations. Source: [[Acme Protocol weekly sync, 2026-06-20]]
- `System/Surfaces.md` — Nova community channel registered from the mention-harvest. Source: `#nova-internal`, Jun 23
Revert any line: say `revert <file or item>`.
```

## Tasks Archive

```
# [Client]

## Done

- [x] Completed task ✅ YYYY-MM-DD
	  [optional context line(s)]
	  Source: [[meeting note or plain text]]
```

Client = `# H1`, present only with ≥ 1 Done entry; one `## Done`; append at bottom (oldest → newest). Wiki-links and backtick annotations preserved. Never invent a Source wiki-link. **Done = off your plate, not outcome-confirmed.**

**Archive a completion** with the actual completion date, original task title, relevant context and source. Preserve the scheduled occurrence and any successor in task state.

## People page schema

Frontmatter: `name`, `company` ([[wiki-link]]), `role`, `relationship` (client contact / colleague / external / partner), `last_updated`, `last_verified`.
Body: optional contact links | `### Current Understanding` (2–5 sentences) | `**Works with:**` + `**Involved in:**` | `### Timeline` (newest first, dated, sourced). `People/_TEMPLATE.md` carries the scaffold.

## Companies page schema

Frontmatter: `name`, `type` (client / prospect / partner / competitor / internal / tool / product / parent), `status` (active / light / archived / prospect), `last_updated`, `last_verified`, optional `book: other-am` (an agency-active client on another AM's book, exempt from the roster-completeness lint). `lint.py` validates these catalogues.
Body: `### Current Understanding` (3–5 sentences) | `**Agency relationship:**` + `**Key budget/deal info:**` + `**Agency team:**` + `**Key people:**` | `### Timeline`. `Companies/_TEMPLATE.md` carries the scaffold.

## Deliverables.md schema

```
---
client: X
status: active | light | archived
last_updated: YYYY-MM-DD
---

# X — Deliverables

## Scope
**Daily standup** — the sync builds X's `### Standup` from these lines (CLAUDE.md §7a):
- <Label> · <deliverable> · <Mon–Fri | Mon, Wed, Fri | days with a card> [· optional] [· calendar: <project>] [· link: <pipeline> report | <url>]

- [recurring commitment — cadence — target]
- [one-off deliverable — status]

## Contract & terms
[Retainer, cycle dates, term_end: YYYY-MM-DD, budgets, KPIs.]

## Spend
*External costs + held client budgets, evidence-based — no invoice feed; gaps named, never guessed. Last reconciled: YYYY-MM-DD.*
- YYYY-MM-DD — [item] — [amount or [confirm: amount]] — [committed | paid | held | disputed | refunded | prospective] — source

## Delivery log
| Date | Deliverable | Source |
|---|---|---|

*Out-of-scope items carry a `(+)` suffix.*

## Notes
[Dated material facts — invoices, blockers.]

## Trajectory
arc: pre-signature | ramping | steady | expanding | winding-down | at-risk | paused   ·   as-of: YYYY-MM-DD   ·   confidence: confirmed | inferred | [confirm: <the specific unknown>]
- Through — <what runs to the current horizon>
- After — <what happens past it: continuation, handoff, or [confirm:]>
- In flight — <live bets that change the arc — omit if none>
- Ending — <what sunsets — omit if none>

## Health
status: 🟢 | 🟡 | 🔴   ·   last_assessed: YYYY-MM-DD
- Last positive client signal: YYYY-MM-DD — <what>
- Last friction / unresolved ask: YYYY-MM-DD — <what>
- Open money loop: <link to Notes> | none
- Last client-side contact: YYYY-MM-DD — <who, where>
- One-line read: <why this colour>
- red-accepted: YYYY-MM-DD — <the standing driver> (optional — an operator-acknowledged standing 🔴)
```

**Absolute dates only** in Health, Trajectory, Notes. Age is computed at read time; lint flags relative phrases.

**Spend:** a cost enters when it appears on a swept surface, with date, amount (or `[confirm:]`), status, source. Never total the block as if complete. `Last reconciled:` bumps on the Friday pass.

**Health scoring** follows [[System/Watchboard]]. Review relationship, delivery, commercial and communication evidence separately. Label missing evidence unknown.

**Trajectory** is the canonical home for account direction. `Through` + `After` required; `In flight` / `Ending` only when real. `as-of` bumps on every rewrite; header `confidence` is the weakest line's. `[confirm: …]` names the specific unknown, never a guess. **Reassess during reconciliation** from the raw block + the run's evidence and writes the change directly; the per-client agent only returns it raw + contradicting evidence. An arc change is a C6 trip and owns that client's next team-message ⭐.

**Stale-fact guard** (every sync): for every active client, scan Scope, Contract & terms, Notes, Trajectory, Health for any date ≤ today; resolve each against this run's evidence (happened / moved / overdue) and rewrite; with no evidence, mark `[confirm: <unknown>]` and link an open commitment with owner and review date. A passed date with no resolution and no marker = `protocol-incomplete: [client] — stale dated fact ([line])`. A contract end inside 7 days is a 🔴 C1.

## Delivery evidence

Keep the task ID and occurrence date in the client Delivery log alongside the evidence. For example, `acme-post · 2026-06-23` identifies a scheduled post. A task checkbox by itself cannot establish delivery.

## Summary-vs-transcript diff

Compare the actual speaker, request, owner, due date and decision with each summary claim. Cite the transcript position for corrections, omissions and uncertain attributions. Do not infer an assignment from attendance.

## Log entries

Use the real local minute for both the heading and commit subject. Keep sweep entries within 40 lines and other entries within six. List every changed relative path in backticks, including the Log itself. The writer checks the list against the staged paths.

```md
## [YYYY-MM-DD HH:MM] <trigger> — <result>
- Changes and evidence
- Coverage, unresolved gaps and next action
- Writes: `System/Log.md` · `Tasks.md`
```
