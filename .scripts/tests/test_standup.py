#!/usr/bin/env python3
"""Regression tests for .scripts/standup.py."""

from __future__ import annotations

import http.server
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path


VAULT = Path(__file__).resolve().parents[2]
SCRIPT = VAULT / ".scripts" / "standup.py"
DATE = "2026-10-07"


def card(cid: str, date: str, ctype: str, title: str, *, position: int = 0,
         status: dict | None = None, body: str = "") -> dict:
    meta = {} if status is None else {"status": status}
    return {"id": cid, "projectId": "p1", "date": date, "type": ctype, "title": title,
            "body": body, "thumb": None, "position": position, "meta": meta}


BOARD = {
    "projects": [
        {"id": "p1", "name": "Acme Protocol", "archived": False, "activations": [
            card("c2", DATE, "post", "Second post", position=2, status={"copy": "ready", "design": "open"}),
            card("c1", DATE, "post", "First post", position=1, status={"copy": "progress"},
                 body="Draft: https://typefully.com/t/abc. Doc https://docs.google.com/document/d/x/edit,"),
            card("c3", DATE, "growth", "SEO: Staking insurance", status={"status": "progress"}),
            card("c4", DATE, "strategy", "Spec to the CTO"),
            card("c5", "2026-10-08", "post", "Tomorrow's post"),
            card("c6", "2026-11-30", "post", "Far away"),
            card("c7", "2026-09-30", "growth", "Last week's spec", status={"status": "ready"}),
        ]},
        {"id": "p9", "name": "Unregistered", "archived": False, "activations": [
            card("c9", DATE, "post", "Not ours"),
        ]},
    ],
    "revision": 1,
}


def surfaces(board_url: str, rows: list[str], token_file: str) -> str:
    return "\n".join([
        "# Surfaces",
        "",
        "## Standup sources — content calendar + pipelines",
        "",
        f"- Board: `{board_url}` · token: `BOARD_API_TOKEN` in `{token_file}` · card link: `<board>/p/<project_id>/a/<card_id>`",
        "",
        "| Vault client | Source | Kind | Id or state file |",
        "|---|---|---|---|",
        *rows,
        "",
        "## Next section",
        "",
        "| Acme Protocol | Outside | calendar | p9 |",
        "",
    ])


class _Board(http.server.BaseHTTPRequestHandler):
    seen: list[tuple[str, str | None]] = []

    def do_GET(self) -> None:
        type(self).seen.append((self.path, self.headers.get("Authorization")))
        body = json.dumps(BOARD).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args) -> None:
        pass


class _Truncated(http.server.BaseHTTPRequestHandler):
    """Promises more bytes than it sends, so the client read ends short."""

    def do_GET(self) -> None:
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", "5000")
        self.end_headers()
        self.wfile.write(b'{"projects": [')

    def log_message(self, *args) -> None:
        pass


class _Redirect(http.server.BaseHTTPRequestHandler):
    target = ""

    def do_GET(self) -> None:
        self.send_response(302)
        self.send_header("Location", type(self).target)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, *args) -> None:
        pass


class _Unauthorized(http.server.BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        body = b'{"error": "unauthorized"}'
        self.send_response(401)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args) -> None:
        pass


def serve(handler: type) -> http.server.HTTPServer:
    server = http.server.HTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


class StandupTests(unittest.TestCase):
    def run_script(self, rows: list[str], *, board: object = BOARD, board_file: bool = True,
                   files: dict[str, str] | None = None, env: dict[str, str] | None = None,
                   board_url: str = "https://board.test",
                   token_file: str = "/nonexistent/.env.local") -> tuple[subprocess.CompletedProcess[str], dict | None]:
        with tempfile.TemporaryDirectory() as tmp:
            for name, content in (files or {}).items():
                (Path(tmp) / name).write_text(content, encoding="utf-8")
            registry = Path(tmp) / "Surfaces.md"
            registry.write_text(surfaces(board_url, rows, token_file).replace("{tmp}", tmp), encoding="utf-8")
            command = [sys.executable, str(SCRIPT), "--surfaces", str(registry), "--date", DATE]
            if board_file:
                path = Path(tmp) / "board.json"
                path.write_text(board if isinstance(board, str) else json.dumps(board), encoding="utf-8")
                command += ["--board-file", str(path)]
            run_env = {k: v for k, v in os.environ.items() if k != "BOARD_API_TOKEN"}
            run_env.update({"NO_PROXY": "127.0.0.1,localhost", "no_proxy": "127.0.0.1,localhost"})
            run_env.update(env or {})
            completed = subprocess.run(command, capture_output=True, text=True, env=run_env, check=False)
        payload = json.loads(completed.stdout) if completed.stdout.strip() else None
        return completed, payload

    def test_lists_the_dates_cards_for_registered_projects_only(self) -> None:
        completed, payload = self.run_script(["| Acme Protocol | Acme Protocol | calendar | p1 |"])
        self.assertEqual(completed.returncode, 0, completed.stderr)
        cards = {c["id"]: c for c in payload["clients"]["Acme Protocol"]["cards"]}
        self.assertEqual(list(cards), ["c3", "c4", "c1", "c2"])
        self.assertEqual(cards["c1"]["link"], "https://board.test/p/p1/a/c1")
        self.assertEqual((cards["c1"]["label"], cards["c1"]["status"]), ("Social", "copy in progress"))
        self.assertEqual(cards["c1"]["body_links"],
                         ["https://typefully.com/t/abc", "https://docs.google.com/document/d/x/edit"])
        self.assertEqual(cards["c2"]["status"], "copy ready, design needed")
        self.assertEqual((cards["c3"]["label"], cards["c3"]["status"]), ("SEO", "in progress"))
        self.assertEqual((cards["c4"]["label"], cards["c4"]["status"]), ("Strategy", ""))
        self.assertNotIn("c9", json.dumps(payload))
        self.assertEqual(payload["weekday"], "Wed")
        self.assertEqual(payload["problems"], [])

    def test_nearby_cards_carry_their_date_so_in_progress_items_can_link_them(self) -> None:
        completed, payload = self.run_script(["| Acme Protocol | Acme Protocol | calendar | p1 |"])
        self.assertEqual(completed.returncode, 0, completed.stderr)
        nearby = payload["clients"]["Acme Protocol"]["nearby"]
        self.assertEqual([(c["id"], c["date"]) for c in nearby], [("c7", "2026-09-30"), ("c5", "2026-10-08")])
        self.assertEqual(nearby[1]["link"], "https://board.test/p/p1/a/c5")
        self.assertEqual(nearby[0]["status"], "ready")

    def test_newsroom_link_only_when_its_stamp_is_the_date(self) -> None:
        files = {
            "today.json": json.dumps({"stamp": "2026-10-07-0704", "link": "https://news.test/n/KEY/r/2026-10-07-0704"}),
            "old.json": json.dumps({"stamp": "2026-10-06-0702", "link": "https://news.test/n/KEY/r/2026-10-06-0702"}),
        }
        rows = [
            "| Acme Protocol | Acme Newsroom | newsroom | {tmp}/today.json |",
            "| Nova | Nova Pipeline | newsroom | {tmp}/old.json |",
            "| Lumen | Lumen Newsroom | newsroom | {tmp}/missing.json |",
        ]
        completed, payload = self.run_script(rows, files=files)
        self.assertEqual(completed.returncode, 0, completed.stderr)
        acme = payload["clients"]["Acme Protocol"]["newsrooms"][0]
        self.assertEqual((acme["state"], acme["link"]), ("ok", "https://news.test/n/KEY/r/2026-10-07-0704"))
        nova = payload["clients"]["Nova"]["newsrooms"][0]
        self.assertEqual((nova["state"], nova["stamp"], nova["link"]), ("stale", "2026-10-06-0702", None))
        self.assertEqual(payload["clients"]["Lumen"]["newsrooms"][0]["state"], "missing")

    def test_unreadable_board_exits_3_and_still_prints_the_newsrooms(self) -> None:
        files = {"today.json": json.dumps({"stamp": "2026-10-07-0704", "link": "https://news.test/r"})}
        rows = ["| Acme Protocol | Acme Protocol | calendar | p1 |", "| Acme Protocol | Acme Newsroom | newsroom | {tmp}/today.json |"]
        completed, payload = self.run_script(rows, board="not json", files=files)
        self.assertEqual(completed.returncode, 3)
        self.assertEqual(payload["calendar"]["state"], "failed")
        self.assertEqual(payload["clients"]["Acme Protocol"]["cards"], [])
        self.assertIsNone(payload["clients"]["Acme Protocol"]["projects"][0]["found"])
        self.assertEqual(payload["clients"]["Acme Protocol"]["newsrooms"][0]["state"], "ok")
        self.assertIn("calendar read failed", completed.stderr)

    def test_missing_token_fails_loudly(self) -> None:
        completed, payload = self.run_script(["| Acme Protocol | Acme Protocol | calendar | p1 |"], board_file=False,
                                             board_url="http://127.0.0.1:9")
        self.assertEqual(completed.returncode, 3)
        self.assertIn("BOARD_API_TOKEN", payload["calendar"]["error"])

    def test_a_failed_api_read_never_prints_the_token(self) -> None:
        completed, payload = self.run_script(["| Acme Protocol | Acme Protocol | calendar | p1 |"], board_file=False,
                                             board_url="http://127.0.0.1:9",
                                             env={"BOARD_API_TOKEN": "sekret-token-123"})
        self.assertEqual(completed.returncode, 3)
        self.assertEqual(payload["calendar"]["state"], "failed")
        self.assertNotIn("sekret-token-123", completed.stdout + completed.stderr)

    def test_reads_the_api_with_the_unquoted_token_from_the_token_file(self) -> None:
        _Board.seen = []
        server = http.server.HTTPServer(("127.0.0.1", 0), _Board)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            completed, payload = self.run_script(
                ["| Acme Protocol | Acme Protocol | calendar | p1 |"], board_file=False,
                files={"env.local": 'OTHER_API_KEY=x\nBOARD_API_TOKEN="tok-abc"\n'},
                board_url=f"http://127.0.0.1:{server.server_port}", token_file="{tmp}/env.local")
        finally:
            server.shutdown()
            server.server_close()
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(_Board.seen, [("/api/board?thumbs=link", "Bearer tok-abc")])
        self.assertEqual(len(payload["clients"]["Acme Protocol"]["cards"]), 4)
        self.assertNotIn("tok-abc", completed.stdout + completed.stderr)

    def test_a_project_missing_from_the_board_is_a_problem(self) -> None:
        completed, payload = self.run_script(["| Lumen | Gone | calendar | nope |"])
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(payload["clients"]["Lumen"]["cards"], [])
        self.assertEqual(len(payload["problems"]), 1)
        self.assertIn("Gone", payload["problems"][0])

    def test_an_archived_project_still_lists_its_cards_and_is_a_problem(self) -> None:
        board = json.loads(json.dumps(BOARD))
        board["projects"][0]["archived"] = True
        completed, payload = self.run_script(["| Acme Protocol | Acme Protocol | calendar | p1 |"], board=board)
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(len(payload["clients"]["Acme Protocol"]["cards"]), 4)
        self.assertIn("archived", payload["problems"][0])

    def test_a_short_board_answer_exits_3_with_json_and_no_traceback(self) -> None:
        server = serve(_Truncated)
        try:
            completed, payload = self.run_script(
                ["| Acme Protocol | Acme Protocol | calendar | p1 |"], board_file=False,
                board_url=f"http://127.0.0.1:{server.server_port}", env={"BOARD_API_TOKEN": "tok"})
        finally:
            server.shutdown()
            server.server_close()
        self.assertEqual(completed.returncode, 3, completed.stderr)
        self.assertEqual(payload["calendar"]["state"], "failed")
        self.assertIn("IncompleteRead", payload["calendar"]["error"])
        self.assertNotIn("board file", payload["calendar"]["error"])
        self.assertNotIn("Traceback", completed.stderr)

    def test_a_redirect_is_refused_so_the_token_never_reaches_another_origin(self) -> None:
        _Board.seen = []
        other = serve(_Board)
        _Redirect.target = f"http://localhost:{other.server_port}/api/board?thumbs=link"
        first = serve(_Redirect)
        try:
            completed, payload = self.run_script(
                ["| Acme Protocol | Acme Protocol | calendar | p1 |"], board_file=False,
                board_url=f"http://127.0.0.1:{first.server_port}", env={"BOARD_API_TOKEN": "tok-xyz"})
        finally:
            for server in (first, other):
                server.shutdown()
                server.server_close()
        self.assertEqual(completed.returncode, 3, completed.stderr)
        self.assertIn("302", payload["calendar"]["error"])
        self.assertEqual(_Board.seen, [])

    def test_the_token_is_never_sent_over_plain_http_to_another_host(self) -> None:
        completed, payload = self.run_script(["| Acme Protocol | Acme Protocol | calendar | p1 |"], board_file=False,
                                             board_url="http://board.test", env={"BOARD_API_TOKEN": "tok"})
        self.assertEqual(completed.returncode, 3)
        self.assertIn("https", payload["calendar"]["error"])

    def test_a_renamed_project_is_a_problem_and_cards_keep_the_registry_name(self) -> None:
        board = json.loads(json.dumps(BOARD))
        board["projects"][0]["name"] = "Acme Protocol (main)"
        completed, payload = self.run_script(["| Acme Protocol | Acme Protocol | calendar | p1 |"], board=board)
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(len(payload["problems"]), 1)
        self.assertIn("Acme Protocol (main)", payload["problems"][0])
        self.assertEqual({c["source"] for c in payload["clients"]["Acme Protocol"]["cards"]}, {"Acme Protocol"})
        self.assertEqual({c["source"] for c in payload["clients"]["Acme Protocol"]["nearby"]}, {"Acme Protocol"})

    def test_a_missing_broken_or_long_silent_newsroom_is_a_problem(self) -> None:
        files = {
            "broken.json": "{not json",
            "old.json": json.dumps({"stamp": "2026-10-04-0701", "link": "https://news.test/n/KEY/r/2026-10-04-0701"}),
            "yesterday.json": json.dumps({"stamp": "2026-10-06-0702", "link": "https://news.test/n/KEY/r/2026-10-06-0702"}),
        }
        rows = [
            "| Acme Protocol | Gone | newsroom | {tmp}/missing.json |",
            "| Acme Protocol | Broken | newsroom | {tmp}/broken.json |",
            "| Acme Protocol | Silent | newsroom | {tmp}/old.json |",
            "| Acme Protocol | Early | newsroom | {tmp}/yesterday.json |",
        ]
        completed, payload = self.run_script(rows, files=files)
        self.assertEqual(completed.returncode, 0, completed.stderr)
        problems = " | ".join(payload["problems"])
        for name in ("Gone", "Broken", "Silent"):
            self.assertIn(name, problems)
        self.assertNotIn("Early", problems)
        self.assertEqual(len(payload["problems"]), 3)

    def test_a_stale_newsroom_gives_its_latest_report_address(self) -> None:
        files = {"yesterday.json": json.dumps({"stamp": "2026-10-06-0702",
                                               "link": "https://news.test/n/KEY/r/2026-10-06-0702"})}
        completed, payload = self.run_script(["| Acme Protocol | Early | newsroom | {tmp}/yesterday.json |"], files=files)
        self.assertEqual(completed.returncode, 0, completed.stderr)
        news = payload["clients"]["Acme Protocol"]["newsrooms"][0]
        self.assertEqual((news["state"], news["link"], news["latest"]), ("stale", None, "https://news.test/n/KEY"))

    def test_a_registry_without_source_rows_exits_2(self) -> None:
        completed, payload = self.run_script([])
        self.assertEqual(completed.returncode, 2)
        self.assertIsNone(payload)
        self.assertIn("registry", completed.stderr)

    def test_a_refused_token_exits_3_names_the_status_and_hides_the_token(self) -> None:
        server = serve(_Unauthorized)
        try:
            completed, payload = self.run_script(
                ["| Acme Protocol | Acme Protocol | calendar | p1 |"], board_file=False,
                board_url=f"http://127.0.0.1:{server.server_port}", env={"BOARD_API_TOKEN": "sekret-401"})
        finally:
            server.shutdown()
            server.server_close()
        self.assertEqual(completed.returncode, 3, completed.stderr)
        self.assertEqual(payload["calendar"]["state"], "failed")
        self.assertIn("HTTP 401", payload["calendar"]["error"])
        self.assertNotIn("sekret-401", completed.stdout + completed.stderr)
        self.assertNotIn("Traceback", completed.stderr)


class StandupRuleTests(unittest.TestCase):
    """Rule functions: labels, the token clause, unregistered projects."""

    def setUp(self) -> None:
        sys.path.insert(0, str(SCRIPT.parent))
        import standup  # noqa: E402

        self.standup = standup

    def test_blog_article_cards_take_the_seo_label(self) -> None:
        # Article cards titled "[BLOG] …" are SEO, not Growth.
        label = self.standup.label_for
        self.assertEqual(label({"type": "growth", "title": "[BLOG] Staking insurance explained"}), "SEO")
        self.assertEqual(label({"type": "growth", "title": "SEO: retirement accounts"}), "SEO")
        self.assertEqual(label({"type": "growth", "title": "Seoul meetup"}), "Growth")
        self.assertEqual(label({"type": "post", "title": "[BLOG] teaser"}), "Social")

    def test_x_article_cards_take_the_seo_label_whatever_their_type(self) -> None:
        # An "X article: …" card fills the article (SEO) line whatever its type.
        label = self.standup.label_for
        self.assertEqual(label({"type": "post", "title": "X article: how staking rewards work"}), "SEO")
        self.assertEqual(label({"type": "growth", "title": "X Article - reserves explained"}), "SEO")
        self.assertEqual(label({"type": "post", "title": "Next article drops Friday"}), "Social")

    def test_a_board_line_naming_another_token_variable_is_refused(self) -> None:
        # A clause naming a variable the script never reads would fail later and less clearly.
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "Surfaces.md"
            path.write_text(surfaces("https://board.test", ["| Acme Protocol | Acme Protocol | calendar | p1 |"],
                                     "/x/.env.local").replace("`BOARD_API_TOKEN`", "`CALENDAR_TOKEN`"),
                            encoding="utf-8")
            with self.assertRaises(self.standup.RegistryError) as caught:
                self.standup.read_registry(path)
        self.assertIn("BOARD_API_TOKEN", str(caught.exception))
        self.assertIn("CALENDAR_TOKEN", str(caught.exception))

    def test_live_projects_with_no_registry_row_are_listed(self) -> None:
        # For the Friday registry confirmation: a new project of an active client gets a row.
        registry = {"board": "https://board.test", "token_file": None,
                    "rows": [{"client": "Acme Protocol", "name": "Acme Protocol", "kind": "calendar", "ref": "p1"}]}
        board = {"projects": BOARD["projects"] + [{"id": "p8", "name": "Closed", "archived": True, "activations": []}]}
        result = self.standup.build(registry, board, __import__("datetime").date(2026, 10, 7), None)
        self.assertEqual(result["unregistered"], ["Unregistered"])


class ConfigurationTests(unittest.TestCase):
    """The template ships the module unfilled: placeholders mean "not configured"."""

    run_script = StandupTests.run_script

    def test_placeholder_rows_only_exit_4_with_unconfigured_json(self) -> None:
        rows = ["| [Client] | [Client] | calendar | [calendar-project-id] |",
                "| [Client] | [Client] pipeline | newsroom | ~/[your-pipeline]/pipeline/state/last_ping.json |"]
        completed, payload = self.run_script(rows, board_file=False, board_url="https://your-calendar-board.example",
                                             token_file="~/[your-board-project]/.env.local")
        self.assertEqual(completed.returncode, 4, completed.stderr)
        self.assertEqual(payload["calendar"]["state"], "unconfigured")
        self.assertEqual(payload["clients"], {})
        self.assertEqual(payload["skipped_placeholders"], 2)
        self.assertIn("not configured", completed.stderr)
        self.assertNotIn("Traceback", completed.stderr)

    def test_a_pipeline_row_without_a_calendar_reads_and_exits_0(self) -> None:
        files = {"ping.json": json.dumps({"stamp": "2026-10-07-0704", "link": "https://news.test/daily/2026-10-07",
                                          "latest": "https://news.test/daily"})}
        rows = ["| [Client] | [Client] | calendar | [calendar-project-id] |",
                "| Acme Protocol | Acme Daily | pipeline | {tmp}/ping.json |"]
        completed, payload = self.run_script(rows, files=files, board_file=False,
                                             board_url="https://your-calendar-board.example")
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(payload["calendar"]["state"], "unconfigured")
        news = payload["clients"]["Acme Protocol"]["newsrooms"][0]
        self.assertEqual((news["state"], news["link"], news["latest"]),
                         ("ok", "https://news.test/daily/2026-10-07", "https://news.test/daily"))

    def test_real_calendar_rows_with_a_placeholder_board_are_a_registry_error(self) -> None:
        completed, payload = self.run_script(["| Acme Protocol | Acme Protocol | calendar | p1 |"],
                                             board_file=False, board_url="https://your-calendar-board.example")
        self.assertEqual(completed.returncode, 2)
        self.assertIsNone(payload)
        self.assertIn("board URL", completed.stderr)


class VaultRegistryTests(unittest.TestCase):
    """This vault's own `## Standup sources` section still parses.

    Every other test uses a synthetic registry, so an edit that broke the real table's
    shape would only show on the next sync's standup. Skipped while the section is
    missing; placeholder rows (the shipped template) parse to zero rows.
    """

    def setUp(self) -> None:
        sys.path.insert(0, str(SCRIPT.parent))
        import standup  # noqa: E402

        self.standup = standup
        self.surfaces = VAULT / "System" / "Surfaces.md"
        if not self.surfaces.exists() or "\n## Standup sources" not in self.surfaces.read_text(encoding="utf-8"):
            self.skipTest("no `## Standup sources` section in System/Surfaces.md")

    def test_the_registry_parses_and_names_roster_clients(self) -> None:
        registry = self.standup.read_registry(self.surfaces)
        roster = (VAULT / "System" / "ClientRoster.md").read_text(encoding="utf-8")
        active = roster.split("## Active clients", 1)[1].split("\n## ", 1)[0]
        clients = {re.sub(r"[*\[\]]", "", ln.split("|")[1]).strip() for ln in active.splitlines() if ln.startswith("| ")}
        self.assertIn("BOARD_API_TOKEN", self.surfaces.read_text(encoding="utf-8"))
        if registry["board"]:
            self.assertTrue(registry["board"].startswith("https://"))
        for row in registry["rows"]:
            self.assertIn(re.sub(r"[*\[\]]", "", row["client"]).strip(), clients, row)
            self.assertTrue(row["ref"] and " " not in row["ref"], row)
            if row["kind"] == "newsroom":
                self.assertTrue(row["ref"].endswith(".json"), row)

    def test_every_cadence_source_has_a_registry_row(self) -> None:
        # A cadence line names its source (`calendar: <project>`, `link: <pipeline> report`);
        # a row the parser drops, or a renamed source, leaves that line with no card.
        registry = self.standup.read_registry(self.surfaces)
        if not registry["rows"]:
            self.skipTest("the registry holds placeholders only (module not configured)")
        sources = {(row["client"], row["name"]) for row in registry["rows"]}
        named = set()
        for path in VAULT.glob("*/Deliverables/Deliverables.md"):
            client = path.parts[-3]
            for line in path.read_text(encoding="utf-8").splitlines():
                # Cadence lines only (`- Label · deliverable · days …`). A Notes sentence
                # that happens to hold "calendar: Wed …" is not a cadence source.
                if not re.match(r"- [A-Z][A-Za-z]+ · ", line):
                    continue
                for match in re.finditer(r"(?:calendar: ([^·]+?)|link: ([^·]+?) report)\s*(?:·|$)", line):
                    named.add((client, (match.group(1) or match.group(2)).strip()))
        self.assertEqual(sorted(named - sources), [])


if __name__ == "__main__":
    unittest.main()
