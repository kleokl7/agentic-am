---
last_lint: never
---

# Vault hygiene

`lint vault` output. **Replaced each run** (not appended) — the mechanical half comes from `python3 .scripts/lint.py` (deterministic: every check emits `0 offenders` or an offender list), the judgment-only checks are added on top. Full check list + output contract → `System/Schemas.md` "Lint vault". Monday/Friday reports embed a **decisions-only digest** of this file (≤5 offender lines that need your decision, quoted verbatim) + a link back here.

**Write it, don't just print it.** The lint script prints to stdout; the run that "ran lint" must redirect or assemble its output into this file, or the run's `Writes:` claim is false (§11 write-claim check).

<!-- Runs empty until the first `lint vault` (or first report, which lints silently). -->
