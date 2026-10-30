# Aliases — canonical name resolution

The full alias table, kept out of `System/CLAUDE.md` §5 to cut the per-session load. **Load on:** any Ingest, any entity write, `process meeting notes` and execution orient (`System/Execution.md` §1). CLAUDE.md §5 keeps only the pairs that have caused real damage. Add rows here as new spellings appear; propose a §5 promotion only when a mis-resolution costs something.

**Rules:** resolve at mention time; raw transcripts keep their spelling; never fabricate a `[[link]]` — every target here must exist in `/People/` or `/Companies/`, otherwise the target is plain text; one person or client, one page.

Expect a burst of new variant spellings whenever the recorder changes, a new client onboards, or someone joins a call with an accent the recorder has not heard before. Raw transcripts keep their spelling — resolve at mention time, don't rewrite the transcript.

> The rows below are **fictional examples** matching the scaffold cast (Acme Protocol, Nova, Dana, Morgan, Riley). Each shows a failure mode that cost real time in a live vault. Delete them and add your own.

| Variant | Resolves to | Note |
|---|---|---|
| `[recorder spellings of your name]` | `[YOUR NAME]` (your own People page, if you keep one) | **Your own name, mis-heard.** The recorder renders it several ways; add each spelling here, or a transcript line that names you reads as someone else's and the task is dropped (Schemas "Ownership" step 5). |
| `Riley Chen` / `Riley C` | **Riley Chen (Nova, client-side marketing — plain text)** | ⚠️ **Not [[Riley]]**, your co-lead. **Two people, one first name — always qualify**, in tasks, notes and messages. Never resolve one to the other. Plain text until the notability gate passes. |
| `Novak` / `Nova K` | `[[Nova]]` | **Not a person.** The recorder rendered the account name as a surname ("the new one, call it Novak"), and a phantom contact was nearly tracked. Never an entity. |
| `Acne Protocol` / `Acme Proto Call` / `Akme` | `[[Acme Protocol]]` | Recorder errors on the brand. **Never an entity and never a client-facing spelling.** |
| `Acme` / `ACME` / `acme-protocol` / `Acme Labs` | `[[Acme Protocol]]` | **One engagement, one page**, however the contract, the channel and the repo spell it. If a client runs two legally separate brands under one engagement, the alias is a vault convenience only: the brand wall in its `Deliverables.md` Notes governs every client-facing word. |
| `Nova Wallet` | `[[Nova]]` | **The product; Nova is the company.** Never a second company page — that splits one client across two files. |
| `danabytes` / `@danabytes` | `[[Dana]]` | Her personal handle in the client Telegram. **A personal handle never appears in a client-facing document**; write her name. |
| `Morgen` / `Morgan T.` | `[[Morgan]]` | Recorder and email-signature spellings. One person, two renderings — never count twice in an attendee list or a senior-tasking check. |
| `Echo` / `the reply tool` | **Echo — the agency's reply-automation tool (plain text)** | **A tool, not a person.** "Echo will cover replies" means the tool runs, not that [[Riley]] does the reply work. Never a People page; never an owner on a task. |
