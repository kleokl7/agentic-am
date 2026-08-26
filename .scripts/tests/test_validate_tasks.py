#!/usr/bin/env python3
"""Regression tests for .scripts/validate_tasks.py.

Run: python3 -m unittest discover -s .scripts/tests -v
"""

from __future__ import annotations

import json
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
    def test_valid_board_with_all_canonical_states(self) -> None:
        completed, payload = run_validator(
            """## [Agency internal]

### Today

- [ ] Open item 🔼 📅 2026-08-25
- [/] Active item 🔺 📅 2026-08-25
    - **Work is underway.** Source: test
- [>] Waiting item #waiting 🔼 📅 2026-08-25
    - **Owner: [[Sam]].** Waiting on the final response. Source: test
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
    - Owner: [[Sam]]. Waiting on input.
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


if __name__ == "__main__":
    unittest.main()
