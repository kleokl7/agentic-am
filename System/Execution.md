# Execution — working client tasks

Loaded for any **execution ask**: work a task, draft or produce a deliverable, prepare comms, research for a client, run a marketing/PR skill. Companion to `System/CLAUDE.md` §11 "Ad-hoc asks" (the cheap *read* path); this file pins how to *work* once reading is done. The sync never loads it.

**One principle:** the vault protocols govern **state** (tasks, entities, deliverables, logs); execution produces **work** (drafts, documents, messages, research). Every work product gets a home, task state tracks the work, and nothing sends or publishes without an explicit go.

## 1. Orient

1. Run the §11 client-scoped read path: roster row → `Deliverables.md` (Health, Scope, Contract, Trajectory) → `/Companies/[Client].md` + relevant `/People/` → the client's `/Tasks.md` section → the 2–3 newest meeting notes.
2. Resolve aliases (`System/Aliases.md`; the dangerous pairs in CLAUDE.md §5) and conflicts (§9a). Ownership per Schemas "Ownership". Personal boundary always.
3. Widen only on need: one Slack channel by `channel_id` (Surfaces.md); the client's newest Telegram read (the last sync's dump, a fresh read-only `.scripts/telegram_read.sh --since <ISO>` run if that dump is too old, or a Desktop export, when Surfaces "Telegram chats" is set up — say its time) when the ask turns on what the client last said; calendar via connector. The recorder only when you ask (the sync owns the sweep). External read tools (for example an X/Twitter API) only when asked or genuinely needed.

**The failure mode is ceremony, not blindness** — don't re-read the world for a small ask, and don't fan out.

## 2. Task state while executing

- **Find the task first** — dedup per CLAUDE.md §3 against `/Tasks.md` and the archive (30 days). Match → work under it. No match + self-owned → create it (`[ ]`, `📅` today, a verb-first title, one priority level) before starting; it reaches the secondary task app per §7.
- **On start:** `[/]`, roll `📅` to today. **Progress:** rewrite bullet 1 in place with the state and the next move (the context contract allows two bullets; a dated third bullet is a validator warning). Never a backtick: that channel is yours. **Blocked:** `[/]` → `[>]` + `#waiting`, and bullet 1 names who holds it.
- **Done:** `[x]` only on your explicit word or a confirmed delivery event. **Producing a draft is not done** — the task stays `[/]` until you ship it or say shipped.
- **Validate every write:** `python3 .scripts/validate_tasks.py`; errors fixed or logged `protocol-incomplete`; warnings dispositioned. Then the "Tasks written/changed this run" chat summary.

## 3. Work products — `/[Client]/Drafts/`

Canonical home (§13); created on first need; agency-internal → `/[Agency internal]/Drafts/`.

- **One file per work product**, `[What it is], [Mon D].md`, line 1 `[[Client]]`.
- **Chat-first for small things.** A Slack/Telegram/email draft lives in chat — plain text, no code blocks or inline backticks (you copy-paste it into Slack). It gets a file only if it must survive the session or you ask.
- A shipped deliverable's *event* routes to the Delivery log at sweep time; the draft stays as the artifact. Shipped or superseded >30 days → archive candidate on a Friday pass (flag, don't auto-move).
- **Never draft inside** `Deliverables.md`, entity pages, meeting notes, reports or `/Tasks.md`.

## 4. Voice + formatting

- **Client- and team-facing drafts are your voice, not report voice.** A style rule you set for Claude's own replies (a simplified-English rule, say) never governs a draft in your or the client's voice. Ground truth: the voice notes in `System/Templates.md` "Messages — team block" and "Messages — client block", and your own real messages.
- Shared/visible artifacts (whiteboards, canvases, client docs): factual tone, observations only, ✅/❌/📝 tags — interpretation stays internal.
- Bold one key phrase per unit. Never bare `M/D` dates. Files store absolute `YYYY-MM-DD`.
- Run every draft through the AI-tells list (Templates "The Brief", "Cut on sight") before presenting.

**Length — the first draft is the short one.** In real use, drafts were cut again and again, often twice on one piece ("half the size", "just five"). You ask for more when you want more.

- **Telegram / Slack message:** 8 lines or fewer, one idea per line. A reply that answers several questions gets one short paragraph per question: three sentences at most, about 25 words each (a two-sentence cap only produced 60-word sentences).
- **Team update:** one context line, then one action line per person (`@Name — what, by when`).
- **Creator / KOL brief:** 2 pages at most; a "never" list of 5 items at most; plain words, no mechanics explanations. Say what the creator posts and why it matters now. **Compliance text stays exact:** a legal disclosure, a partner's do-not-claim rules and required names are kept, verbatim where they were given.
- **Cut filler and repeats, never the reason** you gave for a point.
- **Client doc:** numbers, decisions, guardrails. No best-practice commentary.
- **Plain words:** a term the reader would not say out loud → cut it or explain it in five words.
- **Short version first;** offer the long version in one line.

**Client-facing HTML follows your agency's design system / brand book.** Name where it lives once, here: the live book (URL + owner), a working copy in the vault (`/[Agency internal]/Templates/…`), the brand-asset folder, and the **one house template** every client-facing page starts from (reports, wrap-ups, plans, playbooks, pitches, proposals, scope and pricing offers, briefs). When the brand book changes, it overrides every older look; retire the old templates the same day rather than keeping two.

- **A scrolling document, never slides.** Every part of the house template is optional, the closing too (a pitch ends on its call to action, a report on a thank-you, a plan on nothing). Keep the template's header comment as its part menu.
- Copy the template, keep its `<style>` and `<script>` blocks, then add task classes in the same tokens. Run the brand book's QA list before you see it. Internal-only HTML is free to differ.
- **Visual check before you see it:** render the page (headless Chrome or a browser) at 1440 px and 390 px and look at both screenshots. Headless Chrome clamps narrow windows, so for 390 px load the page inside a 390-px-wide iframe; headless Chrome may also not exit after the screenshot, so run it with a timeout and a fresh `--user-data-dir`, and kill it. Body text 16 px or more · no wide empty side columns · no cut-off or overlapping labels · no sideways scroll at 390 px · every visual drawn. Fix, then show.

## 5. The send gate (must-follow)

**Drafting is free; sending is gated.** Never send a Slack / Telegram / email / team task-tool comment / calendar change, and never publish or post, without your explicit go **on that specific item, in chat, this session**.

- The go names the item ("send it", "post that"). A broad "handle it" authorizes the *work*, never the *send*.
- **One go = one send** — never generalizes to the next message or session.
- Reads are unrestricted inside the registry. After a send: bullet 1 of the task says what went out and when; a delivery → Delivery-log row.
- Writes to your own secondary task app (`System/Task app.md`, when on) are bookkeeping that mirrors the board, not sends.
- **Subagents never send anything** — they return drafts.

## 6. Tools during execution

| Tool | Rule |
|---|---|
| Slack | Read by `channel_id` from Surfaces.md, using its "Slack tool rule"; never an auth-gated server that fails headless. Send → §5. |
| Client-brain repos (optional) | Write targets (registry → Surfaces "Client brain repos"); read on demand for history only. Writes only via `System/BrainSync.md`. |
| Meeting recorder | On your ask only, through the connector, never the browser. The sync's recorder sweep fills meeting notes (CLAUDE.md §9). |
| Google Doc (new) | Drive connector `create_file` with the content (`text/html` or `text/markdown` converts to a Doc). One failed try → a markdown file in Drafts, and say so. **Never type a document through the browser.** |
| Google Doc (edit, new tab) | If your connector cannot change an existing Doc's content or add a tab → markdown in chat for you to paste. |
| .docx | The docx skill. Changes you must review → yellow highlight. |
| Whiteboard (e.g. Miro) | The connector; never the browser. |
| Forms with no connector | The browser is allowed. Search Drive for a form of the same name first; one form per brand; log every form URL (same-name duplicates are the failure mode). |
| Secondary task app (optional) | Through its connector, per `System/Task app.md`; never the browser. |
| External read tools (e.g. an X/Twitter API) | Explicit ask or genuine need only; read-only. |
| Calendar / email / team task tool / design tool | Reads free where needed; any write, send, comment or event change → §5. A view-only design seat is read-only regardless. |
| WebSearch / web | Free for research the ask needs; cite what gets used. |
| Your marketing/PR skills | On explicit ask. Outputs are work products → §3 home + §2 task state. A skill with a publish/announce step still passes §5 unless running that skill *was* the explicit ask. |

**When a route fails twice:** stop, say which route failed and why, and give the work as markdown in chat or in Drafts. Never switch to driving the browser for work the table gives to a connector or a skill.

## 7. Close-out — every execution run that writes

Same rails as any writing run:

- Task direct-writes + the "Tasks written/changed this run" chat summary.
- **Secondary task app:** when `System/Task app.md` says `status: on`, every task this run creates also goes to the app in the same run (label, priority, due, description), and its ID joins the module's ID map (`System/Task app map.md`); a bullet-1 rewrite adds a dated entry to the app description; a task this run closes is completed there too. Name the count in the Log entry.
- Entity / Deliverables changes direct-written with the "Changed this run" list (CLAUDE.md §6); wiki-link validation.
- A non-sweep `/System/Log.md` entry (≤ 6 lines, `last_run_ts` unmoved) + one run-commit + write-claim check.

Chat-only asks skip all of it. Intelligence noticed in passing → say it in chat for the next sync's `💡` pass.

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
System/Aliases.md rows for this client>.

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

The main thread owns everything downstream: file writes, task state, the secondary task app, the change list, the send gate.
