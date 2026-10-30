last_lint: never

# Vault hygiene

`lint vault` output, **replaced each run** (never appended). The mechanical half is `python3 .scripts/lint.py` (every check prints `0 offenders.` or its offender list under a `## <check>` heading); the judgment-only checks are added on top. Check list + output contract → `System/Schemas.md` "Lint vault". The sync lints silently in pre-flight; the weekly digest quotes ≤ 5 offender lines that need your decision, with a link back here.

**Write it, don't just print it.** The run that "ran lint" writes its output into this file, or the run's `Writes:` claim is false (`System/CLAUDE.md` §11 write-claim check).

<!-- Empty until the first `lint vault` or the first sync. -->
