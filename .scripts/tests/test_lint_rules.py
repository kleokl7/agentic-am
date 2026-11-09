#!/usr/bin/env python3
"""Regression tests for .scripts/lint_rules.py (the testable lint rules)."""

from __future__ import annotations

import datetime
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import lint_rules  # noqa: E402

TODAY = datetime.date(2026, 9, 22)
HOME = "/Users/tester"


def fake_fs(existing):
    """exists() over a fixed set of absolute paths (and their parents)."""
    have = set()
    for p in existing:
        parts = p.split("/")
        for i in range(2, len(parts) + 1):
            have.add("/".join(parts[:i]))
    return lambda p: p in have


class DriftTests(unittest.TestCase):
    def test_old_drifted_commit_is_outside_the_window(self) -> None:
        lines = ["e1fbbec\t2026-09-14 14:37:00 +0200\trun: ad-hoc 2026-09-14 14:56"]
        self.assertEqual(lint_rules.drift_offenders(lines, TODAY), [])

    def test_recent_drifted_commit_is_flagged(self) -> None:
        lines = ["abc1234\t2026-09-21 10:00:00 +0200\trun: sync 2026-09-21 10:20"]
        out = lint_rules.drift_offenders(lines, TODAY)
        self.assertEqual(len(out), 1)
        self.assertIn("20 min apart", out[0])

    def test_recent_commit_inside_tolerance_passes(self) -> None:
        lines = ["abc1234\t2026-09-22 11:21:04 +0200\trun: sync 2026-09-22 11:19"]
        self.assertEqual(lint_rules.drift_offenders(lines, TODAY), [])

    def test_non_run_commit_is_ignored(self) -> None:
        lines = ["abc1234\t2026-09-22 11:00:00 +0200\tlog: write-claim fix"]
        self.assertEqual(lint_rules.drift_offenders(lines, TODAY), [])

    def test_run_commit_without_stamp_is_flagged(self) -> None:
        lines = ["abc1234\t2026-09-22 11:00:00 +0200\trun: sync"]
        out = lint_rules.drift_offenders(lines, TODAY)
        self.assertEqual(len(out), 1)
        self.assertIn("no `YYYY-MM-DD HH:MM` stamp", out[0])


class PathTests(unittest.TestCase):
    def test_quoted_path_keeps_spaces(self) -> None:
        paths = lint_rules.local_paths("see `~/Projects/untitled folder/report.html` for it")
        self.assertEqual(paths, {"~/Projects/untitled folder/report.html"})

    def test_bare_path_ends_at_whitespace_and_punctuation(self) -> None:
        paths = lint_rules.local_paths("porting ideas into ~/Projects/team-brain via PRs. Also ~/Projects/x.")
        self.assertEqual(paths, {"~/Projects/team-brain", "~/Projects/x"})

    def test_double_quoted_path_and_file_url_are_read_whole(self) -> None:
        text = ('- Single file: `code "/Users/tester/Vault Name/Index.md"`\n'
                '- Jump to line: `code -g "/Users/tester/Vault Name/Index.md:42"`\n'
                "`[FM](file:///Users/tester/Vault%20Name/Acme%20Protocol/FM%20script.md)`")
        self.assertEqual(lint_rules.local_paths(text),
                         {"/Users/tester/Vault Name/Index.md", "/Users/tester/Vault Name/Acme Protocol/FM script.md"})

    def test_placeholders_are_skipped(self) -> None:
        text = ("`~/Projects/<slug>/` · `~/Downloads/Chat exports/Export_YYYY-MM-DD/messages.html` "
                "· `~/Downloads/Chat exports/Export_*/messages.html`")
        self.assertEqual(lint_rules.local_paths(text), set())

    def test_missing_repo_collapses_to_its_root(self) -> None:
        exists = fake_fs([f"{HOME}/Projects/other-brain"])
        root = lint_rules.first_missing("~/Projects/team-brain/clients/nova", exists, HOME)
        self.assertEqual(root, "~/Projects/team-brain")

    def test_existing_path_is_not_missing(self) -> None:
        exists = fake_fs([f"{HOME}/Projects/client-portal/content"])
        self.assertIsNone(lint_rules.first_missing("~/Projects/client-portal/content", exists, HOME))

    def test_dead_paths_one_line_per_root_and_offline_goes_to_info(self) -> None:
        named = {
            "memory/a.md": "edit `~/Projects/media-room` then ~/Projects/team-brain",
            "System/Surfaces.md": "read `~/Projects/team-brain/clients/x/sources/`",
            "System/Execution.md": "rooms live in `~/Projects/client-portal`",
        }
        exists = fake_fs([f"{HOME}/Projects/client-portal"])
        offenders, info = lint_rules.dead_paths(named, exists, HOME, ("~/Projects/team-brain",))
        self.assertEqual(len(offenders), 1)
        self.assertIn("`~/Projects/media-room` does not exist", offenders[0])
        self.assertEqual(len(info), 1)
        self.assertIn("named in 2 files", info[0])


class ConfirmMarkerTests(unittest.TestCase):
    def test_crossing_the_limit_trips_once(self) -> None:
        self.assertEqual(lint_rules.classify_marker(6, 5, 5), "cross1")
        self.assertEqual(lint_rules.classify_marker(7, 6, 5), "carried")

    def test_crossing_twice_the_limit_trips_red(self) -> None:
        self.assertEqual(lint_rules.classify_marker(21, 20, 10), "cross2")

    def test_marker_inside_the_limit_is_fresh(self) -> None:
        self.assertEqual(lint_rules.classify_marker(3, 2, 5), "fresh")

    def test_marker_past_three_times_the_limit_retires(self) -> None:
        self.assertEqual(lint_rules.classify_marker(16, 15, 5), "retire")

    def test_a_long_gap_between_syncs_still_counts_one_crossing(self) -> None:
        self.assertEqual(lint_rules.classify_marker(12, 2, 10), "cross1")


class ArchivedFolderTests(unittest.TestCase):
    ROSTER = (
        "## Active clients\n\n| Client | Status |\n|---|---|\n| Acme Protocol | active |\n\n"
        "## Archived — skip in sweeps\n\n"
        "- **Orbit Labs** (2026-09-14) — never started.\n"
        "- **Helix Studio** (2026-09-09) — marketing only.\n"
        "- **Quarry** (2026-08-17) — non-renewal.\n\n"
        "## Team routing\n\n- **Morgan** — not a client.\n"
    )

    def test_archived_names_come_from_the_archived_section_only(self) -> None:
        self.assertEqual(lint_rules.archived_client_names(self.ROSTER), ["Orbit Labs", "Helix Studio", "Quarry"])

    def test_root_folder_of_an_archived_client_is_flagged(self) -> None:
        root_dirs = {"Orbit Labs", "Helix Studio", "Acme Protocol"}
        out = lint_rules.archived_root_folders(["Orbit Labs", "Helix Studio", "Quarry"], lambda d: d in root_dirs)
        self.assertEqual(len(out), 2)
        self.assertIn('git mv "Orbit Labs" "Archive/Orbit Labs"', out[0])

    def test_inline_archived_names_are_read_too(self) -> None:
        # A roster may list several archived clients inline on one line:
        # `**Lumen** (2026-06-24) · **Vega** (2026-05-19)`.
        roster = self.ROSTER.replace(
            "- **Quarry** (2026-08-17) — non-renewal.\n",
            "- **Quarry** (2026-08-17) — non-renewal. **Lumen** (2026-06-24) · **Vega** (2026-05-19).\n")
        self.assertEqual(lint_rules.archived_client_names(roster),
                         ["Orbit Labs", "Helix Studio", "Quarry", "Lumen", "Vega"])

    def test_an_active_client_named_in_archived_prose_is_not_archived(self) -> None:
        # "handed to **Acme Protocol** (2026-10-01)" in an archived line must not make
        # lint tell Claude to git mv an active client's folder.
        roster = self.ROSTER.replace(
            "- **Quarry** (2026-08-17) — non-renewal.\n",
            "- **Quarry** (2026-08-17) — non-renewal; the playbook went to **Acme Protocol** (2026-10-01).\n")
        self.assertEqual(lint_rules.archived_client_names(roster), ["Orbit Labs", "Helix Studio", "Quarry"])


class DatedEntryTests(unittest.TestCase):
    # A dated log bullet is "history, not an assertion": skipping only the bullet's own
    # date lets the later dates inside it fire, and buries the live field lines.
    HISTORY = [
        "- **2026-08-28 — scope never firmed, and now it will not.** The client ends it by 2026-09-01.",
        "- ⚠️ **2026-09-08 — [[Morgan]]'s revert-by date PASSED with no message sent.**",
        "- **⚠️ 2026-09-02 — the client escalated to a refund demand** through 2026-09-05.",
        "- **✅ 2026-08-31 — [[Dana]] posted in `#acme-shared`.**",
        "- ⚠️ **2026-09-28 (17:31 update) — colour unchanged 🔴; the contract ends 2026-10-08.**",
        "- ⭐ **Recomputed 2026-09-21 — arc HOLDS at `steady`, and the biggest open build starts 2026-09-24.**",
        "- *(Prior one-line read, retained 2026-09-07:)* 🔴 — recomputed; the term ends 2026-09-13.",
        "- 2026-09-01 — plain dated note, due 2026-09-03.",
    ]
    FIELDS = [
        "- **term_end: 2026-09-13 — CORRECTED 2026-08-25 on [[Riley]]'s word.**",
        "- **Effective Date 2026-07-10; 90-day Engagement Period ending 2026-10-08.**",
        "- Last client-side contact: **2026-09-02 19:23** — past the limit through 2026-09-10.",
        "- One-line read: 🔴 — **recomputed 2026-10-02, and the account ends 2026-10-08.**",
        "- **In flight** — the **$ACME security incident**, disclosed 2026-09-07, ending 2026-10-02.",
    ]

    def test_dated_history_bullets_are_entries(self) -> None:
        for line in self.HISTORY:
            self.assertTrue(lint_rules.is_dated_entry(line), line)

    def test_field_lines_are_not_entries(self) -> None:
        for line in self.FIELDS:
            self.assertFalse(lint_rules.is_dated_entry(line), line)


class OwnTaskTests(unittest.TestCase):
    # Templates "The Standup" — own tasks (chase, ask, nudge, pay, invoice, decide, test, brief,
    # review, book; getting something from someone) are never deliveries, so a Done own task
    # needs no Delivery-log row.
    def test_own_task_titles(self) -> None:
        for title in ["Chase the updates on Nova's last deliverables 🔼 📅 2026-09-21",
                      "Confirm with [[Dana]] that the Acme SMM vendor is paid for August",
                      "Ask [[Morgan]] which refund figure goes to Dana: $800 or $700",
                      "Get Riley's references to the designer for new Acme styles",
                      "Decide: keep the advisory or drop it?", "**Nudge** Dana on the brief",
                      "Review Riley's spotlight draft", "Book the Nova kickoff"]:
            self.assertTrue(lint_rules.is_own_task(title), title)

    def test_deliveries_are_not_own_tasks(self) -> None:
        for title in ["Send Dana the Acme leaderboard and creator-dashboard spec",
                      "Make a new evergreen pinned post for the Acme X account",
                      "Post the weekly yield thread", "Show Dana Riley's Nova spotlight draft and set the post day"]:
            self.assertFalse(lint_rules.is_own_task(title), title)


class VerificationExemptTests(unittest.TestCase):
    # Schemas "Lint vault": last_verified >90 days → propose re-examination, "archived-client
    # entities are exempt".
    ARCHIVED = {"vega", "orbit labs"}

    def test_an_archived_company_page_is_exempt(self) -> None:
        page = "---\nname: Vega\ntype: client\nstatus: archived\nlast_verified: 2026-05-26\n---\n"
        self.assertTrue(lint_rules.verification_exempt(page, self.ARCHIVED))

    def test_a_person_at_an_archived_client_is_exempt(self) -> None:
        page = "---\nname: Dana\ncompany: [[Vega]]\nrelationship: client contact\n---\n"
        self.assertTrue(lint_rules.verification_exempt(page, self.ARCHIVED))

    def test_a_company_the_roster_archives_is_exempt_whatever_its_status(self) -> None:
        # Lyra: `status: active` + `book: other-am` on its page, but the roster lists it
        # under "Archived — skip in sweeps".
        page = "---\nname: Lyra\ntype: client\nstatus: active\nbook: other-am\n---\n"
        self.assertTrue(lint_rules.verification_exempt(page, self.ARCHIVED | {"lyra"}))

    def test_a_colleague_and_an_active_company_are_not_exempt(self) -> None:
        colleague = "---\nname: Morgan\ncompany: [[Your Agency]]\nrelationship: colleague\n---\n"
        company = "---\nname: Relay\ntype: tool\nstatus: prospect\n---\n"
        self.assertFalse(lint_rules.verification_exempt(colleague, self.ARCHIVED))
        self.assertFalse(lint_rules.verification_exempt(company, self.ARCHIVED))


class MemoryDirTests(unittest.TestCase):
    VAULT = "/Users/tester/Documents/Agency Vault"
    SLUG = "-Users-tester-Documents-Agency-Vault"

    def test_the_active_config_dir_comes_from_the_environment(self) -> None:
        # Sessions that run with CLAUDE_CONFIG_DIR keep their memory there; reading
        # ~/.claude would check a memory store no session loads.
        env = {"CLAUDE_CONFIG_DIR": "/Users/tester/.claude-work"}
        self.assertEqual(lint_rules.memory_dir(self.VAULT, env, HOME),
                         f"/Users/tester/.claude-work/projects/{self.SLUG}/memory")

    def test_a_tilde_config_dir_is_expanded(self) -> None:
        env = {"CLAUDE_CONFIG_DIR": "~/.claude-work"}
        self.assertEqual(lint_rules.memory_dir(self.VAULT, env, HOME),
                         f"/Users/tester/.claude-work/projects/{self.SLUG}/memory")

    def test_the_default_config_dir_is_dot_claude(self) -> None:
        self.assertEqual(lint_rules.memory_dir(self.VAULT, {}, HOME),
                         f"/Users/tester/.claude/projects/{self.SLUG}/memory")


class TrajectoryTests(unittest.TestCase):
    ROSTER = (
        "## Active clients\n\n"
        "| Client | Status | Silence / Blocker / Reply | Msgs | Push | Role |\n"
        "|---|---|---|---|---|---|\n"
        "| [Agency internal] | active (internal) | off / 7 / off | no | ⊘ | Team member |\n"
        "| Acme Protocol | active | 3 / 5 / 2 | yes | ✅ every sync | **AM — lead** |\n"
        "| Nova | active | 7 / 10 / 3 | no | ⊘ | Support |\n"
        "| Lumen | active | 3 / 5 / 2 | yes | ✅ every sync | **AM — lead** |\n\n"
        "## Archived — skip in sweeps\n\n- **Orbit Labs** (2026-09-14) — never started.\n"
    )

    def test_message_scoped_clients_come_from_the_msgs_column(self) -> None:
        self.assertEqual(lint_rules.message_scoped_clients(self.ROSTER), ["Acme Protocol", "Lumen"])

    def test_a_decorated_yes_and_a_linked_name_still_count(self) -> None:
        # `**yes**`, `✅ yes` and `[[Client]]` must count: a skipped row reads as "0 offenders".
        roster = (self.ROSTER.replace("| Acme Protocol | active | 3 / 5 / 2 | yes |", "| [[Acme Protocol]] | active | 3 / 5 / 2 | **yes** |")
                  .replace("| Lumen | active | 3 / 5 / 2 | yes |", "| **Lumen** | active | 3 / 5 / 2 | ✅ yes |"))
        self.assertEqual(lint_rules.message_scoped_clients(roster), ["Acme Protocol", "Lumen"])

    def test_a_missing_msgs_column_is_reported_not_passed(self) -> None:
        # A renamed header must not make the check return [] → "0 offenders".
        self.assertIsNone(lint_rules.message_scoped_clients(self.ROSTER.replace("| Msgs |", "| Messages |")))

    def test_an_impossible_as_of_date_is_an_offender_not_a_crash(self) -> None:
        # `as-of: 2026-09-31` must not raise ValueError and stop lint.
        out = lint_rules.trajectory_offenders(
            {"Acme Protocol": "## Trajectory\narc: steady · as-of: 2026-09-31 · confidence: inferred\n"}, TODAY)
        self.assertEqual(len(out), 1)
        self.assertIn("unparseable", out[0])

    def test_missing_or_old_trajectory_is_flagged(self) -> None:
        # Schemas "Lint vault": message-scoped client missing `## Trajectory` or
        # `as-of` >30d → trajectory stale.
        texts = {
            "Acme Protocol": "## Scope\n\n## Trajectory\narc: steady · as-of: 2026-08-10 · confidence: inferred\n",
            "Lumen": "## Scope\n- x\n\n## Health\nstatus: 🟡\n",
            "Vega": None,
            "Helix Studio": "## Trajectory\narc: winding-down\n- Through — x\n\n## Health\nas-of: 2026-09-21\n",
            "Quarry": "## Trajectory\narc: winding-down   ·   as-of: 2026-09-20   ·   confidence: confirmed\n",
        }
        out = lint_rules.trajectory_offenders(texts, TODAY)
        self.assertEqual(len(out), 4)
        self.assertIn("**Acme Protocol**", out[0])
        self.assertIn("43d", out[0])
        self.assertIn("**Lumen**", out[1])
        self.assertIn("no `## Trajectory`", out[1])
        self.assertIn("**Vega**", out[2])
        self.assertIn("**Helix Studio**", out[3])
        self.assertIn("no `as-of`", out[3])


class OpenHoleTests(unittest.TestCase):
    """Checks for holes that sit open with no forcing step: a path cut at a space, a
    bloated Index, an un-triaged surface, a trial past its review, a long Brief line."""

    def test_bare_path_cut_at_a_space_is_not_dead(self) -> None:
        named = {"memory/a.md": "ids are in ~/Documents/Client Files/Acme Designs/ids.txt",
                 "memory/b.md": "the trial vault `~/Documents/Tasks test vault/`"}
        exists = fake_fs([f"{HOME}/Documents/Client Files/Acme Designs/ids.txt"])
        listing = {f"{HOME}/Documents": ["Client Files", "Agency Vault"]}
        offenders, _ = lint_rules.dead_paths(named, exists, HOME, (), lambda d: listing.get(d, []))
        self.assertEqual(len(offenders), 1)
        self.assertIn("`~/Documents/Tasks test vault` does not exist", offenders[0])

    def test_without_a_listing_the_cut_path_still_reports(self) -> None:
        named = {"memory/a.md": "ids are in ~/Documents/Client Files/ids.txt"}
        offenders, _ = lint_rules.dead_paths(named, fake_fs([]), HOME)
        self.assertEqual(len(offenders), 1)

    def test_dated_range_bullet_is_a_dated_entry(self) -> None:
        self.assertTrue(lint_rules.is_dated_entry("- 2026-06-16 to 2026-06-18 — **Dana went quiet**"))
        self.assertTrue(lint_rules.is_dated_entry("- **2026-06-19 → 2026-06-22 — Dana gives access.**"))
        self.assertFalse(lint_rules.is_dated_entry("- Through — Phase 1 runs to 2026-08-31"))

    def test_comms_verbs_are_own_tasks(self) -> None:
        self.assertTrue(lint_rules.is_own_task("Answer the client's redline with Morgan"))
        self.assertTrue(lint_rules.is_own_task("Tell Dana that the review is in progress"))
        self.assertFalse(lint_rules.is_own_task("Send Dana the monthly report"))

    def test_index_flags_long_cells_long_bullets_and_resolved_rows(self) -> None:
        text = ("| Loop | State | Owner | Home |\n|---|---|---|---|\n"
                f"| Nova refund | {'x' * 201} | Morgan | [[Nova]] |\n"
                "| \u2705 Acme fee: PAID | paid 2026-06-10 | Riley | [[Acme Protocol]] |\n"
                "| Acme renewal | unsigned at 2026-06-24 | you | [[Acme Protocol]] |\n\n"
                f"- {'y' * 300}\n- short open flag → [[Acme Protocol]]\n")
        out = lint_rules.index_offenders(text)
        self.assertEqual(len(out), 3)
        self.assertIn("cell is 201 chars", out[0])
        self.assertIn("resolved row still listed", out[1])
        self.assertIn("bullet is 302 chars", out[2])

    def test_untriaged_rows_age_past_the_limit(self) -> None:
        text = ("## Un-triaged (surfaced, not swept)\n\n| Channel | channel_id | Found | Disposition owed |\n"
                "|---|---|---|---|\n| `#old` | C1 | 2026-09-01 | Register or rule out. |\n"
                "| `#new` | C2 | 2026-09-15 | Register or rule out. |\n"
                "| — | — | — | None. |\n\n## Archived\n| `#x` | C3 | 2026-01-01 | — |\n")
        out = lint_rules.untriaged_aging(text, TODAY)
        self.assertEqual(len(out), 1)
        self.assertIn("`#old` (C1) found 2026-09-01, 21 days", out[0])

    def test_trial_file_past_its_review_date_is_flagged(self) -> None:
        texts = {
            "System/Task app.md": "---\nstatus: trial\nreview: 2026-09-15\n---\n# x\n",
            "System/Kept.md": "---\nstatus: on\nreview: 2026-09-15\n---\n# x\n",
            "System/Future.md": "---\nstatus: trial\nreview: 2026-10-01\n---\n# x\n",
            "System/Plain.md": "# no frontmatter\n",
        }
        out = lint_rules.overdue_reviews(texts, TODAY)
        self.assertEqual(len(out), 1)
        self.assertIn("`System/Task app.md`", out[0])
        self.assertIn("7 days ago", out[0])

    def test_brief_lines_over_the_cap_are_flagged(self) -> None:
        lines = ["> **Do this first:** answer Dana.", "> **Today:** " + "10:00 call · " * 30]
        out = lint_rules.brief_long_lines(lines, 280)
        self.assertEqual(len(out), 1)
        self.assertIn("**Today:**", out[0])


if __name__ == "__main__":
    unittest.main()
