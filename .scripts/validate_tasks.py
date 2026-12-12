#!/usr/bin/env python3
"""Read-only structural and semantic validation for the vault's Tasks.md.

Contract → System/Schemas.md "Tasks.md validator". The validator deliberately
never rewrites the task board. Structural failures exit non-zero; workflow
inconsistencies are warnings so they can be reviewed or fixed by the
task-writing run without a validator making judgment calls.

Usage:
    python3 .scripts/validate_tasks.py
    python3 .scripts/validate_tasks.py --file Tasks.md --date 2026-08-25
    python3 .scripts/validate_tasks.py --json
    python3 .scripts/validate_tasks.py --strict-warnings   # warnings also exit 1

Exit codes: 0 = no structural errors · 1 = errors (or warnings with
--strict-warnings) · 2 = invocation/file error.

Schema constants below (buckets, states, tags, empty marker, the context contract)
mirror System/Schemas.md "Task format + tags" — change them there first, then here.
"""

from __future__ import annotations

import argparse
import datetime as dt
import difflib
import json
import re
import sys
import unicodedata
from dataclasses import asdict, dataclass, field
from pathlib import Path


VAULT = Path(__file__).resolve().parent.parent
# Optional shared task identity across two board sections, e.g. {"Brand": "Parent"}.
CLIENT_ALIASES = {}
ALLOWED_BUCKETS = {
    "Overdue",
    "Today",
    "Tomorrow",
    "This Week",
    "Coming Up",
    "Backlog",
    "Waiting",
    "Paused",
}
EMPTY_MARKER = "No outstanding tasks"
# `## Brief` may head the Brief callout so it folds in Obsidian. Its lines are ignored.
BRIEF_HEADING = "Brief"
# `### Standup` heads a client's daily standup (Reporting.md): the team's message for
# the day, not a bucket. Its lines are skipped; a checkbox inside it is an error.
STANDUP_HEADING = "Standup"
ALLOWED_STATUSES = {" ", "/", ">", "x"}
ALLOWED_TAGS = {"waiting", "upsell", "deliverable"}
PRIORITY_MARKERS = ("⏫", "🔺", "🔼", "🔽", "⏬")
DATE_FIELDS = {
    "due": "📅",
    "scheduled": "⏳",
    "start": "🛫",
    "done": "✅",
}
CHECKS = {
    "structure": "client and bucket structure",
    "status": "canonical task statuses",
    "metadata": "date and recurrence metadata",
    "priority": "exactly one priority marker on an open task",
    "title": "task title length",
    "tags": "task tag catalogue",
    "waiting": "waiting-state contract",
    "deliverable": "#deliverable trackers stay [ ]",
    "bucket": "date/status bucket placement",
    "duplicates": "probable open-task duplicates",
    "context": "separate indented context bullets",
    "context_contract": "context bullet length, count and bold placement",
    "recurrence": "recurring occurrence continuity",
    "empty": "empty-client markers",
}

H2_RE = re.compile(r"^##\s+(.+?)\s*$")
H3_RE = re.compile(r"^###\s+(.+?)\s*$")
TASK_RE = re.compile(r"^- \[(.)\]\s+(.+?)\s*$")
NESTED_TASK_RE = re.compile(r"^(\s+)- \[(.)\]\s+(.+?)\s*$")
# Any list marker Obsidian Tasks reads as a checkbox (`-`, `*`, `+`, `1.`, `1)`), for the
# standup check: a hand-typed `* [ ]` there is still a phantom task.
ANY_CHECKBOX_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+\[.\](?:\s|$)")
TAG_RE = re.compile(r"(?<![\w/])#([A-Za-z][A-Za-z0-9_/-]*)")
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
METADATA_START_RE = re.compile(r"\s(?:⏫|🔺|🔼|🔽|⏬|📅|⏳|🛫|✅|❌|➕|🔁|🆔|⛔)")

# The context contract (System/Schemas.md "Task format + tags"). Context per task
# grew about fivefold over a few months under a prose-only rule, so length, count and
# bold placement are checked here.
# All three are warnings: a deliberate exception stays possible via a disposition.
CONTEXT_MAX_CHARS = 200
# Titles (System/Schemas.md "Task format + tags"): the title is what you read on the
# board and in a secondary task app, where no section heading surrounds it.
TITLE_MAX_CHARS = 100
CONTEXT_MAX_BULLETS = 2
BOLD_OPENS_WITHIN_WORDS = 2
CONTEXT_BULLET_RE = re.compile(r"^\s+-\s+(?!`)(.*)$")
ORIGIN_BULLET_RE = re.compile(r"^Since\b")
BOLD_SPAN_RE = re.compile(r"\*\*(.+?)\*\*", re.DOTALL)


@dataclass
class Finding:
    severity: str
    check: str
    code: str
    line: int
    message: str
    suggestion: str = ""


@dataclass
class Task:
    line: int
    status: str
    text: str
    client: str | None
    bucket: str | None
    body: list[tuple[int, str]] = field(default_factory=list)
    dates: dict[str, dt.date] = field(default_factory=dict)
    recurrence: str | None = None
    tags: set[str] = field(default_factory=set)

    @property
    def open(self) -> bool:
        return self.status in {" ", "/", ">"}


@dataclass
class Result:
    path: str
    as_of: str
    task_count: int
    passed: int
    warnings: list[Finding]
    errors: list[Finding]


class Validator:
    def __init__(self, path: Path, as_of: dt.date):
        self.path = path
        self.as_of = as_of
        self.lines = path.read_text(encoding="utf-8").splitlines()
        self.tasks: list[Task] = []
        self.findings: list[Finding] = []
        self.clients: dict[str, dict[str, object]] = {}

    def add(
        self,
        severity: str,
        check: str,
        code: str,
        line: int,
        message: str,
        suggestion: str = "",
    ) -> None:
        self.findings.append(Finding(severity, check, code, line, message, suggestion))

    def validate(self) -> Result:
        self._parse()
        if not self.clients or (not self.tasks and not all(c["empty"] for c in self.clients.values())):
            self.add("error", "structure", "EMPTY_BOARD", 1, "No recognizable task board.")
        for task in self.tasks:
            self._validate_task(task)
        self._validate_duplicates()
        self._validate_recurrence_continuity()
        self._validate_empty_markers()

        warnings = sorted(
            (f for f in self.findings if f.severity == "warning"),
            key=lambda f: (f.line, f.code),
        )
        errors = sorted(
            (f for f in self.findings if f.severity == "error"),
            key=lambda f: (f.line, f.code),
        )
        failed_checks = {f.check for f in self.findings}
        return Result(
            path=str(self.path),
            as_of=self.as_of.isoformat(),
            task_count=len(self.tasks),
            passed=len(CHECKS) - len(failed_checks),
            warnings=warnings,
            errors=errors,
        )

    def _parse(self) -> None:
        current_client: str | None = None
        current_bucket: str | None = None
        current_task: Task | None = None
        seen_clients: set[str] = set()
        in_standup = False

        for number, line in enumerate(self.lines, start=1):
            h2 = H2_RE.match(line)
            if h2 and not line.startswith("###"):
                in_standup = False
                current_task = None
                current_bucket = None
                if h2.group(1).strip() == BRIEF_HEADING:
                    # The Brief's own section, not a client: its callout lines are ignored.
                    current_client = None
                    continue
                current_client = h2.group(1).strip()
                if current_client in seen_clients:
                    self.add(
                        "error",
                        "structure",
                        "DUPLICATE_CLIENT",
                        number,
                        f"Client section `## {current_client}` appears more than once.",
                        "Merge the duplicate client sections.",
                    )
                seen_clients.add(current_client)
                self.clients.setdefault(
                    current_client,
                    {"line": number, "buckets": set(), "tasks": [], "empty": []},
                )
                continue

            h3 = H3_RE.match(line)
            if h3:
                current_task = None
                bucket = h3.group(1).strip()
                current_bucket = bucket
                in_standup = bucket == STANDUP_HEADING
                if in_standup and current_client is not None:
                    seen = self.clients[current_client]["buckets"]
                    assert isinstance(seen, set)
                    if seen & ALLOWED_BUCKETS:
                        self.add(
                            "warning",
                            "structure",
                            "STANDUP_PLACEMENT",
                            number,
                            f"`### Standup` under {current_client} sits below a task bucket.",
                            "Move the block to the top of the section, above the first bucket.",
                        )
                if current_client is None:
                    self.add(
                        "error",
                        "structure",
                        "BUCKET_WITHOUT_CLIENT",
                        number,
                        f"Bucket `### {bucket}` is outside a client section.",
                        "Place the bucket below a `## Client` heading.",
                    )
                    continue
                if bucket not in ALLOWED_BUCKETS and bucket not in (EMPTY_MARKER, STANDUP_HEADING):
                    self.add(
                        "error",
                        "structure",
                        "UNKNOWN_BUCKET",
                        number,
                        f"Unknown bucket `### {bucket}` under {current_client}.",
                        "Use Overdue, Today, Tomorrow, This Week, Coming Up, or Backlog.",
                    )
                buckets = self.clients[current_client]["buckets"]
                assert isinstance(buckets, set)
                if bucket in buckets:
                    self.add(
                        "error",
                        "structure",
                        "DUPLICATE_BUCKET",
                        number,
                        f"Bucket `### {bucket}` appears more than once under {current_client}.",
                        "Merge the duplicate buckets.",
                    )
                buckets.add(bucket)
                if bucket == EMPTY_MARKER:
                    empty = self.clients[current_client]["empty"]
                    assert isinstance(empty, list)
                    empty.append(number)
                continue

            if in_standup and line.strip().rstrip(".") == EMPTY_MARKER:
                # The empty marker belongs to the section, not to the team's message:
                # it ends the block and is counted below.
                in_standup = False
            if in_standup:
                if ANY_CHECKBOX_RE.match(line):
                    self.add(
                        "error",
                        "structure",
                        "STANDUP_CHECKBOX",
                        number,
                        "A checkbox sits inside a `### Standup` block.",
                        "Standup lines are plain bullets; keep tasks in the date buckets.",
                    )
                continue

            task_match = TASK_RE.match(line)
            if task_match:
                current_task = Task(
                    line=number,
                    status=task_match.group(1),
                    text=task_match.group(2),
                    client=current_client,
                    bucket=current_bucket,
                )
                self.tasks.append(current_task)
                if current_client is None:
                    self.add(
                        "error",
                        "structure",
                        "TASK_WITHOUT_CLIENT",
                        number,
                        "Task is outside a client section.",
                        "Place it below a `## Client` heading.",
                    )
                elif current_bucket not in ALLOWED_BUCKETS:
                    self.add(
                        "error",
                        "structure",
                        "TASK_WITHOUT_BUCKET",
                        number,
                        f"Task under {current_client} is not inside a valid date bucket.",
                        "Place it in an allowed `###` bucket.",
                    )
                else:
                    client_tasks = self.clients[current_client]["tasks"]
                    assert isinstance(client_tasks, list)
                    client_tasks.append(current_task)
                continue

            nested = NESTED_TASK_RE.match(line)
            if nested:
                self.add(
                    "warning",
                    "structure",
                    "NESTED_TASK",
                    number,
                    "Indented checkbox found; the canonical board expects root-level tasks.",
                    "Use a plain indented context bullet unless this is intentionally a subtask.",
                )

            if not nested and ANY_CHECKBOX_RE.match(line):
                self.add("error", "structure", "UNPARSED_CHECKBOX", number, "Use a root-level - [ ] task with a title.")
            if current_task is not None:
                current_task.body.append((number, line))

            if current_client is not None and line.strip().rstrip(".") == EMPTY_MARKER:
                empty = self.clients[current_client]["empty"]
                assert isinstance(empty, list)
                empty.append(number)

            if re.search(r"\S\s{4}-\s+", line):
                self.add(
                    "warning",
                    "context",
                    "JOINED_CONTEXT_BULLET",
                    number,
                    "An indented bullet appears joined to preceding text on the same line.",
                    "Move the appended note to its own `    - ` line.",
                )

    def _validate_task(self, task: Task) -> None:
        if task.status not in ALLOWED_STATUSES:
            self.add(
                "error",
                "status",
                "UNKNOWN_STATUS",
                task.line,
                f"Unsupported task status `[{task.status}]`.",
                "Use `[ ]`, `[/]`, `[>]`, or `[x]`.",
            )

        self._extract_dates(task)
        self._extract_recurrence(task)
        task.tags = {tag.lower() for tag in TAG_RE.findall(task.text)}

        priorities = [
            marker
            for marker in PRIORITY_MARKERS
            for _ in range(task.text.count(marker))
        ]
        if len(priorities) > 1:
            self.add(
                "warning",
                "priority",
                "MULTIPLE_PRIORITIES",
                task.line,
                f"Task has multiple priority markers: {' '.join(priorities)}.",
                "Keep exactly one priority marker.",
            )
        elif not priorities and task.open:
            # Every open task carries one level (🔺 p1 · ⏫ p2 · 🔼 p3 · 🔽 p4).
            self.add(
                "warning",
                "priority",
                "PRIORITY_MISSING",
                task.line,
                "Open task has no priority marker.",
                "Add one: 🔺 rare · ⏫ a missed date causes an issue · 🔼 most tasks · 🔽 added value.",
            )

        title = TAG_RE.sub("", METADATA_START_RE.split(task.text, maxsplit=1)[0]).strip()
        if task.open and len(title) > TITLE_MAX_CHARS:
            self.add(
                "warning",
                "title",
                "TITLE_TOO_LONG",
                task.line,
                f"Task title is {len(title)} characters; the cap is {TITLE_MAX_CHARS}.",
                "Keep the verb, the thing and the person; move the detail to bullet 1.",
            )

        unknown_tags = sorted(task.tags - ALLOWED_TAGS)
        if unknown_tags:
            rendered = ", ".join(f"#{tag}" for tag in unknown_tags)
            self.add(
                "warning",
                "tags",
                "TAG_DRIFT",
                task.line,
                f"Task uses tags outside the catalogue: {rendered}.",
                "Remove them or add them to `System/Schemas.md` through a schema update.",
            )

        if "deliverable" in task.tags and task.status in {"/", ">"}:
            self.add(
                "warning",
                "deliverable",
                "DELIVERABLE_STATE",
                task.line,
                f"`#deliverable` tracker carries `[{task.status}]`; trackers are `[ ]` only (awareness rows).",
                "Set the state to `[ ]` and record progress or the blocker in a context bullet.",
            )

        body = "\n".join(line for _, line in task.body if not line.strip().startswith("- `"))
        if task.open and not task.recurrence and not re.search(r"(?m)^ +-[ ]Since .+Source: .+", body):
            self.add(
                "warning",
                "context_contract",
                "ORIGIN_MISSING",
                task.line,
                "Add the original request, date and source.",
            )
        if task.recurrence:
            if re.search(
                r"\b(?:weekends?|sat(?:urday)?s?|sun(?:day)?s?)\b|every (?:\d+ )?days?\b|daily",
                task.recurrence,
                re.I,
            ) or (task.dates.get("due") and task.dates["due"].weekday() >= 5):
                self.add(
                    "error", "recurrence", "WEEKEND_RECURRENCE", task.line, "Recurring work belongs on weekdays."
                )
            if task.open and "due" not in task.dates:
                self.add(
                    "warning", "recurrence", "NEXT_DATE_MISSING", task.line, "Set next weekday or move to Paused."
                )
        if task.bucket == "Paused" and (task.dates or task.recurrence):
            self.add(
                "error", "bucket", "PAUSED_SCHEDULE", task.line, "Remove the active schedule from paused work."
            )
        if task.status == "/" and task.dates.get("due", self.as_of) > self.as_of:
            self.add("warning", "bucket", "FUTURE_ACTIVE", task.line, "Check whether work has actually started.")
        if task.open and task.bucket != "Paused" and ("deliverable" in task.tags or "waiting" in task.tags):
            if not re.search(r"Owner: (?:\[\[)?(?!TBD\b|Unknown\b)[A-Z][\w’-]+", body):
                self.add(
                    "warning", "waiting", "OWNER_MISSING", task.line, "Name the owner or the person finding one."
                )
            if "deliverable" in task.tags:
                review = re.search(r"Review: (\d{4}-\d{2}-\d{2})", body)
                try:
                    dt.date.fromisoformat(review[1] if review else "")
                except ValueError:
                    self.add(
                        "warning",
                        "deliverable",
                        "REVIEW_MISSING",
                        task.line,
                        "Give this tracker a real review date.",
                    )
            if "waiting" in task.tags and (task.status != ">" or "due" not in task.dates):
                self.add("warning","waiting","WAITING_FOLLOWUP",task.line,"Use [>] and a dated follow-up.")
        if task.status == ">":
            if "waiting" not in task.tags:
                self.add(
                    "warning",
                    "waiting",
                    "WAITING_TAG_MISSING",
                    task.line,
                    "`[>]` task is missing `#waiting`.",
                    "Add `#waiting` to the task line.",
                )
            body = "\n".join(line for _, line in task.body)
            if not re.search(
                r"\b(owner|waiting(?:\s+on)?|blocked(?:\s+by)?|blocker|owes|pending(?:\s+on|\s+from)?|needs(?:\s+to)?)\b",
                body,
                re.IGNORECASE,
            ):
                self.add(
                    "warning",
                    "waiting",
                    "BLOCKER_NOTE_MISSING",
                    task.line,
                    "`[>]` task has no recognizable blocker/owner note.",
                    "Add a context bullet naming who owns the next action and what is owed.",
                )

        if task.status == "x" and "done" not in task.dates:
            self.add(
                "warning",
                "metadata",
                "DONE_DATE_MISSING",
                task.line,
                "Completed task has no `✅ YYYY-MM-DD` date.",
                "Add the confirmed completion date before the done-sweep.",
            )
        if task.open and "done" in task.dates:
            self.add(
                "warning",
                "metadata",
                "DONE_DATE_ON_OPEN_TASK",
                task.line,
                "Open task still carries a completion date.",
                "Remove the done date or restore `[x]` if completion was intentional.",
            )

        expected = self._expected_bucket(task)
        if expected and task.bucket in ALLOWED_BUCKETS and task.bucket != expected:
            self.add(
                "warning",
                "bucket",
                "BUCKET_MISMATCH",
                task.line,
                f"Task is in `{task.bucket}` but its status/date resolves to `{expected}`.",
                f"Move it to `### {expected}` without changing its task text.",
            )

        self._validate_context_contract(task)

    def _validate_context_contract(self, task: Task) -> None:
        """Check the context contract on a task's plain (non-backtick) context bullets.

        Backtick bullets are the user's input channel and are exempt from all three
        checks. One-off tasks need an origin. Recurring tasks
        can omit context.
        """
        bullets: list[tuple[int, str]] = []
        for number, line in task.body:
            match = CONTEXT_BULLET_RE.match(line)
            if match is None:
                continue
            text = match.group(1).strip()
            if not text:
                continue
            bullets.append((number, text))

        if len(bullets) > CONTEXT_MAX_BULLETS:
            self.add(
                "warning",
                "context_contract",
                "CONTEXT_BULLET_COUNT",
                bullets[CONTEXT_MAX_BULLETS][0],
                f"Task carries {len(bullets)} context bullets; the contract allows "
                f"{CONTEXT_MAX_BULLETS} (state, then `Since <date> —` origin).",
                "Fold the new fact into the state bullet rather than appending a third.",
            )

        for number, text in bullets:
            if len(text) > CONTEXT_MAX_CHARS:
                self.add(
                    "warning",
                    "context_contract",
                    "CONTEXT_TOO_LONG",
                    number,
                    f"Context bullet is {len(text)} characters; the cap is "
                    f"{CONTEXT_MAX_CHARS} including the Source clause.",
                    "Move the detail to its canonical home (CLAUDE.md §13) and link to it.",
                )

            spans = BOLD_SPAN_RE.findall(text)
            is_origin = ORIGIN_BULLET_RE.match(text) is not None

            if len(spans) > 1:
                self.add(
                    "warning",
                    "context_contract",
                    "BOLD_PLACEMENT",
                    number,
                    f"Context bullet carries {len(spans)} bold spans; the contract wants "
                    "at most one.",
                    "Bold only the single fact that drives priority.",
                )
                continue

            # Bold is the scan layer for the state bullet. The `Since <date> —` origin
            # bullet is deliberately quiet, so it alone is exempt from both bold rules.
            if is_origin:
                continue

            if not spans:
                self.add(
                    "warning",
                    "context_contract",
                    "BOLD_PLACEMENT",
                    number,
                    "State bullet carries no bold span; it must open on the fact that "
                    "drives priority.",
                    "Bold the state and next move, or mark this bullet as the "
                    "`Since <date> —` origin.",
                )
                continue

            before = text[: text.index("**")]
            leading_words = len(before.split())
            if leading_words >= BOLD_OPENS_WITHIN_WORDS:
                self.add(
                    "warning",
                    "context_contract",
                    "BOLD_PLACEMENT",
                    number,
                    f"Bold span opens after {leading_words} words; the state bullet "
                    "must open on its bold, or after one leading word at most.",
                    "Move the date inside the sentence or onto the `Source:` clause.",
                )

    def _extract_dates(self, task: Task) -> None:
        for name, emoji in DATE_FIELDS.items():
            matches = re.findall(rf"{re.escape(emoji)}\s+(\S+)", task.text)
            if task.text.count(emoji) > 1:
                self.add(
                    "error",
                    "metadata",
                    "DUPLICATE_DATE_FIELD",
                    task.line,
                    f"Task contains `{emoji}` more than once.",
                    f"Keep one {name} date.",
                )
            if emoji in task.text and not matches:
                self.add(
                    "error",
                    "metadata",
                    "DATE_VALUE_MISSING",
                    task.line,
                    f"`{emoji}` is present without a date value.",
                    "Add a date in `YYYY-MM-DD` format.",
                )
                continue
            if not matches:
                continue
            value = matches[0]
            if not ISO_DATE_RE.match(value):
                self.add(
                    "error",
                    "metadata",
                    "INVALID_DATE",
                    task.line,
                    f"Invalid {name} date `{value}` after `{emoji}`.",
                    "Use `YYYY-MM-DD`.",
                )
                continue
            try:
                task.dates[name] = dt.date.fromisoformat(value)
            except ValueError:
                self.add(
                    "error",
                    "metadata",
                    "INVALID_DATE",
                    task.line,
                    f"Impossible {name} date `{value}` after `{emoji}`.",
                    "Use a real calendar date in `YYYY-MM-DD` format.",
                )

    def _extract_recurrence(self, task: Task) -> None:
        count = task.text.count("🔁")
        if count > 1:
            self.add(
                "error",
                "metadata",
                "DUPLICATE_RECURRENCE",
                task.line,
                "Task contains more than one recurrence marker.",
                "Keep one `🔁 <rule>` value.",
            )
        if not count:
            return
        after = task.text.split("🔁", 1)[1]
        rule = re.split(
            r"\s(?:⏫|🔺|🔼|🔽|⏬|📅|⏳|🛫|✅|❌|➕|🆔|⛔)",
            after,
            maxsplit=1,
        )[0]
        rule = rule.strip()
        if not rule:
            self.add(
                "error",
                "metadata",
                "RECURRENCE_RULE_MISSING",
                task.line,
                "Recurrence marker has no rule.",
                "Add a rule such as `🔁 every weekday`.",
            )
            return
        task.recurrence = rule

    def _expected_bucket(self, task: Task) -> str | None:
        if not task.open:
            return None
        if task.bucket == "Paused":
            return "Paused"
        if "deliverable" in task.tags:
            return "Backlog"
        if "waiting" in task.tags or task.status == ">":
            return "Waiting"

        happens = task.dates.get("due") or task.dates.get("scheduled") or task.dates.get("start")
        if happens is None:
            return "Backlog"

        if task.recurrence and re.match(r"every\s+(?:day|weekday)\b", task.recurrence, re.I):
            if happens <= self.as_of:
                return "Today"
        if happens < self.as_of:
            return "Overdue"
        if happens == self.as_of:
            return "Today"
        if happens == self.as_of + dt.timedelta(days=1):
            return "Tomorrow"
        week_end = self.as_of + dt.timedelta(days=6 - self.as_of.weekday())
        if happens <= week_end:
            return "This Week"
        return "Coming Up"

    def _validate_duplicates(self) -> None:
        open_tasks = [task for task in self.tasks if task.open]
        by_key: dict[tuple[str | None, str], list[Task]] = {}
        for task in open_tasks:
            key = (CLIENT_ALIASES.get(task.client, task.client), normalized_title(task.text))
            if key[1]:
                by_key.setdefault(key, []).append(task)
        seen_pairs: set[tuple[int, int]] = set()
        for (_, title), tasks in by_key.items():
            if len(tasks) < 2:
                continue
            first = tasks[0]
            for duplicate in tasks[1:]:
                seen_pairs.add((first.line, duplicate.line))
                self.add(
                    "warning",
                    "duplicates",
                    "DUPLICATE_OPEN_TASK",
                    duplicate.line,
                    f"Probable duplicate of line {first.line}: `{title}`.",
                    "Merge context into the existing task unless both are intentionally separate.",
                )

        # Catch near-identical titles after metadata is removed, but only inside the
        # same client and only when they share the opening verb. This keeps the check
        # high precision and avoids treating recurring completed/open pairs as dupes.
        for index, left in enumerate(open_tasks):
            left_title = normalized_title(left.text)
            for right in open_tasks[index + 1 :]:
                if left.client != right.client or (left.line, right.line) in seen_pairs:
                    continue
                right_title = normalized_title(right.text)
                if not left_title or not right_title:
                    continue
                if left_title.split()[0] != right_title.split()[0]:
                    continue
                ratio = difflib.SequenceMatcher(None, left_title, right_title).ratio()
                if ratio >= 0.94:
                    self.add(
                        "warning",
                        "duplicates",
                        "SIMILAR_OPEN_TASK",
                        right.line,
                        f"Title is {ratio:.0%} similar to open task on line {left.line}.",
                        "Check normalized verb + primary entity before keeping both.",
                    )

    def _validate_recurrence_continuity(self) -> None:
        open_recurring: dict[tuple[str | None, str], list[Task]] = {}
        for task in self.tasks:
            if task.open and task.recurrence:
                open_recurring.setdefault((task.client, normalized_title(task.text)), []).append(task)

        for task in self.tasks:
            if task.status != "x" or not task.recurrence:
                continue
            key = (task.client, normalized_title(task.text))
            successors = open_recurring.get(key, [])
            if not successors:
                self.add(
                    "warning",
                    "recurrence",
                    "NEXT_OCCURRENCE_MISSING",
                    task.line,
                    "Completed recurring task has no matching open next occurrence.",
                    "Use the Tasks plugin completion action or confirm the recurrence was intentionally stopped.",
                )
                continue
            if len(successors) > 1:
                self.add(
                    "warning",
                    "recurrence",
                    "MULTIPLE_NEXT_OCCURRENCES",
                    successors[1].line,
                    f"Completed recurring task on line {task.line} has multiple open next occurrences.",
                    "Keep exactly one next occurrence.",
                )

    def _validate_empty_markers(self) -> None:
        for client, state in self.clients.items():
            tasks = state["tasks"]
            empty = state["empty"]
            line = state["line"]
            assert isinstance(tasks, list)
            assert isinstance(empty, list)
            assert isinstance(line, int)
            if tasks and empty:
                self.add(
                    "warning",
                    "empty",
                    "FALSE_EMPTY_MARKER",
                    empty[0],
                    f"{client} says `{EMPTY_MARKER}` but contains {len(tasks)} task(s).",
                    "Remove the empty marker or move the tasks to the correct client.",
                )
            if not tasks and not empty:
                self.add(
                    "warning",
                    "empty",
                    "EMPTY_MARKER_MISSING",
                    line,
                    f"{client} has no tasks and no `{EMPTY_MARKER}` marker.",
                    "Add `No outstanding tasks.` below the client heading.",
                )


def normalized_title(text: str) -> str:
    """Return task description without Markdown or Tasks-plugin metadata."""
    description = METADATA_START_RE.split(text, maxsplit=1)[0]
    description = TAG_RE.sub("", description)
    description = re.sub(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", lambda m: m.group(2) or m.group(1), description)
    description = re.sub(r"[`*_~]", "", description)
    description = unicodedata.normalize("NFKC", description).lower()
    description = re.sub(r"[^\w]+", " ", description, flags=re.UNICODE)
    return " ".join(description.split())


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", default="Tasks.md", help="Task file, relative to the vault root by default.")
    parser.add_argument("--date", help="Validation date in YYYY-MM-DD; defaults to the local date.")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON.")
    parser.add_argument(
        "--strict-warnings",
        action="store_true",
        help="Exit non-zero when warnings exist as well as when structural errors exist.",
    )
    return parser.parse_args(argv)


def render_text(result: Result) -> str:
    output = [
        f"Tasks validation: {result.passed} passed · {len(result.warnings)} warnings · {len(result.errors)} errors",
        f"File: {result.path} · {result.task_count} tasks · as of {result.as_of}",
    ]
    for label, findings in (("Errors", result.errors), ("Warnings", result.warnings)):
        if not findings:
            continue
        output.extend(("", f"{label}:"))
        for finding in findings:
            output.append(
                f"- {finding.severity[0].upper()} {finding.code} {result.path}:{finding.line} — {finding.message}"
            )
            if finding.suggestion:
                output.append(f"  Fix: {finding.suggestion}")
    return "\n".join(output)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    path = Path(args.file)
    if not path.is_absolute():
        path = VAULT / path
    if not path.exists():
        print(f"Tasks validation error: file not found: {path}", file=sys.stderr)
        return 2
    try:
        as_of = dt.date.fromisoformat(args.date) if args.date else dt.date.today()
    except ValueError:
        print("Tasks validation error: --date must be YYYY-MM-DD", file=sys.stderr)
        return 2

    result = Validator(path, as_of).validate()
    if args.json:
        payload = asdict(result)
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        # Prefer a vault-relative path in human output.
        try:
            result.path = str(path.relative_to(VAULT))
        except ValueError:
            result.path = str(path)
        print(render_text(result))

    if result.errors or (args.strict_warnings and result.warnings):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
