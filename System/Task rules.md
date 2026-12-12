# Tasks and commitments

Use root `Tasks.md` for your own work. A secondary task app is optional. The generated [[System/Index|daily view]] shows responsibilities that remain open, including other people's work. Keep uncertainty visible without adding a checkbox to verify every routine action.

## Route a request

1. Look for actual resolution, a prior refusal and an existing commitment using the client, source message or recording ID, question number, task ID and campaign. Review 30 days of archive for duplicate personal actions. Keep long-running obligations regardless of age.
2. Follow the latest explicit decision. “Not mine” removes the personal assignment. Retain a client obligation with the correct owner. A later genuine reassignment can reopen it. Preserve original evidence.
3. A direct request from a named lead or a promise you make creates an action in your remit. Mention alone is context. Outside your remit, clarify with the lead once per source. Summary-only assignments stay unconfirmed until the dialogue or owner verifies them. Never infer ownership from attendance.
4. Separate every client question into its own record, even in a multi-part message. Assign a response or routing owner. Acknowledge each part with evidence. A task may cover several connected questions. Revisit older unanswered questions before considering a thread clear.
5. Classify as action, waiting, decision, team delivery, routine or information. Only personal actions and real decisions create personal tasks. Record the accountable person and review date for everything else with an outstanding outcome. If the owner is unclear, assign yourself the next ownership check. Route information and references to the appropriate record.
6. A paused or light account retains monitoring and payment checks. On handover keep every open item and name its recipient. An archive or change of role requires explicit transfer of outstanding obligations.

## Board and scheduling

Keep sections in roster order, with the internal account first. One root checkbox per action. Empty sections say `No outstanding tasks.` Standups precede buckets. Only recognized tasks carry checkboxes.

| State | Rule |
|---|---|
| `[ ]` | Accepted work. Unscheduled by default. |
| `[/]` | Actually underway. Preserve dates. |
| `[>] #waiting` | In Waiting with `Owner: Name`, what is owed, last contact if known, next move and a dated check. |
| `[ ] #deliverable` | Existing team tracker in Backlog with `Owner: Name`, `Review: YYYY-MM-DD` and client ETA when known. New handoffs normally live only in commitments. |
| Paused | Keep the original task ID and restore rule in state. No active date or recurrence. Name the restart condition. A reference is excluded from execution. |
| `[x]` | Personal action complete. Archive once with the actual date, context and Source. |

- Start the title with a verb and name the thing and person. Use 100 characters or fewer. A tracker can be a noun phrase. Keep task IDs outside the visible line. Allowed tags are waiting, deliverable and upsell.
- Two indented bullets of up to 200 characters each. Open the first with one bold phrase and a specific next move. The second is permanent, `Since Mon D — who requested what. Source: where`. Recurring tasks can omit context. Preserve user comments separately. Edit only on meaningful change.
- `📅` is the planned work date, or the follow-up date in Waiting. Keep the promised date separately as `Deadline: YYYY-MM-DD` and in the linked commitment. An explicit client date may fall on a weekend. Never move it to hide a slip. Default schedules and recurrences use workdays. Check `State/calendar.json`, leave and meeting load. Prepare before absence or name cover.
- Buckets in order are Overdue, Today, Tomorrow, This Week, Coming Up, Waiting, Backlog and Paused. Omit empty buckets. Use the report date. Keep recurring instances separate from one-offs, and weekdays only. Match standing Scope and calendar cadences. Record active, paused or ended and a restart condition. Never use a routine completion to clear an extra promise.
- One priority per action. 🔺 immediate consequence or hard deadline, ⏫ important today or blocking a dated commitment, 🔼 ordinary planned action, 🔽 optional. Respect manual priority and date changes. Reconsider when consequences change.
- Pick up to three focus actions by real impact and capacity. List genuine deadlines, quick replies, routine work and due follow-ups separately. Keep overflow explicit. Group checks by owner without merging the obligations. Never fabricate a new deadline or silently push an overdue promise.
- After three working days without real progress, reconsider ownership, a smaller next step or escalation. Review stale unscheduled tasks weekly. A changed timestamp, rewritten description or extra sync does not reset age. Record a real choice for decisions. No answer leaves the question open.

## Permanent state

See [[System/State/Open commitments]] for the full list. Use `State/commitments.json` for every unresolved question, material promise, approval, scope, payment and dependency. Stable key per issue. The fictional records show the required fields. Use client, kind, owner, item, immutable opened and source, last materially changed date, next workday review, priority, status and optional task ID, deadline and required outcome. Include the precise thread and part number in a question's source. Add new records for new issues even if another issue trips the same alarm. Never reuse an ID. Keep reviewed closed rows for replay.

- Open states are open, waiting, routed, partial, prepared and unconfirmed. Name the person who accepted a handoff, the date and next check. No payment, contract or unanswered question expires. Track explicit deadline changes with their source and original date.
- Resolved rows require a dated proof object with kind and source. A question needs kind `answered`, `answers` equal to the exact source key and an `answer` covering that part. A reply to a neighboring message, a later unrelated post or an acknowledgement does not establish this. Private confirmation can be cited without copying sensitive content.
- Decisions need kind `decision` and `choice`. Payment needs settlement proof. Terms need the signed or agreed terms. Delivered work needs the agreed milestone. Dropped requires kind `waiver`, `by`, `choice` and the explicit authorization. Never translate an empty completion into a choice.
- `State/occurrences.json` records the task ID, occurrence date, type, status and evidence. Use the correct stage from prepared, sent, published, approved, partial or unconfirmed. One occurrence per task and scheduled date. Keep actual delivery time separately when different. Mark exceptions individually. Evidence must match the task, client, occurrence and stage. Include task ID and occurrence date in the client Delivery log for verified events. Exclude unverified stages from totals, reports and standup Done.
- Close an ordinary personal action without inventing an outcome. A chase leaves payment open. A sent proposal leaves approval open. A tick on a decision leaves the answer unknown. Record an unresolved external outcome even when its task has left the board. Never automatically resend, pay or recreate it.

## Task identity

Use a durable local ID for each personal action in `State/tasks.json`. Keep the same ID through title, priority and due date edits. Store client, title without metadata, sorted labels, priority 1–4, state, date or null and optional recurrence rule. Use `open` for all active checkboxes, including waiting. Add `waiting`, `deliverable` or `upsell` labels to match the board. Keep a paused rule in state with `resume_when`. A `reference` links to a live routine via `covered_by`. A verified deletion needs `deletion_event`.

For a one-off completion, retain the planned date as `planned`, set state to `completed` and record the actual date in both the task and its event. For a routine, log each scheduled slot before moving to the next one. Keep the actual time separately. A reschedule without completion requires `move_source`. Record personal completions as type `action` with status `action complete`. Other events use type `delivery` and the stage above. An unconfirmed delivery needs an owner and next review. Never count a routine twice.

## Reviewing earlier evidence

For migrated history, use stable Q and D IDs in `legacy-questions.json` and `legacy-deliveries.json`. Leave both arrays empty on a fresh start. Preserve the original question and opening date. Record the check date, finding and source. A duplicate points to a non-duplicate item on the same account. A linked question inherits follow-up from its commitment. Keep an owner and review date on unresolved rows. A sent draft, payment chase and finance confirmation represent distinct milestones. Limit verified totals to the matching occurrence and count a public item only once.
