# Schemas

## Task format + tags

[[System/Task rules]] defines board syntax, ownership, priorities, labels, task identities, event types and evidence. [[System/Templates]] defines client and entity records. [[System/Reporting]] defines report shapes.

## Ownership

Check the original speaker, actual request and your account role. Distinguish your action from someone else's promise. Give each question a stable record even if one action addresses multiple questions. Review unconfirmed assignments against the transcript or ask the owner.

## Tasks.md validator

Run `python3 .scripts/validate_tasks.py --strict-warnings --date YYYY-MM-DD` after each edit. Fix structural issues and reconcile warnings. Then run `python3 .scripts/workflow.py audit --date YYYY-MM-DD` to compare the board with task identities, evidence, dates, history and the last commit. Missing history or an unexplained disappearance blocks a clean run.

## Lint vault

Use `python3 .scripts/lint.py --date YYYY-MM-DD` for a read-only report. Use `--output PATH` for a private draft, complete the judgment checks and apply through the writer. The legacy `--write` option replaces the hygiene file directly. Review each finding, including overdue work, unresolved deliveries, active owners, unprocessed captures, client coverage and the match between run claims and commits. A zero exit code means the report ran. Check the offender list separately.

## Schema evolution

When a rule changes, update the single owning module, examples, checks and tests together. Record the reason and migration in the Log. Test with `python3 -m unittest discover -s .scripts/tests`. Give a trial an owner and a review date.
