# Log

Run-log. Every run appends one entry, **newest at top**. Never hand-authored. Full contract → `System/CLAUDE.md` §3 (disposition ledger, `Writes:` list, run-commit) and §11 (pre-flight, write-claim check).

**`last_run_ts` = the timestamp of the newest *sweep-bearing* entry** — a run that actually read surfaces (daily / Update / Monday / Friday / refocus fanouts). Ad-hoc execution and approval runs append entries but **never move it**; opening the delta window at one of those silently drops everything since the last real sweep. It drives the next run's delta window and the Slack `oldest` epoch — real clock time, never rounded.

**Entry shape:**

```
## [YYYY-MM-DD HH:MM] <trigger> | window: <ISO from> → <ISO to> | baseline: <the sweep-bearing entry used for last_run_ts>
- tasks: N created / N updated / N completed-swept · validator: `N passed · N warnings · N errors` (+ warning dispositions)
- dispositions: N create / N update / N watch / N assist / N not-a-task — <one line per candidate>
- client asks: <each client-channel ask + its disposition, or none>
- coverage: <every Surfaces.md row + Team Brain row: ✓ swept (N) · ✗ read-OK-empty · ⊘ read-FAILED (reason) · ⊘ not-swept (reason)>
- watchboard: <per client: tripped / clear / unverifiable counts> · unverifiable detail: <condition + reason, per client>
- meeting notes: <N new (list)> · transcript diff run: yes/no per note · auto-filled from Team Brain: <list or none>
- protocol-incomplete: <each skipped/failed required step, or none>
- Writes: <every file path this run wrote, or `none`> · **commit: `<hash>`**
```

**Integrity rules (checked after every append):** newest-first still holds; code fences balance (even count) and no `## [` header sits inside a fence; the count of `^## \[\d{4}-\d{2}-\d{2}` headers went up by exactly one. Entries older than 30 days rotate to `/Archive/Log archive/YYYY-MM.md` (`.scripts/rotate.py`).

<!-- Run entries append above this line, newest first. This file starts empty. -->
