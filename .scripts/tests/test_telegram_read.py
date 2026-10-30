#!/usr/bin/env python3
"""Regression tests for .scripts/telegram_read.py (no Telethon or network needed)."""

from __future__ import annotations

import contextlib
import io
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import telegram_read  # noqa: E402

SURFACES = """# Surfaces

## Telegram chats — OPTIONAL

| Client | Chat | chat_id | Read | Note |
|---|---|---|---|---|
{rows}

## Next section

| Nova | Outside | `-1001` | every sync | not in the Telegram table |
"""


class RegistryTests(unittest.TestCase):
    def test_placeholder_ids_are_skipped_and_real_ids_read(self) -> None:
        text = SURFACES.format(rows="\n".join([
            "| [Client] | [Client] <> [Your Agency] | `-100XXXXXXXXXX` | every sync | placeholder |",
            "| Acme Protocol | Acme <> Agency | `-2002` | every sync | |",
            "| — | Old chat | `-3003` | skip | outside the book |",
        ]))
        rows = telegram_read.load_registry(text)
        self.assertEqual([(r["client"], r["chat_id"], r["read"]) for r in rows],
                         [("Acme Protocol", -2002, "every sync"), ("—", -3003, "skip")])

    def test_a_missing_section_is_none_not_empty(self) -> None:
        self.assertIsNone(telegram_read.load_registry("# Surfaces\n\n## Slack tool rule\n"))

    def test_env_file_values_are_unquoted(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, ".env").write_text('# comment\nexport TELEGRAM_API_ID=12345\nTELEGRAM_API_HASH="abc"\n',
                                         encoding="utf-8")
            self.assertEqual(telegram_read.read_env(Path(tmp, ".env")),
                             {"TELEGRAM_API_ID": "12345", "TELEGRAM_API_HASH": "abc"})


class NotConfiguredTests(unittest.TestCase):
    def run_main(self, surfaces_text: str | None, session_dir: str = "") -> tuple[int, str]:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp, "Surfaces.md")
            if surfaces_text is not None:
                path.write_text(surfaces_text, encoding="utf-8")
            saved = telegram_read.SURFACES, telegram_read.SESSION_DIR
            telegram_read.SURFACES, telegram_read.SESSION_DIR = path, session_dir
            try:
                with contextlib.redirect_stdout(io.StringIO()) as out:
                    code = telegram_read.main(["--days", "1", "--out", os.path.join(tmp, "out")])
            finally:
                telegram_read.SURFACES, telegram_read.SESSION_DIR = saved
        return code, out.getvalue()

    def test_the_shipped_placeholder_table_exits_4_cleanly(self) -> None:
        code, out = self.run_main(SURFACES.format(
            rows="| [Client] | [Client] <> [Your Agency] | `-100XXXXXXXXXX` | every sync | placeholder |"))
        self.assertEqual(code, 4)
        self.assertIn("NOT CONFIGURED", out)

    def test_real_rows_without_a_session_folder_exit_4(self) -> None:
        code, out = self.run_main(SURFACES.format(rows="| Acme Protocol | Acme | `-2002` | every sync | |"))
        self.assertEqual(code, 4)
        self.assertIn("TELEGRAM_SESSION_DIR", out)

    def test_no_registry_section_exits_3(self) -> None:
        code, out = self.run_main("# Surfaces\n")
        self.assertEqual(code, 3)
        self.assertIn("REGISTRY MISSING", out)


if __name__ == "__main__":
    unittest.main()
