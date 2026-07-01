# Schemas

Reference catalogues: task format + tags + full analysis trigger set + lint checks. Loaded on demand by report generation and `review tasks` / `lint vault`. CLAUDE.md retains the abbreviated 8-trigger version inline; this file holds the full 14.

## Task format + tags

Active tasks live in **`/Tasks.md`** — a Markdown checklist in per-client sections, each split into `### Overdue` / `### Today` / `### Tomorrow` / `### This Week` / `### Coming Up` / `### Backlog` buckets (no external task API — the Markdown is the board). Full rules → CLAUDE.md §3; skeleton → `System/Templates.md` "Tasks.md skeleton". Done history → `/Archive/Tasks Archive.md`.

- **Client = `## [Client]` section**, every active account (include the agency-internal catch-all); a section persists (showing `No outstanding tasks`) until the client goes inactive. **Bucket = `###` subsection:** `Overdue` (`📅` already passed, any state; daily-recurring rolls to today so never here) / `Today` (due today + daily-recurring) / `Tomorrow` (due tomorrow) / `This Week` (later this week; week starts Monday) / `Coming Up` (dated beyond this week) / `Backlog` (no ETA or paused indefinitely). Omit empty buckets; keep the client heading. Random / archived-client tasks → the agency-internal catch-all.
- **Ordering is manual** — client sections follow the board rank in `System/ClientRoster.md`; within a bucket Claude sorts due-first (oldest-overdue/soonest → undated last), then priority (🔺 → ⏫ → 🔼 → none). No query engine to lean on.
- **State = checkbox:** `- [ ]` open · `- [/]` in progress · `- [x]` done (transient — swept on the next daily report). `[/]` is the in-progress state. **A `[/]` task is never moved to Backlog** — it stays in Today (or Overdue if its ETA passed), even when `#waiting`; only `[ ]` open tasks drop to Backlog.
- **Priority (emoji, zero or one):** 🔺 / ⏫ / 🔼 / none. **Due:** `📅 YYYY-MM-DD` (optional; drives bucketing + ordering). **Recurring:** `🔁 <rule>`.
- **Tags:** `#waiting` marks a Backlog item someone owes (with a note naming who/what) · `#upsell` = a grounded upsell. Any old `#backlog` tag is **retired** — the `### Backlog` bucket replaces it. A new tag beyond `#waiting` / `#upsell` = tag-drift (→ Schema Update).
- **Sub-bullets under a task:** a plain `- general context` bullet (Claude-written) and a `` - `backtick note` `` bullet (your input channel; §10 override keywords act there). `[[wiki-links]]` allowed.
- **No API, no project id, no sync, no board** — the main thread reads + direct-writes `/Tasks.md` and sweeps `[x]` to `/Archive/Tasks Archive.md`.

## Analysis triggers — full catalogue (CLAUDE.md §14)

On every report run, scan for these patterns and surface only when evidence exists. Empty triggers stay silent (per §7's "specific + evidence-based + actionable" rule).

| Trigger | Surface as |
|---|---|
| 2+ open tasks blocked on the same upstream entity | "Blocker convergence: [[X]] gates 3 items — [list]. Move on [[X]] is the leverage step." |
| Same blocker / pattern named in 2+ client meeting notes within 7 days | "Cross-client pattern: [theme, e.g. reply-guy mechanics] — consolidate research / generalize approach." |
| An entity's timeline gains 3+ entries in 7 days | "Activity spike on [[X]]: [list]. **Propose Current Understanding rewrite** in the next Entity Updates block (per §6) — route deterministically as a rewrite proposal, not as 'may need rewrite'." |
| A Done task title implies an obvious follow-up (verb + downstream target) | "Closure unlocks: [[X]] is done — propose follow-up task: [draft]." |
| Two clients receive the same KOL / partner / vendor activation | "Vendor reuse: [[X]] active for [[A]] and [[B]] — track aggregate spend / reuse learnings." |
| Same intervention pattern (engagement mechanic, PR posture, content cadence, structural fix) applied at 2+ clients with directionally consistent outcomes | "Cross-client playbook candidate: [pattern]. Active at [[A]] and [[B]]; consider formalising for reuse." Distinct from vendor reuse (vendors) and blocker convergence (entities) — this is technique reuse. |
| Invoice / payment named in Daily.md without a `/Tasks.md` task or Deliverables Notes entry | "Money loop missing: [[X]] invoice has no tracking surface. Propose Notes entry." |
| Entity role transition (departure, role change, handover) | "Handoff to track: [[X]] → [[Y]]. Affects Deliverables.md agency-team line for [client(s)]. Propose updates." |
| Inbox.md non-empty for ≥48h | "Inbox aging: process Inbox." |
| New task tag (beyond `#waiting` / `#upsell`) observed in this run not in the Task format catalogue above | "Tag drift: `#[tag]` seen on [task title]; propose Schema Update via Schema Updates block (see ## Schema evolution below)." |
| Done task closed but outcome event not visible (deal terms not signed, PR not published, deliverable not shipped) for 7+ days post-closure | "Outcome unconfirmed: [[task title]] marked Done [date]; no visible outcome event. Verify before logging entity timeline entry (per §4 Done semantics)." |
| Same blocker / theme / pattern named in 3+ daily-or-weekly reports across trailing 21 days | "Multi-report pattern: '[theme]' surfaced in reports of [list dates]. Treat as standing pattern, not a single-day item — name the upstream move." **At 3 reports / 2 Fridays, stop carrying forward — force a binary in `🔁`: kill / restructure / accept (no re-diagnosis without a logged decision). If the forced binary itself survives 2 further reports un-decided, promote it to `🎯 Top moves` as a stakes-ranked move — it competes for the lede; 🔁 stops being its home.** Also feeds the daily `🧠 Coach` compounding check. Both use the Templates.md "Daily.md trailing-window read". |
| Client `Deliverables.md ## Health` drops a level (🟢→🟡 or 🟡→🔴) since last assessment | "Client cooling: [[X]] [old]→[new] — [signal] → [move]. Surface in `🩺 Client health`." |
| Market-watch moment — competitor named in this run's swept surfaces for a client, OR client launch/TGE within ~2 weeks, OR upcoming client strategy call (next 48h–7d), OR `CompetitiveWatch.md ## Seen` >14d stale for an active client | "→ consider `market watch [client]` before [event]." Surface in `🔮 Looking ahead`; evidence-gated, silent otherwise. |
| A material detail in a transcript / note / Slack / DM not yet reflected in any task or prior report, that changes the picture | "🔎 Hidden: [[X]] said/did [detail] (source) — [why it matters] → [move]." Surface in `🔎 Signals & openings`. Transcripts are the prime source — the per-client agent mines them per §9 (transcript read is mandatory when present). |
| An open loop a client owns, or a topic raised in a recent meeting they'll likely follow up on | "🔎 Get ahead: [[client]] will likely raise [X] → put it on the table first." Surface in `🔎`. |
| Client names an unmet need / recurring pain / adjacent goal that maps to an agency capability, OR a cross-client playbook that worked elsewhere applies here | "🔎 Opening: [evidence — what they said/did] → [value-add framing]; never a reactive discount." Surface in `🔎`; optionally propose an `#upsell` task Add. The upsell-detection trigger — grounded in evidence, not manufactured. |

These route into the §7 skeleton sections per the "Intelligence is the entire report" routing table — `🔁 Stuck patterns` for recurrences/blocker convergence, `🔎 Signals & openings` for hidden detail / get-ahead-of-client / grounded upsell openings, `🧠 Coach's note` for your own capacity/sequencing/cross-client craft, `🧭 Where each client stands` for per-client state shifts, `🎯 Top moves` for sequence-driven leverage. Never a standalone Intelligence H3.

## Schema evolution

CLAUDE.md is a living schema. It evolves through observed reality, not through Claude's invention.

**Add a rule when:**
- Claude observes a pattern you've used 3+ times in distinct contexts that isn't in CLAUDE.md
- A new client / surface / convention emerges
- You give explicit guidance ("from now on…")

**Prune a rule when:**
- It hasn't fired in 90+ days
- It contradicts current practice
- A simpler rule subsumes it

**Process:** Claude proposes edits in a **Schema Updates** chat block (same shape as Entity / Deliverables Updates per §6). Format: `**Add §X**: [proposed text]`, `**Trim §Y**: [reason]`, `**Revise §Z**: [diff]`. Reply with `update all` / individual / `skip`.

**Triggers:** quarterly `review schema` (see §11) OR ad-hoc when Claude detects a pattern repeat or contradiction.

## Lint vault

Health-check pass run by `lint vault` trigger OR silently each report (per CLAUDE.md §7 step 4).

### Checks

- Entity files where `last_updated` < most recent timeline date → **frontmatter drift**.
- Entity files with `last_verified` > 90 days → propose Current Understanding re-examination.
- Wiki-links pointing to missing files → **broken links** (source file + missing target).
- Active-client `Deliverables.md` Delivery log with no entries in 7+ days while Done closures exist for that client → **delivery-log lag**.
- Open `/Tasks.md` tasks per CLAUDE.md §3 stale detection (overdue / stale-active / stuck `[/]` ≥3 days / demote-or-decide / `#waiting`-too-long ≥7 days / tag-lag).
- Entity timeline entries out of newest-first order.
- Entity file containing more than one `### Timeline` / `## Timeline` section → **structural drift** (surface file; propose consolidation, newest-first).
- `/Archive/Tasks Archive.md` or entity Timeline entries missing a Source line.
- `/Inbox.md` non-empty for ≥48h.
- `/Index.md` `last_refreshed` > 24h.
- `System/Surfaces.md` `last_confirmed` > 7 days → **registry stale** — propose Friday confirmation.
- Channel ID mention-harvested in a recent `/Log.md` run manifest but absent from `System/Surfaces.md` → **unregistered channel** — propose adding it (with ID).
- **Index.md fact without canonical home** — for each non-empty `/Index.md` line, verify its linked canonical home (per CLAUDE.md §13) actually holds the fact. Mismatches = routing errors; surface with offending `/Index.md` line + missing target.
- Same Deliverables item carried unresolved across 2+ Friday write passes (per §8) → escalate as discipline pattern.
- Client `Deliverables.md ## Health` 🟡/🔴 with `last_assessed` older than the latest report run, OR a 🔴 persisting across 2+ weekly assessments → **cooling-client early-warning** — surface client + signal for `🩺 Client health`.
- `System/CompetitiveWatch.md` `last_confirmed` > 14 days → **competitor-watch registry stale** — propose Friday confirmation.
- A meeting note containing a `### Transcript` whose run's `/Log.md` manifest does not record `diff run: yes` for it → **transcript not diffed** (summary-vs-transcript diff skipped; surface note path).
- An extracted action-item candidate in a run with NO disposition (`create` / `update` / `watch` / `assist` / `not-a-task`) in that run's disposition ledger → **undisposed-candidate** (silent-drop guard; surface the candidate + run date). Replaces any draft-anchored task-reconciliation check.
- A `[x]` done task still present in `/Tasks.md` after a daily / Monday / Friday report ran → **done-sweep lag** (the sweep didn't fire; surface task + run date).
- The latest `/Log.md` run entry missing a `task-snapshot:` line → **snapshot baseline missing** (the next run can't diff your between-run task changes).
- `/Tasks.md` carrying unswept `[x]` tasks, or growing unbounded → **active-file hygiene** (done belongs in `/Archive/Tasks Archive.md`).

### Output contract (executable, not narrative)

Writes `/Vault hygiene.md`:
- **Replace contents** (don't append).
- Set `last_lint: <YYYY-MM-DD HH:MM>` at top.
- Each check above emits **either** `0 offenders` **or** a bulleted list of files + missing targets.
- **Soft assertions** ("looks fine", "no obvious drift") = protocol-incomplete.

Monday/Friday reports embed a **decisions-only digest** in `## Vault hygiene` — only offender lines that need a decision (≤5), **quoted from this file** (never re-judged or paraphrased into a softer verdict), + a link to `/Vault hygiene.md` for the full lint. Lint runs **before** the report writes its subsection; the report quotes the lint, doesn't invent the verdict.
