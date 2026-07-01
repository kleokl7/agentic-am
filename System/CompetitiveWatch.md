# Competitive watch — per-client registry

`last_confirmed: YYYY-MM-DD`  ← the Friday registry check bumps this; `lint vault` flags if >14 days stale.

Drives the manual `market watch [client]` trigger (per CLAUDE.md routing) and the §14 report-nudge ("→ consider `market watch [client]` before [event]"). **Per-client competitive *depth* lives in `/[Client]/Competitive landscape.md`** (the canonical analysis files). This registry is the lightweight watch-list + sector keywords + watch sources + a `### Seen` cache so a `market watch` run doesn't re-surface the same news twice.

> The Acme block below is a **fictional worked example**. Replace it with a block per active client.

## How `market watch` uses this

- For the named client (or all active clients): WebSearch each competitor + sector keyword, recency-filtered since the last run / `### Seen` dates; WebFetch promising hits; dedup against `### Seen`.
- Output a chat-only briefing — **move → so-what for the client → client-facing line.** Append surfaced URLs to `### Seen` with the date.
- Material moves → next report `🧠` (strategic) / `🔮` (time-sensitive) + Entity Updates (`/Companies/[Competitor].md` Timeline, notability-gated) + optional "flag X to [client]" task in `/Tasks.md`.
- **Freshness:** Friday confirmation bumps `last_confirmed` and adds/removes competitors as the landscape shifts. A new competitor seen 3+ times → propose a `/Companies/` page.

## Scope

Active clients sweep routinely. `standby` / `idle` clients are kept for continuity but skipped on routine sweeps until re-activated. Internal accounts carry a product-watch only if a competitive-asset narrative depends on it.

---

## Acme Protocol  → depth: `/Acme Protocol/Competitive landscape.md`
*(One-line description of what Acme does and its market.)*
**Watch-list:** [Competitor A] · [Competitor B] · [Competitor C].
**Sector keywords:** [keyword 1] · [keyword 2] · [keyword 3].
**Watch sources:** [source 1] · [source 2].
### Seen
- none yet

---

## Standby / idle — skip routine sweeps until re-activated

*(List standby/idle clients here with their watch-lists, kept for continuity.)*
