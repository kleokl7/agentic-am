# Competitive watch — per-client registry

`last_confirmed: YYYY-MM-DD`  ← bumped only when a `market watch` run touches the registry. **No staleness flag, no Friday check** — manual-only.

**Manual-only (the operator's call):** `market watch [client]` runs exclusively on your explicit ask. Reports never nudge it (the old §14 "market-watch moment" trigger is retired), `lint vault` never flags this registry stale, and the registry is updated on demand — refresh a client's watch-list as part of the run that uses it. **Per-client competitive *depth* lives in `/[Client]/Competitive landscape.md`** (the canonical analysis files). This registry is the lightweight watch-list + sector keywords + watch sources + a `### Seen` cache so a `market watch` run doesn't re-surface the same news twice.

> The Acme block below is a **fictional worked example**. Replace it with a block per active client where a competitive angle exists.

## How `market watch` uses this

- For the named client (or all active clients): WebSearch each competitor + sector keyword, recency-filtered since the last run / `### Seen` dates; WebFetch promising hits; dedup against `### Seen`.
- Output a chat-only briefing — **move → so-what for the client → client-facing line.** Append surfaced URLs to `### Seen` with the date.
- Material moves → next report `🧠` (strategic, weekly) / `💡` card (time-sensitive) + Entity Updates (`/Companies/[Competitor].md` Timeline, notability-gated) + optional "flag X to [client]" task Add to `/Tasks.md`.
- **Freshness:** each `market watch` run bumps `last_confirmed` and adds/removes competitors as the landscape shifts (no scheduled check — manual-only). A new competitor seen 3+ times → propose a `/Companies/` page.

## Scope

Active clients sweep when asked. `standby` / `idle` clients are kept for continuity but skipped on a "all clients" run until re-activated; a client that reactivates is swept again from that date. **Archived clients are kept as history and never swept** — strike the heading, keep the block. Internal accounts carry a **product-watch** only if a live narrative depends on it (e.g. a clone risk that feeds a valuation conversation).

**Watch-list hygiene:** a company that is simultaneously a vendor in the client's stack AND a build-vs-buy substitute is never framed as a pure competitor in client-facing material — note the dual role on the block. A competitor that is a **name twin** of the client (same word, different company) gets an explicit "never conflate" line, matching the §5 alias rule.

---

## Acme Protocol  → depth: `/Acme Protocol/Competitive landscape.md`
*(One-line description of what Acme does and its market.)*
**Watch-list:** [Competitor A] · [Competitor B] (*closest narrative twin — add to the depth file*) · [Competitor C] (*also a vendor in the stack — never frame as pure competitor*) · *(distribution threat)* [large incumbent].
**Sector keywords:** [keyword 1] · [keyword 2] · [keyword 3] · [regulation / policy keyword].
**Watch sources:** [data dashboard] · [trade outlet 1] · [trade outlet 2] · [researcher accounts on X].
**Compliance note:** *(optional — a platform policy or regulation that bounds what competitors can do; weight every competitor read against it.)*
### Seen
- none yet

---

## Standby / idle — skip routine sweeps until re-activated

## [Client C] (standby since YYYY-MM-DD)  → depth: `/Archive/[Client C]/Competitive landscape.md`
**Watch-list:** [Competitor D] · [Competitor E].
**Sector keywords:** [keyword 1] · [keyword 2].
**Watch sources:** [source 1] · [source 2].
### Seen
- none yet

---

## ~~[Archived client]~~ (archived YYYY-MM-DD — history only, do not sweep)  → depth: `/Archive/[Archived client]/Competitive landscape.md`
*(Keep the block as history; strike the heading; never sweep.)*
### Seen
- none yet
