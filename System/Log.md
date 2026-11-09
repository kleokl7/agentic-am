# Log

Run-log, one entry per run, newest first (`System/CLAUDE.md` §2 + §11). Never hand-authored. `last_run_ts` = the newest **sweep-bearing** entry (a sync that read surfaces); execution, ad-hoc, `process` and system runs append entries but never move it. Entry shapes → `System/Templates.md` "Log entries" (sweep entry ≤ 40 lines; non-sweep entry ≤ 6 lines; no commit hash — lint pairs the `run:` commit by timestamp). Rotates at 14 days via `.scripts/rotate.py`. **Never read this file in full once it grows:** find the baseline with `grep -n -m1 -E '^## \[[^]]+\] (sync|daily report|Monday report|Friday report)' System/Log.md`, then read that entry only; a sweep entry's header opens with its trigger word for that reason.

**Ships empty, on purpose.** A fictional sweep entry would become your first `last_run_ts` and open the first window at its date. With no sweep-bearing entry there is no baseline: the first sync reads the trailing 7 days (the recorder sweep's window) and says `Baseline: none (first sync)` in its entry.

Integrity rules, checked after every append: newest-first holds; code fences balance and no `## [` header sits inside a fence; the count of `^## \[YYYY-MM-DD` headers goes up by one (less the entries a rotation in the same run moved out).

---
