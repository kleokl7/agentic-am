# Execution — working client tasks

Loaded for any **execution ask**: work a task, draft or produce a deliverable, prepare comms, research for a client, run a marketing/PR skill. Companion to `System/CLAUDE.md` §11 "Ad-hoc asks" — that block pins the cheap *read* path; this file pins how to *work* once reading is done. Report triggers never load this file.

**One principle:** the vault protocols govern **state** (tasks, entities, deliverables, logs). Execution produces **work** — drafts, documents, messages, research. This file connects the two: every work product gets a home, task state tracks the work as it moves, and nothing sends or publishes without an explicit go.

*(Added 2026-08-18 — the system told agents how to READ the workspace (§11 ad-hoc, §13 homes, §9a precedence) but not how to WORK in it: no execution workflow, no home for work products, no task-lifecycle rules outside Ingest, no tool/send gates outside reports, no orientation prompt for execution subagents.)*

## 1. Orient — how the workspace fits together

The vault is your client brain (`System/CLAUDE.md` §1). Facts live at canonical homes (§13); everything else wiki-links to them. Before working:

1. Run the §11 client-scoped read path: `System/ClientRoster.md` row → `/[Client]/Deliverables/Deliverables.md` (Health + Scope + Contract + Trajectory) → `/Companies/[Client].md` + relevant `/People/` pages → the client's `## section` in `/Tasks.md` → the 2–3 newest meeting notes.
2. Resolve aliases at mention time (§5). Resolve conflicts by precedence (§9a). Personal boundary always (§2 — never `/[Private]/`, never `/Quick note.md`).
3. Widen only on need: one Slack channel by `channel_id` from `System/Surfaces.md`; the client's Team Brain folder by slug if your team runs one (may be a day stale — say so); calendar via connector. Never the meeting-recorder API (§9), never an external read tool (an X search client, a trends API) unless explicitly asked or the task genuinely needs it (§2).

**The failure mode here is ceremony, not blindness** — don't re-read the world for a small ask, and don't fan out. One client, one read path.

## 2. Task state while executing

Execution runs write task state as they go (direct-write authority per §3):

- **Find the task first.** Dedup per §3 (normalized verb + primary entity) against `/Tasks.md`. Match → work under it. No match + self-owned work → create it (`[ ]`, `📅` today) before starting.
- **On start:** set `[/]` and roll the `📅` to today.
- **Progress:** append ONE dated plain sub-bullet per session under the task — what moved, what's next. Plain bullet, never backtick (backticks are your channel, §10). Its own line, never glued onto an existing bullet (§3 appended-notes rule).
- **Blocked on someone:** flip `[/]` → `[>]`, add `#waiting` + a blocker note naming who.
- **Done:** `[x]` only on your explicit word or a confirmed delivery event (§3 completion rule). **Producing a draft is NOT done** — the task stays `[/]` until you ship it or say shipped.
- **Validate every task write:** run `python3 .scripts/validate_tasks.py` after changing `/Tasks.md`; structural errors must be fixed or logged `protocol-incomplete`, and every warning gets a `fixed` / `accepted` / `deferred` disposition. The validator is read-only.
- After any write: the **"Tasks written/changed this run"** chat summary (§3).

## 3. Work products — where drafts live

**Canonical home: `/[Client]/Drafts/`** (§13 row). Folder created on first need; agency-internal work → `/[Agency internal]/Drafts/` (name the folder after your agency, matching your `Tasks.md` catch-all section).

- **One file per work product**, named `[What it is], [Mon D].md` (mirrors meeting-note naming). Line 1 = `[[Client]]` routing link.
- **Chat-first for small things.** A Slack/Telegram/email message draft lives in chat — plain text, no code blocks or inline backticks, because you copy-paste it into Slack. It gets a file only if it must survive the session or you ask.
- A finished deliverable's *event* routes to the Delivery log at sweep time per §4/§8; the draft file stays in `Drafts/` as the artifact. A draft shipped or superseded >30 days → archive candidate on a Friday pass (flag, don't auto-move).
- **Never draft inside** `Deliverables.md`, entity pages, meeting notes, reports, or `/Tasks.md` — state files hold state.

## 4. Voice + formatting of produced work

- **Client- and team-facing drafts are YOUR voice, not report voice.** The Simplified Technical English rules govern Claude's own chat replies and reports — never a draft written in your or the client's voice. Ground the voice in your real messages: `System/Templates.md` "Messages" corpus notes are the ground truth. Record your agency's house style (fonts, colours, document shape for client-facing HTML/decks) in `SETUP.md` and point here.
- Shared/visible artifacts (whiteboards, canvases, client docs): **factual tone, observations only, ✅/❌/📝 tags** — interpretation stays internal.
- Bold the single key phrase per unit. Never bare M/D dates (`6/12`) — write `Jun 12`. Files store absolute `YYYY-MM-DD` dates (§8 rule).
- Run every draft through the AI-tells kill list (`System/Templates.md` "Report voice"; re-read against the list if unsure) before presenting.

## 5. The send gate (must-follow)

**Drafting is free; sending is gated.** Never send a Slack message, Telegram message, email, project-tool comment, or calendar change — and never publish or post anything — without your explicit go **on that specific item, in chat, this session**.

- The go names the item: "send it", "post that", "reply with this". A broad "handle it" / "take care of X" authorizes the *work*, never the *send*.
- **One go = one send.** It never generalizes to the next message or the next session.
- Reads are unrestricted inside the registry (`System/Surfaces.md` by ID).
- After a send: dated note under the task; if it's a delivery → Delivery log row per §4.
- **Subagents NEVER send anything** — they return drafts to the main thread.

## 6. Tools during execution

| Tool | Rule |
|---|---|
| Slack | Read by `channel_id` from `System/Surfaces.md` (never search-discovery). Send → §5 gate. Use whichever MCP server actually exposes `slack_read_channel`; never an auth-gated server that fails headless (Surfaces.md server rule). |
| Team Brain (optional) | Read-only source (slug map → Surfaces.md). Never write into it; vault → Brain pushes only via `System/BrainSync.md` triggers. |
| Meeting recorder (Fireflies, Fathom, …) | Never auto-fetch (`System/CLAUDE.md` §9). Missing transcript → Brain auto-fill path if you run a Brain, else flag. |
| External read tools (X search client, trends, …) | Explicit ask or genuine need only (§2). Read-only — they never post. |
| Calendar / email / project tool / design tool | Reads free where the ask needs them. Any write, send, comment, or event change → §5 gate. A view-only design seat is read-only regardless. |
| WebSearch / web | Free for research the ask needs. Cite what gets used. |
| Marketing/PR skills you've installed | Run on explicit ask (their own triggers). Outputs are work products → §3 home + §2 task state. A skill whose contract includes a publish/announce step still passes the §5 gate — unless running that skill WAS the explicit ask. |

## 7. Close-out — every execution run that writes

Same rails as any writing run (`System/CLAUDE.md` §11 ad-hoc): task direct-writes + chat summary; entity/Deliverables changes via §6 proposal blocks; write-time wiki-link validation; one-line `/System/Log.md` entry + run-commit + write-claim check. Chat-only asks with no writes skip all of it. Intelligence noticed in passing → flag in chat; it routes to the next report's 💡 pass (never written anywhere mid-ask).

## 8. Execution subagent prompt (self-contained template)

Dispatch a subagent only when the work parallelizes or genuinely exceeds the main thread's scope. The prompt is self-contained — the agent has no conversation history:

```
You are helping [YOUR NAME], Account Manager at [Your Agency] ([one line on what
the agency does]). Their workspace is an Obsidian vault; you are executing ONE
bounded piece of work inside it, not maintaining it.

Task: <what to produce, for which client, and the done-condition>.

Read, in order, nothing wider:
1. System/ClientRoster.md — the <client> row
2. /<Client>/Deliverables/Deliverables.md (Health, Scope, Contract, Trajectory)
3. /Companies/<Client>.md + the /People/ pages the task names
4. The <client> ## section in /Tasks.md
5. The 2–3 newest files in /<Client>/Meeting notes/ (folder may be "Meetings"
   or "Meeting Notes" — match case-insensitively)

Aliases (same person/client, never create duplicates): <paste the relevant
System/CLAUDE.md §5 rows for this client>.

Rules:
- NEVER read /[Private]/ or /Quick note.md (personal boundary).
- NEVER send, post, or publish anything, anywhere.
- Write no files unless this prompt names the exact path.
- Conflicting sources → System/CLAUDE.md §9a precedence: transcript beats AI
  summary; /Tasks.md beats both for active state.
- Dates absolute (YYYY-MM-DD). Facts you cannot verify → [confirm: …] markers.

Return as your final message: the finished draft/answer, a "sources read" list,
and any [confirm: …] markers.
```

Main thread owns everything downstream of the return: file writes, task state, proposal blocks, the send gate.
