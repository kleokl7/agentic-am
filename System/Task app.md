---
status: off
app: Todoist
project_id: "[your-project-id]"
last_pull_utc:
---

# Task app

The board works by itself. Enable this optional mirror by choosing one private project, authorizing its connector, filling in the ID and setting `status: on`. On first use, preview matches before creating anything. Disable by setting `status: off`. Keep the project intact.

## Setup

Map each client to a label. Keep state labels `waiting`, `deliverable` and `upsell` separate. Mirror the visible title, active rule, planned date and priority from [[System/Task rules]]. Map 🔺 to P1, ⏫ to P2, 🔼 to P3 and 🔽 to P4, accounting for the connector’s priority numbering. Preserve manual notes, comments and the original request. Prepend a dated progress note only when facts change.

## Pull procedure

1. For `pull task app`, every sync and before writing a mirrored task, check project identity, permissions and recent activity. Read all pages of open tasks, completions, changes, deletions and comments since the last successful cutoff with overlap. Verify missing IDs individually. Reconcile the open list and archive after an activity gap. Missing data cannot establish a deletion.
2. Use the same stable local keys in all snapshots. Store the returned ID on the task as `app_id`. Match it first, then verify client and identity. Resolve title collisions and possible recurring successors before writing. Use [[System/Task app map]] only to migrate older links.
3. Before changing the saved baseline, normalize local and remote snapshots to the fields in `System/State/tasks.json`. Sort labels and comment IDs. Include description hashes when available. Run `python3 .scripts/workflow.py compare --snapshots LOCAL REMOTE`. Exit 1 with differences means review the proposed changes. Pull user edits, push verified local changes, and keep both sides of a conflict until resolved. Preserve a removed due date unless it leaves a waiting item without its next check.
4. Reconcile every completed occurrence with the board. Closing a personal action leaves unverified outcomes open. For a routine, check the actual next slot and preserve the external recurrence. Keep off-calendar work paused until its restart condition is met.
5. Under the writer lock, recheck activity. Apply only the approved differences and verify fields by ID. On a timeout, check whether the change already happened before retrying. Persist the returned ID, operation evidence and new comparison baseline only for verified writes. Keep unresolved operations for the next pass. Update `last_pull_utc` only after a complete pull. Flag partial reads and unresolved conflicts.

## Friday drift check

Compare IDs, states, labels, priorities, dates, recurrence rules and user comments. Review unresolved operations and disabled routines. A mirror must never send messages or close a client commitment by inference.
