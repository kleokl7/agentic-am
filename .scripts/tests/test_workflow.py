import subprocess
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import lint_rules
import sweep
import telegram_read
from validate_tasks import Validator
import workflow as w
import writer

DAY = date(2026, 12, 11)
NOW = datetime(2026, 12, 11, 11, tzinfo=timezone.utc)


def item(**changes):
    data = dict(
        client="Example",
        kind="question",
        owner="Morgan",
        item="Launch date?",
        source="thread-a",
        opened="2026-12-07",
        changed="2026-12-07",
        review="2026-12-14",
        priority=1,
        status="open",
    )
    return {"q": dict(data, **changes)}


def fixture():
    prior = {
        "bootstrap": "2026-12-08T11:00:00+00:00",
        "through": {},
        "run": None,
        "issues": {},
    }
    clients = {"Example": [3, 5, 2]}
    sources = {"telegram:A": "Example", "slack:B": "Example"}
    with (
        patch.object(sweep, "registry", return_value=(clients, sources)),
        patch.object(sweep, "table", return_value=[]),
    ):
        run = sweep.plan(DAY, "daily", prior, NOW)
    for r in run["reads"].values():
        r.update(
            status="ok",
            through=NOW.isoformat(),
            processed=True,
            evidence="message range",
            questions=[],
            media_checked=True,
            threads=True,
            pages=True,
        )
    for cell in run["checks"]["Example"].values():
        cell.update(status="clear", evidence="source")
    run["pushes"] = {}
    run["reports"]["standup"] = "reviewed sample board"
    run["verified"] = True
    return run, prior, clients, sources


class Evidence(unittest.TestCase):
    def test_tick_does_not_choose(self):
        self.assertTrue(w.check_loops(item(kind="decision", status="resolved"), {}, {}))
        self.assertTrue(w.check_loops(item(status="dropped"), {}, {}))

    def test_reply_to_neighbor_is_rejected(self):
        proof = {
            "kind": "answered",
            "date": str(DAY),
            "source": "reply-c",
            "answers": "thread-b",
            "answer": "No",
        }
        self.assertTrue(w.check_loops(item(status="resolved", proof=proof), {}, {}))
        proof["answers"] = "thread-a"
        self.assertFalse(w.check_loops(item(status="resolved", proof=proof), {}, {}))

    def test_payment_is_separate(self):
        row = item(
            kind="money",
            requires="payment",
            status="resolved",
            proof={"kind": "sent", "date": str(DAY), "source": "sent request"},
        )
        self.assertTrue(w.check_loops(row, {}, {}))
        row["q"]["proof"].update(kind="payment", source="settlement record")
        self.assertFalse(w.check_loops(row, {}, {}))

    def test_cannot_drop_one_wallet(self):
        self.assertTrue(w.check_loops(item(), dict(item(), second=item()["q"]), {}))

    def test_first_seen_cannot_move(self):
        self.assertTrue(w.check_loops(item(opened=str(DAY)), item(), {}))

    @patch.object(w, "DAYS_OFF", [("2026-12-23", "2026-12-25")])
    def test_no_calendar_roll_on_leave(self):
        self.assertEqual(str(w.next_workday(date(2026, 12, 23))), "2026-12-28")
        self.assertEqual(w.age("2026-12-11", date(2026, 12, 14)), 1)

    def test_duplicate_occurrence_and_missing_proof(self):
        event = dict(
            task="x",
            date=str(DAY),
            type="delivery",
            status="published",
            source="Todoist completion",
        )
        tasks = {"x": dict(state="completed", date=str(DAY))}
        self.assertTrue(w.check_occurrences([event], tasks))
        event["source"] = "public URL"
        self.assertEqual(w.check_occurrences([event], tasks), [])
        self.assertTrue(w.check_occurrences([event, event], tasks))
        self.assertTrue(w.check_occurrences([dict(event, date="2026-12-10")], tasks))

    def test_field_conflict(self):
        self.assertEqual(
            w.field_diff(
                {"t": {"priority": 2}}, {"t": {"priority": 3}}, {"t": {"priority": 4}}
            )[0][2],
            "review both",
        )
        self.assertEqual(
            w.field_diff(
                {"t": {"date": None}}, {"t": {"date": None}}, {"t": {"date": str(DAY)}}
            )[0][2],
            "pull",
        )
        self.assertEqual(w.field_diff({}, {"t": {}}, {})[0][2], "verify activity")

    def test_inbox_children(self):
        self.assertEqual(
            lint_rules.inbox_items("- Plan ✅ ADDED\n  - Note\n- New"), ["- New"]
        )

    def test_priority_independent_of_novelty(self):
        cases = dict(item(), new=item(priority=3)["q"])
        self.assertEqual(w.ranked(cases, DAY)[0]["priority"], 1)
        old = {"a": {"client": "Example", "severity": "red"}}
        self.assertEqual(sweep.compare_issues(old, dict(old, b=old["a"]), DAY), ["b"])


class Sources(unittest.TestCase):
    def test_oldest_unanswered(self):
        r, l, c, s = fixture()
        self.assertTrue(sweep.verify(r, l, item(), NOW, c, s)["gaps"])

    def test_request_missing_at_merge(self):
        r, l, c, s = fixture()
        r["reads"]["telegram:A"]["questions"] = ["omitted"]
        self.assertIn(
            "question inventory differs from source lists",
            sweep.verify(r, l, {}, NOW, c, s)["gaps"],
        )

    def test_crossing_deadline_revives_alert(self):
        before = {
            "x": {
                "assessed_on": "2026-12-10",
                "deadline": "2026-12-13",
                "severity": "red",
            }
        }
        self.assertEqual(sweep.compare_issues(before, before, DAY), ["x"])

    def test_manifest_is_replay_safe(self):
        r, l, c, s = fixture()
        res = sweep.verify(r, l, {}, NOW, c, s)
        self.assertFalse(res["gaps"])
        with self.assertRaises(ValueError):
            sweep.verify(r, res["next"], {}, NOW, c, s)

    def test_failed_read_does_not_advance(self):
        r, l, c, s = fixture()
        r["reads"]["telegram:A"]["media_checked"] = False
        res = sweep.verify(r, l, {}, NOW, c, s)
        self.assertNotIn("telegram:A", res["next"]["through"])
        self.assertIn("slack:B", res["next"]["through"])
        self.assertEqual(res["matrix"]["Example"]["C9"][0], "unknown")

    def test_unmerged_run(self):
        r, l, c, s = fixture()
        r["verified"] = False
        self.assertEqual(sweep.verify(r, l, {}, NOW, c, s)["next"], l)

    def test_omitted_question(self):
        r, l, c, s = fixture()
        r["asks"] = ["first", "second"]
        self.assertIn(
            "missing question disposition second",
            sweep.verify(r, l, {}, NOW, c, s)["gaps"],
        )

    def test_no_contact_is_unknown(self):
        r, l, c, s = fixture()
        del s["telegram:A"]
        del r["reads"]["telegram:A"]
        res = sweep.verify(r, l, {}, NOW, c, s)
        self.assertIn("8 of 10", res["coverage"])
        self.assertEqual(res["matrix"]["Example"]["C3"][0], "unknown")

    def test_unverified_destination(self):
        r, l, c, s = fixture()
        r["pushes"] = {"Example": None}
        res = sweep.verify(r, l, {}, NOW, c, s)
        self.assertIn("incomplete push Example", res["gaps"])
        self.assertNotIn("Example", res["next"]["pushes"])
        self.assertEqual(res["next"]["pending_pushes"], ["Example"])
        with (
            patch.object(sweep, "registry", return_value=(c, s)),
            patch.object(
                sweep,
                "table",
                return_value=[["Example", "example/private", "clone", "Mon, Wed, Fri"]],
            ),
        ):
            retry = sweep.plan(DAY + timedelta(days=1), "quick", res["next"], NOW)
        self.assertEqual(retry["pushes"], {"Example": None})

    def test_incomplete_issue_blocks_all_cursors(self):
        r, l, c, s = fixture()
        r["issues"] = {"missing-owner": {"client": "Example"}}
        result = sweep.verify(r, l, {}, NOW, c, s)
        self.assertIn("incomplete issue missing-owner", result["gaps"])
        self.assertEqual(result["next"], l)

    def test_text_value_is_not_thread_confirmation(self):
        r, l, c, s = fixture()
        r["reads"]["slack:B"]["threads"] = "false"
        result = sweep.verify(r, l, {}, NOW, c, s)
        self.assertNotIn("slack:B", result["next"]["through"])
        self.assertIn("telegram:A", result["next"]["through"])

    def test_missing_cell(self):
        r, l, c, s = fixture()
        del r["checks"]["Example"]["C4"]
        res = sweep.verify(r, l, {}, NOW, c, s)
        self.assertIn("9 of 10", res["coverage"])
        self.assertTrue(res["gaps"])

    def test_long_chat_and_time_bounds(self):
        class Client:
            def iter_messages(self, entity, limit):
                self.limit = limit
                for n in range(2002, -1, -1):
                    yield SimpleNamespace(
                        date=NOW + timedelta(seconds=n),
                        sender_id=1,
                        sender=None,
                        message="sample",
                        media=None,
                        reply_to=None,
                        id=n,
                    )

        client = Client()
        rows = telegram_read.dump_chat(
            client, None, NOW + timedelta(seconds=1), NOW + timedelta(seconds=2001)
        )
        self.assertIsNone(client.limit)
        self.assertEqual(len(rows), 2001)
        self.assertTrue(rows[0].startswith("#1 "))

    def test_lock_detects_new_edits(self):
        with (
            tempfile.TemporaryDirectory() as d,
            patch.object(writer, "ROOT", Path(d)),
            patch.object(writer, "git", return_value="abc"),
        ):
            f = Path(d) / "Tasks.md"
            f.write_text("a")
            base = {"base": {"Tasks.md": writer.digest("Tasks.md")}, "head": "abc"}
            writer.check(base)
            f.write_text("b")
            with self.assertRaises(SystemExit):
                writer.check(base)

    def test_paths_restricted(self):
        for p in (
            "Quick note.md",
            "Private/file",
            "../other",
            "System/../other",
            "System/.work/data",
        ):
            with self.assertRaises(SystemExit):
                writer.paths([p])


class WriterRoundTrip(unittest.TestCase):
    def test_exclusive_guard_and_scoped_commit(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / ".scripts").mkdir()
            cli = root / ".scripts/writer.py"
            cli.write_text(Path(writer.__file__).read_text())
            (root / "System").mkdir()
            (root / "System/ClientRoster.md").write_text("## Active clients\n")
            f = root / "Tasks.md"
            f.write_text("before")

            def git(*args):
                return subprocess.check_output(["git", *args], cwd=root, text=True)

            def command(*args, ok=True):
                r = subprocess.run(
                    [sys.executable, str(cli), *args],
                    cwd=root,
                    text=True,
                    capture_output=True,
                )
                self.assertEqual(r.returncode == 0, ok, r.stderr)
                return r.stdout.strip()

            git("init", "-q")
            git("config", "user.name", "Fixture")
            git("config", "user.email", "fixture@example.invalid")
            git("config", "commit.gpgsign", "false")
            git("add", "--", "Tasks.md")
            git("commit", "-qm", "base")
            (root / "unrelated.md").write_text("someone elses draft")
            base = root / "base"
            base.write_text(command("snapshot", "Tasks.md"))
            lock = command("acquire", str(base))
            command("acquire", str(base), ok=False)
            command("release", "wrong-owner", ok=False)
            folder = root / "overlay"
            folder.mkdir()
            (folder / "Tasks.md").write_text("after")
            command("apply", lock, str(folder))
            self.assertEqual(f.read_text(), "after")
            self.assertEqual(command("files", lock), "Tasks.md")
            command("commit", lock, "fixture")
            self.assertEqual(
                git("show", "--format=", "--name-only", "HEAD").strip(), "Tasks.md"
            )
            command("release", lock)
            self.assertEqual((root / "unrelated.md").read_text(), "someone elses draft")


class Board(unittest.TestCase):
    def codes(self, s):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "board"
            p.write_text(s)
            out = Validator(p, DAY).validate()
            return {x.code for x in out.errors + out.warnings}

    def test_empty(self):
        self.assertIn("EMPTY_BOARD", self.codes(""))

    def test_weekend(self):
        self.assertIn(
            "WEEKEND_RECURRENCE",
            self.codes(
                "## Nova\n### Today\n- [ ] Post 🔼 🔁 every Saturday 📅 2026-12-12"
            ),
        )

    def test_missing_owner(self):
        self.assertIn(
            "OWNER_MISSING",
            self.codes("## Nova\n### Waiting\n- [>] Wait #waiting 🔼 📅 2026-12-11"),
        )

    def test_origin_and_active(self):
        self.assertTrue(
            {"ORIGIN_MISSING", "FUTURE_ACTIVE"}
            <= self.codes("## Nova\n### Today\n- [/] Do it 🔼 📅 2026-12-14")
        )

    @patch.dict("validate_tasks.CLIENT_ALIASES", {"Example Brand": "Example"})
    def test_cross_brand_duplicate(self):
        self.assertIn(
            "DUPLICATE_OPEN_TASK",
            self.codes(
                "## Example\n### Today\n- [ ] Ship 🔼\n## Example Brand\n### Today\n- [ ] Ship 🔼"
            ),
        )

    def test_unsupported_checkbox(self):
        self.assertIn("UNPARSED_CHECKBOX", self.codes("## Nova\n### Today\n* [ ] Test"))


class HistoricalReview(unittest.TestCase):
    def test_retention_and_evidence(self):
        row = dict(
            id="Q1",
            client="Demo",
            status="answered",
            checked="2026-12-12",
            finding="Replied",
            evidence="Message 7",
        )
        self.assertFalse(w.check_history([row], {}, [row]))
        self.assertTrue(w.check_history([], {}, [row]))
        self.assertTrue(w.check_history([dict(row, evidence="")], {}, [row]))
        self.assertTrue(w.check_history([dict(row, status="partial")], {}, [row]))

    def test_historical_links(self):
        row = dict(
            id="Q1",
            client="Demo",
            status="linked",
            checked="2026-12-12",
            finding="Track payment",
            evidence="abc",
        )
        self.assertFalse(w.check_history([row], {"abc": {"client": "Demo"}}, []))
        self.assertTrue(w.check_history([row], {"abc": {"client": "Other"}}, []))
        self.assertTrue(
            w.check_history([dict(row, status="duplicate", evidence="Q1")], {}, [])
        )


class ReportModes(unittest.TestCase):
    def test_quick_then_daily_then_weekly(self):
        run, last, clients, sources = fixture()
        run.update(mode="quick", reports={})
        quick = sweep.verify(run, last, {}, NOW, clients, sources)["next"]
        self.assertEqual(sweep.report_work(DAY, "quick", quick), {})
        self.assertEqual(sweep.report_work(DAY, "daily", quick), {"standup": ""})
        run.update(
            mode="daily",
            run="daily",
            baseline=quick["run"],
            reports={"standup": "board"},
        )
        daily = sweep.verify(run, quick, {}, NOW, clients, sources)["next"]
        self.assertEqual(sweep.report_work(DAY, "daily", daily), {})
        self.assertEqual(sweep.report_work(DAY, "weekly", daily), {"weekly": ""})
        run.update(
            mode="weekly",
            run="weekly",
            baseline=daily["run"],
            reports={"weekly": "reviewed"},
        )
        weekly = sweep.verify(run, daily, {}, NOW, clients, sources)["next"]
        self.assertEqual(sweep.report_work(DAY, "weekly", weekly), {})
        self.assertEqual(
            sweep.report_work(DAY + timedelta(days=3), "weekly", weekly),
            {"standup": "", "weekly": ""},
        )

    def test_missing_weekly_review_blocks_commit_of_cursors(self):
        run, last, clients, sources = fixture()
        run["mode"] = "weekly"
        result = sweep.verify(run, last, {}, NOW, clients, sources)
        self.assertIn("missing report evidence weekly", result["gaps"])
        self.assertEqual(result["next"], last)

    def test_partial_read_keeps_daily_report_due(self):
        run, last, clients, sources = fixture()
        run["reads"]["slack:B"]["pages"] = False
        result = sweep.verify(run, last, {}, NOW, clients, sources)
        self.assertEqual(
            sweep.report_work(DAY, "daily", result["next"]), {"standup": ""}
        )
        self.assertIn("telegram:A", result["next"]["through"])
        self.assertNotIn("slack:B", result["next"]["through"])

    def test_incomplete_channels_cannot_claim_a_clear_answer_check(self):
        run, last, clients, sources = fixture()
        run["reads"]["telegram:A"]["status"] = "failed"
        result = sweep.verify(run, last, {}, NOW, clients, sources)
        self.assertEqual(result["matrix"]["Example"]["C9"][0], "unknown")
        self.assertEqual(result["matrix"]["Example"]["C10"][0], "trip")


class TemplateRegistry(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.system = root / "System"
        (self.system / "State").mkdir(parents=True)
        for obj, attr, value in [
            (sweep, "ROOT", root),
            (w, "STATE", self.system / "State"),
        ]:
            guard = patch.object(obj, attr, value)
            guard.start()
            self.addCleanup(guard.stop)
        (self.system / "ClientRoster.md").write_text(
            "## Active clients\n| Client | Status | Limits |\n|---|---|---|\n"
            "| Sample | active | 3 / 5 / 2 |\n"
        )
        (self.system / "State/settings.json").write_text('{"sources":[]}')
        self.channels = self.system / "Surfaces.md"
        self.channels.write_text(
            "## Agency-internal channels\n| Source | ID |\n|---|---|\n| demo | C0XXXXXXXXX |\n"
            "## DMs (read by ID)\n| Person | ID | Sweep |\n|---|---|---|\n| Lead | UA | candidate |\n"
            "## Telegram chats\n| Client | Chat | ID | Read |\n|---|---|---|---|\n"
            "| Sample | Demo | -100XXXXXXXXXX | every sync |\n| Sample | Old | -22 | skip |\n"
        )

    def test_local_only_and_optional_modules(self):
        initial = {"bootstrap": None, "through": {}}
        plan = sweep.plan(DAY, "weekly", initial, NOW)
        self.assertEqual(set(plan["reads"]), {"inbox", "meeting-notes"})
        self.assertEqual(plan["pushes"], {})
        self.assertEqual(
            sweep.stamp(plan["windows"]["inbox"]), NOW - timedelta(days=7, minutes=30)
        )
        (self.system / "Task app.md").write_text("---\nstatus: on\n---\n")
        (self.system / "State/settings.json").write_text(
            '{"sources":["calendar","recorder"]}'
        )
        self.channels.write_text(
            self.channels.read_text()
            .replace("candidate", "✓")
            .replace("-100XXXXXXXXXX", "-11")
        )
        _, sources = sweep.registry()
        self.assertEqual(
            set(sources),
            {
                "inbox",
                "meeting-notes",
                "calendar",
                "recorder",
                "task-app",
                "slack:UA",
                "telegram:-11",
            },
        )

    def test_duplicate_ids_do_not_hide_a_second_source(self):
        self.channels.write_text(
            self.channels.read_text()
            + "## Per active client\n| Client | Name | ID | Type |\n|---|---|---|---|\n"
            "| Sample | private | CA | private |\n| Sample | shared | CA | client |\n"
        )
        with self.assertRaisesRegex(ValueError, "duplicate Slack"):
            sweep.registry()

    def test_changed_settings_invalidate_the_plan(self):
        initial = sweep.fingerprint()
        (self.system / "State/settings.json").write_text('{"sources":["recorder"]}')
        self.assertNotEqual(initial, sweep.fingerprint())

    def test_explicit_push_schedule_and_off_switch(self):
        self.channels.write_text(
            "## Client brain repos\n| Account | Repo | Clone | Push |\n"
            "|---|---|---|---|\n| Sample | team/sample | clone | Mon, Wed, Fri |\n"
        )
        last = {"through": {}, "bootstrap": None}
        self.assertEqual(
            sweep.plan(DAY, "quick", last, NOW)["pushes"], {"Sample": None}
        )
        last["pushes"] = {"Sample": {"day": str(DAY)}}
        self.assertEqual(sweep.plan(DAY, "weekly", last, NOW)["pushes"], {})
        self.channels.write_text(
            self.channels.read_text().replace("Mon, Wed, Fri", "off")
        )
        last["pending_pushes"] = ["Sample"]
        self.assertEqual(sweep.plan(DAY, "daily", last, NOW)["pushes"], {})
