# Client brain push — vault → per-client repos (OPTIONAL module)

> **Delete this file and the Surfaces section if your team has no client-brain repos** (`System/Surfaces.md` "Client brain repos", the `push brain` row in `System/CLAUDE.md` §11, and the client-brain step of the sync). Nothing else depends on it.

Push of your vault context into the per-client brain repos (registry → `System/Surfaces.md` "Client brain repos"). A client-brain repo is a private git repo per client, owned by `[brain owner]`, that holds screened raw sources, cited knowledge pages and delivery trackers for that one client. **The vault stays the working truth; each repo receives it.** The repo's own `AGENTS.md` and `rules/` govern everything written inside it and override this file on any conflict.

## Trigger + cadence

- **Every sync, or chosen days.** Each repo's Surfaces row sets its cadence: `every sync`, a set of days (e.g. `Mon, Wed, Fri`), or `frozen`. The day's first sync on a push day (`sync`, `daily report`, `Monday report`, `Friday report`) pushes each due repo after the vault writes and before the vault Log entry. The delta runs from the repo's last push, so off-day context lands in the next push. A sync on a non-push day, and a same-day `sync (update)`, push nothing and say so in the Log (`Client brains: no push (<day>)`).
- **One push agent per repo**, run in parallel after the vault writes; the main thread passes each its window, previous push hash and the day's document parts. Each agent keeps its scratch files in its own subfolder of the session scratchpad (two agents sharing one folder overwrite each other).
- **`push brain [client]`**: an ad-hoc push for one client, e.g. after a major meeting.
- A `frozen` repo takes no push. A client with no repo is skipped and named in the Log entry.
- Loud failure: the sync entry carries one line per repo, `client-brain: <repo> ✓ <hash>` or `protocol-incomplete: client-brain — <repo> — <reason>`.

## What one push carries (delta since the repo's last vault push)

Follow the repo's `AGENTS.md` and its `rules/` files (information, updating, tracking) in that order.

1. **Raw sources** → `sources/raw/<provider>/`, screened, each registered in its manifest (sha256, processing state, reviewer, `imported_at` UTC, origin, coverage) and in the repo's source index:
   - the swept Slack messages of the client's registered channels since the last push;
   - new meeting notes for the client (Meeting summary + Transcript; never `### My notes`; nothing after your last line on a recording with a private tail, `System/CLAUDE.md` §9);
   - the client chat's Telegram dump from the sync's live read (Surfaces "Telegram chats"), or a Desktop export when the read fell back to one;
   - one dated document: the day's report context for the client (its Brief lines and its `## [Client]` section of `/Tasks.md`, with backtick lines and the `### Standup` block stripped — the block repeats the calendar and can carry private links) and the changed blocks of its `Deliverables.md`. Label it an internal AM record: analysis, not independent proof.
2. **Knowledge**: only material changes, cited to the sources above; unconfirmed facts → the repo's open-questions page; decisions → its decisions page; refresh the knowledge index.
3. **Delivery**: the repo's task tracker (stable `TASK-` ids from the client's open board tasks) and its deliverables tracker (`DEL-` ids; complete only with evidence); then scope tracking and the delivery index. **Write deliverables so a reader can count them**, including a senior's check-in agent that reports from the repo: every delivered item is its own `DEL-` entry with its date, the scope line it counts against and its evidence; every scope line carries an up-to-date count (delivered N of target for the period); an out-of-scope line says so with its date; a line with no evidence says `not evidenced`, never blank.
4. **Log**: one dated UTC entry in `log/`, linked from the log index.
5. **Verify + publish**: the repo's validator and tests pass; targeted `git add` (never `-A`); commit; `git pull --rebase origin main`; `git push origin main`. A rejected push → rebase, never force.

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

The last vault push per repo only. Each sync's Log entry carries the push hashes and what each push held (`Client brains:` line); each repo keeps its own `log/`; older state is in git history of this file.

| Repo | Push | last_push | Commit | What it held |
|---|---|---|---|---|
| `acme-protocol-client-brain` | every sync | — | — | *(example — no push yet; the first push fills the row)* |
| `[offboarded-client]-client-brain` | frozen | 2026-06-24 | `0000000` | *(example)* final update; the repo README marks the brain closed |

A push stopped partway (on your word, or by a failure) leaves partial edits in the clone: stash them, name the stash in this section, and start the next push from a clean clone.
