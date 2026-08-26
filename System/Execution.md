# Execution — working client tasks

Loaded for any **execution ask**: work a task, draft or produce a deliverable, prepare comms, research for a client, run a marketing/PR skill. Companion to `System/CLAUDE.md` §11 "Ad-hoc asks" (the cheap *read* path); this file pins how to *work* once reading is done. Report triggers never load it.

**One principle:** the vault protocols govern **state** (tasks, entities, deliverables, logs); execution produces **work** (drafts, documents, messages, research). Every work product gets a home, task state tracks the work, and nothing sends or publishes without an explicit go.

## 1. Orient

1. Run the §11 client-scoped read path: roster row → `Deliverables.md` (Health, Scope, Contract, Trajectory) → `/Companies/[Client].md` + relevant `/People/` → the client's `/Tasks.md` section → the 2–3 newest meeting notes.
2. Resolve aliases (§5) and conflicts (§9a). Personal boundary always.
3. Widen only on need: one Slack channel by `channel_id` (Surfaces.md); the client's Brain folder by slug (may be a day stale — say so); calendar via connector. Never the recorder API; never an external read tool (e.g. an X search client) unless asked or genuinely needed.

**The failure mode is ceremony, not blindness** — don't re-read the world for a small ask, and don't fan out.

## 2. Task state while executing

- **Find the task first** — dedup per §3 against `/Tasks.md`. Match → work under it. No match + self-owned → create it (`[ ]`, `📅` today) before starting.
- **On start:** `[/]`, roll `📅` to today. **Progress:** one dated plain sub-bullet per session (never a backtick — that channel is yours). **Blocked:** `[/]` → `[>]` + `#waiting` + a blocker note naming who.
- **Done:** `[x]` only on your explicit word or a confirmed delivery event. **Producing a draft is not done** — the task stays `[/]` until you ship it or say shipped.
- **Validate every write:** `python3 .scripts/validate_tasks.py`; errors fixed or logged `protocol-incomplete`; warnings dispositioned. Then the "Tasks written/changed this run" chat summary.

## 3. Work products — `/[Client]/Drafts/`

Canonical home (§13); created on first need; agency-internal → `/[Agency internal]/Drafts/`.

- **One file per work product**, `[What it is], [Mon D].md`, line 1 `[[Client]]`.
- **Chat-first for small things.** A Slack/Telegram/email draft lives in chat — plain text, no code blocks or inline backticks (you copy-paste into Slack). It gets a file only if it must survive the session or you ask.
- A shipped deliverable's *event* routes to the Delivery log at sweep time; the draft stays as the artifact. Shipped or superseded >30 days → archive candidate on a Friday pass (flag, don't auto-move).
- **Never draft inside** `Deliverables.md`, entity pages, meeting notes, reports or `/Tasks.md`.

## 4. Voice + formatting

- **Client- and team-facing drafts are your voice, not report voice.** STE governs Claude's own replies and reports, never a draft in your or the client's voice. Ground truth: the message-corpus notes in `System/Templates.md` "Monday/Friday message blocks" — and your own real messages.
- Shared/visible artifacts (Miro, canvases, client docs): factual tone, observations only, ✅/❌/📝 tags — interpretation stays internal.
- Bold one key phrase per unit. Never bare `M/D` dates. Files store absolute `YYYY-MM-DD`.
- Client-facing HTML uses your agency's design system — name where it lives (a reference file to copy the style block from).
- Run every draft through the AI-tells list (Templates "Report voice") before presenting.

## 5. The send gate (must-follow)

**Drafting is free; sending is gated.** Never send a Slack / Telegram / email / task-tool comment / calendar change, and never publish or post, without your explicit go **on that specific item, in chat, this session**.

- The go names the item ("send it", "post that"). A broad "handle it" authorizes the *work*, never the *send*.
- **One go = one send** — never generalizes to the next message or session.
- Reads are unrestricted inside the registry. After a send: dated note under the task; a delivery → Delivery-log row.
- **Subagents never send anything** — they return drafts.

## 6. Tools during execution

| Tool | Rule |
|---|---|
| Slack | Read by `channel_id` from Surfaces.md, using its "Slack tool rule"; never an auth-gated server that fails headless. Send → §5. |
| Team Brain | Read-only source (slug map → Surfaces.md). Writes only via `System/BrainSync.md`. |
| Meeting recorder | Never auto-fetch. Missing transcript → Brain auto-fill path, else flag. |
| External read tools (e.g. an X search client) | Explicit ask or genuine need only; read-only. |
| Calendar / email / task tool / design tool | Reads free where needed; any write, send, comment or event change → §5. A view-only design seat is read-only regardless. |
| WebSearch / web | Free for research the ask needs; cite what gets used. |
| Your marketing/PR skills | On explicit ask. Outputs are work products → §3 home + §2 task state. A skill with a publish/announce step still passes §5 unless running that skill *was* the explicit ask. |

## 7. Close-out — every execution run that writes

Same rails as any writing run: task direct-writes + chat summary; entity/Deliverables changes via §6 proposal blocks; wiki-link validation; one-line `/System/Log.md` entry (non-sweep — `last_run_ts` unmoved) + run-commit + write-claim check. Chat-only asks skip all of it. Intelligence noticed in passing → flag in chat for the next report's `💡` pass.

## 8. Execution subagent prompt

Dispatch a subagent only when the work parallelizes or exceeds the main thread's scope. Self-contained:

```
You are helping [YOUR NAME], Account Manager at [Your Agency]. Their workspace is an
Obsidian vault; you are executing ONE bounded piece of work inside it, not maintaining it.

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
- NEVER read /Private/ or /Quick note.md (personal boundary).
- NEVER send, post, or publish anything, anywhere.
- Write no files unless this prompt names the exact path.
- Conflicting sources → System/CLAUDE.md §9a precedence: transcript beats AI summary;
  /Tasks.md beats both for active state.
- Dates absolute (YYYY-MM-DD). Facts you cannot verify → [confirm: …] markers.

Return as your final message: the finished draft/answer, a "sources read" list,
and any [confirm: …] markers.
```

The main thread owns everything downstream: file writes, task state, proposal blocks, the send gate.
