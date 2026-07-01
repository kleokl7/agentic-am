# Log

Run-log. Each report/processing run appends one entry (newest at top). `last_run_ts` = the top entry's timestamp; it defines the next run's delta window. Never hand-authored. Each entry carries: the pre-report manifest, the disposition ledger, and the end-of-run `task-snapshot:` (CLAUDE.md §3 / `System/Templates.md` "Pre-report manifest").

<!-- Run entries append above this line, newest first. This file starts empty. -->
