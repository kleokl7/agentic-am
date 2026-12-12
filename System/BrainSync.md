# Client brain push — vault → per-client repos (OPTIONAL module)

> Optional. Leave the Push column off unless an approved private destination exists. Verify remote identity, access and any client-specific exclusions before writing.

Push of your vault context into the per-client brain repos (registry → `System/Surfaces.md` "Client brain repos"). A client-brain repo is a private git repo per client, owned by `[brain owner]`, that holds screened raw sources, cited knowledge pages and delivery trackers for that one client. **The vault stays the working truth; each repo receives it.** The repo's own `AGENTS.md` and `rules/` govern everything written inside it and override this file on any conflict.

## Trigger + cadence

- Use the exact schedule in [[System/Surfaces]]. `Mon, Wed, Fri` runs once per scheduled date, `every sync` on each sync. Keep `off` and `frozen` inactive. Check for a prior successful update before retrying a missed push, even on an off day.
- Collect the screened delta since each destination’s last verified commit. Keep separate working folders. Only the designated writer may apply a change.
- **`push brain [client]`**: an ad-hoc push for one client, e.g. after a major meeting.
- A `frozen` repo takes no push. A client with no repo is skipped and named in the Log entry.
- Loud failure: the sync entry carries one line per repo, `client-brain: <repo> ✓ <hash>` or `protocol-incomplete: client-brain — <repo> — <reason>`.

## What one push carries (delta since the repo's last vault push)

Follow the repo's `AGENTS.md` and its `rules/` files (information, updating, tracking) in that order.

1. **Raw sources** → `sources/raw/<provider>/`, screened, each registered in its manifest (sha256, processing state, reviewer, `imported_at` UTC, origin, coverage) and in the repo's source index:
   - the swept Slack messages of the client's registered channels since the last push;
   - approved client-specific meeting evidence with private notes and private asides removed,
   - the client chat's Telegram dump from the sync's live read (Surfaces "Telegram chats"), or a Desktop export when the read fell back to one;
   - one dated document: the day's report context for the client (its Brief lines and its `## [Client]` section of `/Tasks.md`, with backtick lines and the `### Standup` block stripped — the block repeats the calendar and can carry private links) and the changed blocks of its `Deliverables.md`. Label it an internal AM record: analysis, not independent proof.
2. **Knowledge**: only material changes, cited to the sources above; unconfirmed facts → the repo's open-questions page; decisions → its decisions page; refresh the knowledge index.
3. **Delivery**: the repo's task tracker (stable `TASK-` ids from the client's open board tasks) and its deliverables tracker (`DEL-` ids; complete only with evidence); then scope tracking and the delivery index. **Write deliverables so a reader can count them**, including a senior's check-in agent that reports from the repo: every delivered item is its own `DEL-` entry with its date, the scope line it counts against and its evidence; every scope line carries an up-to-date count (delivered N of target for the period); an out-of-scope line says so with its date; a line with no evidence says `not evidenced`, never blank.
4. **Log**: one dated UTC entry in `log/`, linked from the log index.
5. **Verify and publish.** Run destination checks, review only approved paths, verify private remote and check for concurrent changes. Use a normal push. Confirm the remote commit before recording success. Stop on conflict.

## What stays out of a push

- **The repo's rules decide what may be written.** If the repo has no screening rules of its own, screen the diff yourself before the commit (names in KYC or legal contexts, wallet or account numbers, HR and deal material beyond commercial terms) and log what was held back.
- **Brand wall.** When one client runs two public brands that must not be linked in public, the client's repo may hold both in internal records; label each item with its brand and never write repo text that reads as public copy linking them.
- **DM-sourced lines stay out.** Slack DMs are a configured source for no repo unless its rules say so. A line of the dated document whose source is a DM is left out, or goes in as a paraphrase with no DM reference.
- **Personal boundary holds absolutely:** `/Private/`, `/Quick note.md`, `### My notes` and backtick bullets never leave the vault.

## Vault-side bookkeeping

- Inside a sync: one Log line per repo (above); the repo hash is not a vault commit.
- Ad-hoc `push brain [client]`: non-sweep Log entry (≤ 6 lines) + one run-commit.
- Fail loudly (protocol-incomplete): validator failure, pull conflict, push rejection, a due client with no local clone.
- **Never create a client-brain repo from the vault side.** An active client that should have one and doesn't is a line for `[brain owner]`, not a repo you make.

## State

Use the per-destination receipts and pending list in `System/State/checkpoint.json`. Keep only evidence references and commit hashes in the run log. A standalone push records its hash in the Log without moving any read position.
