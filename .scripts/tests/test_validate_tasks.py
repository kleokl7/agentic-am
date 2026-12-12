#!/usr/bin/env python3
"""Regression tests for .scripts/validate_tasks.py.

Run: python3 -m unittest discover -s .scripts/tests -v
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


VAULT = Path(__file__).resolve().parents[2]
SCRIPT = VAULT / ".scripts" / "validate_tasks.py"


def run_validator(markdown: str, *, strict: bool = False) -> tuple[subprocess.CompletedProcess[str], dict]:
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "Tasks.md"
        path.write_text(markdown, encoding="utf-8")
        command = [
            sys.executable,
            str(SCRIPT),
            "--file",
            str(path),
            "--date",
            "2026-08-25",
            "--json",
        ]
        if strict:
            command.append("--strict-warnings")
        completed = subprocess.run(command, capture_output=True, text=True, check=False)
        payload = json.loads(completed.stdout)
        return completed, payload


class ValidateTasksTests(unittest.TestCase):
    def test_brief_callout_above_first_client_is_ignored(self) -> None:
        completed, payload = run_validator(
            """> [!brief] Brief — 2026-08-25 09:00 · 1 of 1 quiet
> **A quiet day.** Nothing tripped.
> **Do this first:** nothing.
> 💡 **[[Acme Protocol]] · idea** — an observation → the move. *(#1)*
> *Checked 1 of 1 clients, 10 of 10 conditions. 0 unverifiable. Ledger: 1 offered.*

## [Agency internal]

### Today

- [ ] Open item 🔼 📅 2026-08-25
    - Since Aug 24 — Assigned. Source: fixture
"""
        )
        self.assertEqual(completed.returncode, 0)
        self.assertEqual(payload["errors"], [])
        self.assertEqual(payload["warnings"], [])
        self.assertEqual(payload["task_count"], 1)

    def test_brief_heading_is_not_a_client(self) -> None:
        completed, payload = run_validator(
            """## Brief
> [!brief] 2026-08-25 09:00 · 1 of 1 quiet
> **A quiet day.** Nothing tripped.
> *Checked 1 of 1 clients, 10 of 10 conditions. 0 unverifiable. Ledger: 0 offered.*

## [Agency internal]

### Today

- [ ] Open item 🔼 📅 2026-08-25
    - Since Aug 24 — Assigned. Source: fixture
"""
        )
        self.assertEqual(completed.returncode, 0)
        self.assertEqual(payload["errors"], [])
        self.assertEqual(payload["warnings"], [])
        self.assertEqual(payload["task_count"], 1)

    def test_standup_block_is_not_a_bucket(self) -> None:
        completed, payload = run_validator(
            """## Acme Protocol

*Two sentences of context. → `Acme Protocol/Deliverables/Deliverables.md`*

### Standup
**Today · Tue, Aug 25**
- Social · Daily post: [Card](https://your-calendar-board.example/p/p1/a/c1) · copy ready, design needed
- Social · 10–15 replies

**In progress**
- Strategy · GTM strategy doc: Riley shares it Thu, Aug 27

**Done**
- ✅ Social · LinkedIn posts: done Mon, Aug 24

### Today

- [ ] Send the spec 🔼 📅 2026-08-25
    - Since Aug 24 — Assigned. Source: fixture
"""
        )
        self.assertEqual(completed.returncode, 0)
        self.assertEqual(payload["errors"], [])
        self.assertEqual(payload["warnings"], [])
        self.assertEqual(payload["task_count"], 1)

    def test_checkbox_inside_standup_is_an_error(self) -> None:
        completed, payload = run_validator(
            """## Acme Protocol

### Standup
- [ ] Social · Daily post

### Today

- [ ] Send the spec 🔼 📅 2026-08-25
    - Since Aug 24 — Assigned. Source: fixture
"""
        )
        codes = {finding["code"] for finding in payload["errors"]}
        self.assertEqual(completed.returncode, 1)
        self.assertIn("STANDUP_CHECKBOX", codes)
        self.assertEqual(payload["task_count"], 1)

    def test_any_checkbox_marker_inside_standup_is_an_error(self) -> None:
        # Obsidian Tasks reads `* [ ]`, `+ [ ]` and `1. [ ]` as tasks too, not only `- [ ]`.
        completed, payload = run_validator(
            """## Acme Protocol

### Standup
* [ ] Social · Daily post
+ [ ] Social · replies
1. [ ] Strategy · GTM doc
- [x](https://your-calendar-board.example/p/p1/a/c1) a one-letter link is not a checkbox

### Today

- [ ] Send the spec 🔼 📅 2026-08-25
    - Since Aug 24 — Assigned. Source: fixture
"""
        )
        codes = [finding["code"] for finding in payload["errors"]]
        self.assertEqual(completed.returncode, 1)
        self.assertEqual(codes.count("STANDUP_CHECKBOX"), 3)

    def test_empty_marker_after_a_standup_belongs_to_the_section(self) -> None:
        # A client with a Done-only standup and no open task carries `No outstanding
        # tasks.` below the block; the block must not swallow it.
        completed, payload = run_validator(
            """## Acme Protocol

### Standup
**Done**
- ✅ Social · LinkedIn posts: done Mon, Aug 24

No outstanding tasks.
"""
        )
        self.assertEqual(completed.returncode, 0)
        self.assertEqual(payload["errors"], [])
        self.assertEqual(payload["warnings"], [])

    def test_standup_below_a_bucket_is_warned(self) -> None:
        # Templates "The Standup": the block sits above the first bucket.
        completed, payload = run_validator(
            """## Acme Protocol

### Today

- [ ] Send the spec 🔼 📅 2026-08-25
    - Since Aug 24 — Assigned. Source: fixture

### Standup
**Today · Tue, Aug 25**
- Social · Daily post
"""
        )
        codes = [finding["code"] for finding in payload["warnings"]]
        self.assertEqual(completed.returncode, 0)
        self.assertEqual(codes, ["STANDUP_PLACEMENT"])

    def test_valid_board_with_all_canonical_states(self) -> None:
        completed, payload = run_validator(
            """## [Agency internal]

### Today

- [ ] Open item 🔼 📅 2026-08-25
    - Since Aug 24 — Assigned. Source: fixture
- [/] Active item 🔺 📅 2026-08-25
    - **Work is underway.** Source: test
    - Since Aug 24 — Assigned. Source: fixture

### Waiting

- [>] Waiting item #waiting 🔼 📅 2026-08-25
    - **Owner: [[Morgan]].** Waiting on the final response. Source: test
    - Since Aug 24 — Assigned. Source: fixture
- [x] Finished item 🔽 📅 2026-08-25 ✅ 2026-08-25
    - **Confirmed delivered.** Source: test
"""
        )
        self.assertEqual(completed.returncode, 0)
        self.assertEqual(payload["errors"], [])
        self.assertEqual(payload["warnings"], [])
        self.assertEqual(payload["task_count"], 4)

    def test_waiting_and_bucket_violations_are_warnings(self) -> None:
        completed, payload = run_validator(
            """## [Agency internal]

### Backlog

- [>] Waiting item 🔼 📅 2026-08-25
    - General context only.
"""
        )
        codes = {finding["code"] for finding in payload["warnings"]}
        self.assertEqual(completed.returncode, 0)
        self.assertIn("WAITING_TAG_MISSING", codes)
        self.assertIn("BLOCKER_NOTE_MISSING", codes)
        self.assertIn("BUCKET_MISMATCH", codes)

    def test_deliverable_tracker_must_be_open_state(self) -> None:
        completed, payload = run_validator(
            """## Nova

### Backlog

- [>] BD dashboard #deliverable #waiting
    - **Owner: [[Riley]].** Waiting on the client's evaluation. Source: test
- [ ] SEO workstream #deliverable
    - **Owner: [[Morgan]].** Client ETA: 2026-08-31. Source: test
"""
        )
        codes = [finding["code"] for finding in payload["warnings"]]
        self.assertEqual(completed.returncode, 0)
        self.assertEqual(codes.count("DELIVERABLE_STATE"), 1)
        self.assertNotIn("BUCKET_MISMATCH", codes)

    def test_every_finding_counts_against_a_catalogued_check(self) -> None:
        # A check missing from CHECKS makes a board with that one finding show one
        # passed check too few.
        sys.path.insert(0, str(SCRIPT.parent))
        import validate_tasks  # noqa: E402

        completed, payload = run_validator(
            """## Nova

### Backlog

- [/] BD dashboard #deliverable 🔼
    - **Owner: [[Riley]].** Building the first view. Review: 2026-08-31.
    - Since Aug 24 — Assigned. Source: fixture
"""
        )
        checks = {finding["check"] for finding in payload["warnings"] + payload["errors"]}
        self.assertEqual(completed.returncode, 0)
        self.assertEqual([f["code"] for f in payload["warnings"]], ["DELIVERABLE_STATE"])
        self.assertLessEqual(checks, set(validate_tasks.CHECKS))
        self.assertEqual(payload["passed"], len(validate_tasks.CHECKS) - 1)

    def test_every_check_the_source_reports_is_catalogued(self) -> None:
        # The runtime test above covers one code; this reads every
        # `self.add(severity, check, ...)` call in the validator's source.
        sys.path.insert(0, str(SCRIPT.parent))
        import validate_tasks  # noqa: E402

        source = SCRIPT.read_text(encoding="utf-8")
        used = set(re.findall(r'"(?:warning|error)",\s*"([a-z_]+)"', source))
        self.assertGreaterEqual(len(used), 10)
        self.assertEqual(sorted(used - set(validate_tasks.CHECKS)), [])

    def test_structural_errors_exit_non_zero(self) -> None:
        completed, payload = run_validator(
            """## [Agency internal]

### Someday

- [?] Broken task 📅 2026-99-99
"""
        )
        codes = {finding["code"] for finding in payload["errors"]}
        self.assertEqual(completed.returncode, 1)
        self.assertIn("UNKNOWN_BUCKET", codes)
        self.assertIn("TASK_WITHOUT_BUCKET", codes)
        self.assertIn("UNKNOWN_STATUS", codes)
        self.assertIn("INVALID_DATE", codes)

    def test_duplicate_open_tasks_are_warned(self) -> None:
        completed, payload = run_validator(
            """## [Agency internal]

### Today

- [ ] Send the invoice 🔼 📅 2026-08-25
- [ ] Send the invoice 🔽 📅 2026-08-25
"""
        )
        codes = {finding["code"] for finding in payload["warnings"]}
        self.assertEqual(completed.returncode, 0)
        self.assertIn("DUPLICATE_OPEN_TASK", codes)

    def test_joined_context_note_is_warned(self) -> None:
        completed, payload = run_validator(
            """## [Agency internal]

### Today

- [ ] Check the file 📅 2026-08-25
    - First note.    - Second note was accidentally joined.
"""
        )
        codes = {finding["code"] for finding in payload["warnings"]}
        self.assertEqual(completed.returncode, 0)
        self.assertIn("JOINED_CONTEXT_BULLET", codes)

    def test_completed_recurrence_requires_one_open_successor(self) -> None:
        completed, payload = run_validator(
            """## [Agency internal]

### Today

- [x] Check email 🔁 every weekday 📅 2026-08-25 ✅ 2026-08-25
"""
        )
        codes = {finding["code"] for finding in payload["warnings"]}
        self.assertEqual(completed.returncode, 0)
        self.assertIn("NEXT_OCCURRENCE_MISSING", codes)

    def test_strict_warnings_exit_non_zero(self) -> None:
        completed, payload = run_validator(
            """## [Agency internal]

### Backlog

- [>] Waiting item #waiting
    - Owner: [[Morgan]]. Waiting on input.
""",
            strict=True,
        )
        self.assertEqual(completed.returncode, 1)
        self.assertTrue(payload["warnings"])

    def test_validator_never_rewrites_input(self) -> None:
        markdown = """## [Agency internal]

### Today

- [ ] Preserve this exact task 📅 2026-08-25
"""
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "Tasks.md"
            path.write_text(markdown, encoding="utf-8")
            completed = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    "--file",
                    str(path),
                    "--date",
                    "2026-08-25",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(completed.returncode, 0)
            self.assertEqual(path.read_text(encoding="utf-8"), markdown)

    def test_context_contract_accepts_the_canonical_two_bullet_shape(self) -> None:
        _, payload = run_validator(
            """## [Agency internal]

### Today

- [ ] Ship the thing 🔼 📅 2026-08-25
    - **Blocker cleared Aug 24 — it is yours now.** The repo still 404s. Source: GitHub API, Aug 25
    - Since Aug 1 — [[Dana]] asked for it on the Creative call. Source: [[Weekly creative sync, Aug 1]]
- [ ] Run the daily update ⏫ 🔁 every weekday 📅 2026-08-25
"""
        )
        codes = {finding["code"] for finding in payload["warnings"]}
        self.assertNotIn("CONTEXT_TOO_LONG", codes)
        self.assertNotIn("CONTEXT_BULLET_COUNT", codes)
        self.assertNotIn("BOLD_PLACEMENT", codes)

    def test_context_contract_flags_length_count_and_bold_placement(self) -> None:
        long_tail = "x" * 220
        _, payload = run_validator(
            f"""## [Agency internal]

### Today

- [ ] Overgrown item 🔼 📅 2026-08-25
    - **State bullet.** {long_tail}
    - 2026-08-25 — **the bold opens too late here.** Source: Slack, Aug 25
    - Since Aug 1 — the origin bullet, which makes this the third. Source: Slack, Aug 1
"""
        )
        codes = [finding["code"] for finding in payload["warnings"]]
        self.assertIn("CONTEXT_TOO_LONG", codes)
        self.assertIn("CONTEXT_BULLET_COUNT", codes)
        self.assertIn("BOLD_PLACEMENT", codes)
        self.assertEqual(payload["errors"], [])

    def test_origin_bullet_is_exempt_from_the_bold_rules(self) -> None:
        _, payload = run_validator(
            """## [Agency internal]

### Today

- [ ] Ship the thing 🔼 📅 2026-08-25
    - **State first, bold opening.** Source: Slack, Aug 25
    - Since Aug 1 — deliberately quiet, no bold at all. Source: Slack, Aug 1
"""
        )
        codes = {finding["code"] for finding in payload["warnings"]}
        self.assertNotIn("BOLD_PLACEMENT", codes)

    def test_backtick_bullets_are_exempt_from_the_context_contract(self) -> None:
        _, payload = run_validator(
            """## [Agency internal]

### Today

- [ ] Ship the thing 🔼 📅 2026-08-25
    - **State bullet.** Source: Slack, Aug 25
    - Since Aug 1 — the origin. Source: Slack, Aug 1
    - `Moved to 2026-08-26`
    - `this is mine and it can run as long as I like, well past two hundred characters, because a backtick bullet is the input channel and the contract never counted it`
"""
        )
        codes = {finding["code"] for finding in payload["warnings"]}
        self.assertNotIn("CONTEXT_TOO_LONG", codes)
        self.assertNotIn("CONTEXT_BULLET_COUNT", codes)

    def test_recurring_task_with_no_context_is_clean(self) -> None:
        _, payload = run_validator(
            """## [Agency internal]

### Today

- [ ] Run the daily Netwatch update ⏫ 🔁 every weekday 📅 2026-08-25
"""
        )
        codes = {finding["code"] for finding in payload["warnings"]}
        self.assertNotIn("BOLD_PLACEMENT", codes)
        self.assertEqual(payload["errors"], [])

    def test_open_task_without_a_priority_is_warned(self) -> None:
        # Every open task carries one priority level. A done task is exempt.
        _, payload = run_validator(
            """## [Agency internal]

### Today

- [ ] Answer Morgan on the seat count 📅 2026-08-25
- [ ] Send the plan to Riley 🔼 📅 2026-08-25
- [x] Old item 📅 2026-08-25 ✅ 2026-08-25
"""
        )
        missing = [f for f in payload["warnings"] if f["code"] == "PRIORITY_MISSING"]
        self.assertEqual(len(missing), 1)
        self.assertEqual(missing[0]["check"], "priority")

    def test_title_over_the_cap_is_warned(self) -> None:
        long_title = "Answer Dana on the navigation proposal " + "with every label and tab " * 3
        _, payload = run_validator(
            f"""## Acme Protocol

### Today

- [ ] {long_title.strip()} #waiting 🔼 📅 2026-08-25
    - **Waiting on [[Riley]].** Source: test
- [ ] Short title 🔼 📅 2026-08-25
"""
        )
        codes = [f["code"] for f in payload["warnings"]]
        self.assertEqual(codes.count("TITLE_TOO_LONG"), 1)


if __name__ == "__main__":
    unittest.main()
