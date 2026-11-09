last_lint: never

# Vault hygiene

`lint vault` output, **replaced each run** (never appended). The mechanical half is `python3 .scripts/lint.py --write`: the script replaces this file itself, under a `last_lint:` line, and prints one summary line (`lint: N checks · N clean · N with offenders`). Every check sits under a `## <check>` heading with `0 offenders.` or its offender list; the judgment-only checks are appended under `## Judgment checks`. Check list + output contract → `System/Schemas.md` "Lint vault". The sync lints silently after the Brief and the standup are written (`System/Templates.md` "Sync run order", step 9b); the weekly digest quotes ≤ 5 offender lines that need your decision, with a link back here.

**The script writes it; the Log quotes it.** A run that "ran lint" used `--write`, names this file in its `Writes:` list and quotes the script's summary line in its Log entry. A typed "lint ✓" with this file unchanged is a soft assertion (`System/CLAUDE.md` §11 write-claim check).

<!-- Empty until the first `lint vault` or the first sync. -->
