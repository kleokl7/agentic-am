#!/usr/bin/env python3
"""Regression tests for .scripts/rotate.py (Log rotation into the monthly archive)."""

from __future__ import annotations

import contextlib
import datetime
import io
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import rotate  # noqa: E402

HEADER_RE = re.compile(r"^## \[(\d{4}-\d{2}-\d{2}(?: \d{2}:\d{2})?)", re.M)


def entry(stamp: str, text: str) -> str:
    return f"## [{stamp}] ad-hoc — {text}\n- Writes: none\n\n---\n"


class RotateTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.vault = self.tmp.name
        os.makedirs(os.path.join(self.vault, "System"))
        self._vault, rotate.VAULT = rotate.VAULT, self.vault

    def tearDown(self) -> None:
        rotate.VAULT = self._vault
        self.tmp.cleanup()

    def run_rotation(self) -> None:
        live, pat, arch, days = rotate.SURFACES[0]
        with contextlib.redirect_stdout(io.StringIO()):
            rotate.rotate(live, pat, arch, days)

    def test_second_rotation_keeps_the_archive_newest_first(self) -> None:
        # A rotation that appends its batch below the older one leaves the archive
        # reading old → new → old.
        today = datetime.date.today().isoformat()
        arch_dir = os.path.join(self.vault, "Archive", "Log archive")
        os.makedirs(arch_dir)
        with open(os.path.join(arch_dir, "2026-01.md"), "w", encoding="utf-8") as f:
            f.write("# System/Log.md archive — 2026-01\n\n> Rotated out.\n\n"
                    + entry("2026-01-05 10:00", "older") + entry("2026-01-03 09:00", "oldest"))
        with open(os.path.join(self.vault, "System", "Log.md"), "w", encoding="utf-8") as f:
            f.write("# Log\n\nPreamble.\n\n---\n"
                    + entry(f"{today} 08:00", "kept")
                    + entry("2026-01-20 12:00", "newer")
                    + entry("2026-01-10 11:00", "new"))

        self.run_rotation()

        archive = Path(arch_dir, "2026-01.md").read_text(encoding="utf-8")
        self.assertEqual(HEADER_RE.findall(archive),
                         ["2026-01-20 12:00", "2026-01-10 11:00", "2026-01-05 10:00", "2026-01-03 09:00"])
        self.assertTrue(archive.startswith("# System/Log.md archive — 2026-01\n"))
        self.assertEqual(archive.count("# System/Log.md archive"), 1)
        live = Path(self.vault, "System", "Log.md").read_text(encoding="utf-8")
        self.assertEqual(HEADER_RE.findall(live), [f"{today} 08:00"])
        self.assertTrue(live.startswith("# Log\n\nPreamble.\n"))

    def write(self, rel: str, text: str) -> None:
        path = Path(self.vault, rel)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def read(self, rel: str) -> str:
        return Path(self.vault, rel).read_text(encoding="utf-8")

    def test_an_out_of_order_archive_comes_out_newest_first_with_every_entry_whole(self) -> None:
        # An archive that reads old → new (an older rotate.py wrote that) is re-sorted on merge.
        head = "# System/Log.md archive — 2026-01\n\n> Rotated out.\n\n"
        old = [entry("2026-01-03 09:00", "oldest"), entry("2026-01-05 10:00", "older")]
        new = entry("2026-01-10 11:00", "new")
        self.write("Archive/Log archive/2026-01.md", head + "".join(old))
        self.write("System/Log.md", "# Log\n\n---\n" + new)

        self.run_rotation()

        self.assertEqual(self.read("Archive/Log archive/2026-01.md"), head + new + old[1] + old[0])

    def test_a_rerun_after_a_crash_between_the_two_writes_adds_no_duplicate(self) -> None:
        # The archive is written before the Log is cut, so a run that stops in between
        # moves the same batch again on the next run.
        head = "# System/Log.md archive — 2026-01\n\n> Rotated out.\n\n"
        moved = entry("2026-01-10 11:00", "moved once already")
        self.write("Archive/Log archive/2026-01.md", head + moved + entry("2026-01-05 10:00", "older"))
        self.write("System/Log.md", "# Log\n\n---\n" + moved)

        self.run_rotation()

        archive = self.read("Archive/Log archive/2026-01.md")
        self.assertEqual(archive.count("moved once already"), 1)
        self.assertEqual(HEADER_RE.findall(self.read("System/Log.md")), [])

    def test_a_failed_write_leaves_the_archive_and_the_log_whole(self) -> None:
        # The archive must never be truncated before its new text exists.
        archive_text = "# System/Log.md archive — 2026-01\n\n> Rotated out.\n\n" + entry("2026-01-05 10:00", "older")
        log_text = "# Log\n\n---\n" + entry("2026-01-10 11:00", "new")
        self.write("Archive/Log archive/2026-01.md", archive_text)
        self.write("System/Log.md", log_text)

        def broken(blocks):
            raise OSError("disk full")

        saved, rotate.newest_first = rotate.newest_first, broken
        try:
            with self.assertRaises(OSError):
                self.run_rotation()
        finally:
            rotate.newest_first = saved
        self.assertEqual(self.read("Archive/Log archive/2026-01.md"), archive_text)
        self.assertEqual(self.read("System/Log.md"), log_text)

    def test_a_missing_log_is_skipped_not_a_crash(self) -> None:
        with contextlib.redirect_stdout(io.StringIO()) as out:
            live, pat, arch, days = rotate.SURFACES[0]
            rotate.rotate(live, pat, arch, days)
        self.assertIn("not found", out.getvalue())

    def test_dry_run_writes_nothing(self) -> None:
        log = "# Log\n\n---\n" + entry("2026-01-10 11:00", "old")
        self.write("System/Log.md", log)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(rotate.main(["--dry-run"]), 0)
        self.assertEqual(self.read("System/Log.md"), log)
        self.assertFalse(Path(self.vault, "Archive").exists())
        rotate.DRY = False

    def test_first_rotation_writes_a_header_and_newest_first_entries(self) -> None:
        with open(os.path.join(self.vault, "System", "Log.md"), "w", encoding="utf-8") as f:
            f.write("# Log\n\n---\n" + entry("2026-02-09 12:00", "b") + entry("2026-02-02 11:00", "a"))

        self.run_rotation()

        archive = Path(self.vault, "Archive", "Log archive", "2026-02.md").read_text(encoding="utf-8")
        self.assertTrue(archive.startswith("# System/Log.md archive — 2026-02\n"))
        self.assertEqual(HEADER_RE.findall(archive), ["2026-02-09 12:00", "2026-02-02 11:00"])


if __name__ == "__main__":
    unittest.main()
