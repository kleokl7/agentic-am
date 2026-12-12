"""Local rules for outcomes, workload and optional task app comparisons."""

from __future__ import annotations

import argparse
from collections import defaultdict
from datetime import date, timedelta
import json
from pathlib import Path
import re
import subprocess
import sys

from validate_tasks import Validator, normalized_title

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "System/State"
OPEN = {"open", "waiting", "unconfirmed", "partial", "prepared", "routed"}
PROOF = {
    "payment",
    "signed",
    "sent",
    "published",
    "approved",
    "activation",
    "answered",
    "decision",
    "verified",
}
CLOSED = {"resolved", "dropped"}
SETTINGS = json.loads((STATE / "settings.json").read_text())
INTERNAL = SETTINGS["internal"]
DAYS_OFF = json.loads((STATE / "calendar.json").read_text())["leave"]


def unique(pairs):
    result = {}
    for k, v in pairs:
        if k in result:
            raise ValueError("duplicate key " + k)
        result[k] = v
    return result


def load(name):
    return json.loads((STATE / (name + ".json")).read_text(), object_pairs_hook=unique)


def workday(d):
    return d.weekday() < 5 and not any(a <= d.isoformat() <= b for a, b in DAYS_OFF)


def next_workday(d):
    while not workday(d):
        d += timedelta(days=1)
    return d


def age(first, day):
    start = date.fromisoformat(first)
    return sum(
        workday(start + timedelta(days=i + 1)) for i in range((day - start).days)
    )


def valid_date(s):
    try:
        return date.fromisoformat(s).isoformat() == s
    except (ValueError, TypeError):
        return False


def previous(name):
    path = "System/State/" + name + ".json"
    if not subprocess.run(
        ["git", "cat-file", "-e", "HEAD:" + path], cwd=ROOT, capture_output=True
    ).returncode:
        return json.loads(
            subprocess.check_output(["git", "show", "HEAD:" + path], cwd=ROOT)
        )
    return None


def check_loops(loops, old, tasks):
    issues = []
    for k in old.keys() - loops.keys():
        issues.append(k + " disappeared without a disposition")
    for k, r in loops.items():

        def error(msg):
            issues.append(k + " — " + msg)

        prior = old.get(k, {})
        for field in ["client", "kind", "owner", "source", "item"]:
            if not str(r.get(field, "")).strip() or str(r[field]).lower() in {
                "unknown",
                "tbd",
                "none",
            }:
                error("missing " + field)
        for f in ["opened", "changed"] + (["deadline"] if "deadline" in r else []):
            if not valid_date(r.get(f)):
                error("bad " + f)
        if prior and (
            prior["opened"] != r.get("opened") or prior["source"] != r.get("source")
        ):
            error("origin changed")
        if (
            prior.get("deadline")
            and prior["deadline"] != r.get("deadline")
            and not r.get("rescheduled_by")
        ):
            error("missing evidence for changed deadline")
        if r.get("kind") not in {
            "question",
            "team",
            "decision",
            "security",
            "coverage",
            "delivery",
            "money",
            "contract",
        }:
            error("unsupported kind")
        if r.get("requires") and r["requires"] not in PROOF:
            error("unknown required milestone")
        if r.get("priority") not in range(1, 5):
            error("bad priority")
        if r.get("task") and r["task"] not in tasks:
            error("unknown task")
        if (
            prior.get("requires")
            and r.get("requires") != prior["requires"]
            and not r.get("rescheduled_by")
        ):
            error("required outcome changed without evidence")
        if (
            valid_date(r.get("changed"))
            and valid_date(r.get("opened"))
            and r["changed"] < r["opened"]
        ):
            error("progress predates the question")
        if r.get("status") in OPEN:
            if not valid_date(r.get("review")) or not workday(
                date.fromisoformat(r["review"])
            ):
                error("missing workday review")
            continue
        if r.get("status") not in CLOSED:
            error("unknown status")
            continue
        proof = r.get("proof", {})
        if (
            not proof.get("source")
            or not valid_date(proof.get("date"))
            or proof.get("kind") not in PROOF | {"waiver"}
        ):
            error("closure needs dated evidence")
        if r["status"] == "dropped":
            if (
                proof.get("kind") != "waiver"
                or not proof.get("by")
                or not proof.get("choice")
            ):
                error("explicit release required")
            continue
        required = r.get(
            "requires",
            {"question": "answered", "decision": "decision", "delivery": "sent"}.get(
                r.get("kind")
            ),
        )
        if required is None and r["kind"] == "money":
            required = "payment"
        if required is None and r["kind"] == "contract":
            required = "signed"
        if required and proof.get("kind") != required:
            error("need " + required)
        if (
            proof.get("kind") == "waiver"
            or proof.get("kind") == "decision"
            and not proof.get("choice")
        ):
            error("record the actual choice")
        if (
            valid_date(proof.get("date"))
            and valid_date(r.get("opened"))
            and proof["date"] < r["opened"]
        ):
            error("proof predates opening")
        if r.get("kind") == "question":
            if proof.get("answers") != r["source"] or not proof.get("answer"):
                error("reply must address this exact question")
        if re.fullmatch(
            r"(?i)(todoist|task app|tick|done|completed|(?:todoist|task app) completion)",
            proof.get("source", "").strip(),
        ):
            error("a tick cannot settle a commitment")
    sources = [
        (r.get("client"), r.get("source"))
        for r in loops.values()
        if r.get("kind") == "question"
    ]
    if len(sources) != len(set(sources)):
        issues.append("duplicate question source and part")
    return issues


def check_occurrences(events, tasks, old=()):
    seen = set()
    issues = []
    for e in events:
        pair = (e.get("task"), e.get("date"))
        if pair in seen or pair[0] not in tasks or not valid_date(pair[1]):
            issues.append(f"invalid or repeated occurrence {pair}")
        seen.add(pair)
        if e.get("type") not in {"action", "delivery"} or not e.get("source"):
            issues.append(f"missing classification or source {pair}")
        if e.get("type") == "action" and e.get("status") != "action complete":
            issues.append(f"invalid action state {pair}")
        if e.get("type") == "delivery":
            if e.get("status") in {"unconfirmed", "partial", "prepared"} and (
                not e.get("owner") or not valid_date(e.get("review"))
            ):
                issues.append(f"missing delivery review {pair}")
            if e.get("status") not in {
                "prepared",
                "unconfirmed",
                "partial",
                "sent",
                "published",
                "approved",
            }:
                issues.append(f"invalid delivery state {pair}")
            if e.get("status") in {"sent", "published", "approved"} and (
                e.get("source", "")
                .lower()
                .startswith(
                    ("todoist completion", "task app completion", "board completion")
                )
                or e.get("source", "").lower().strip() in {"done", "tick", "completed"}
                or not e.get("source")
            ):
                issues.append(f"delivery lacks evidence {pair}")
    for e in old:
        if (e["task"], e["date"]) not in seen:
            issues.append("lost occurrence " + e["task"])
    for key, t in tasks.items():
        if t["state"] not in ("open", "completed", "paused", "reference", "deleted"):
            issues.append("unknown task state " + key)
        if t["state"] == "deleted" and not t.get("deletion_event"):
            issues.append("unverified deletion " + key)
        if t["state"] == "paused" and not (
            t.get("resume_when") and t.get("rule") and t.get("date") is None
        ):
            issues.append("missing pause conditions " + key)
        if (
            t["state"] == "reference"
            and tasks.get(t.get("covered_by"), {}).get("state") != "open"
        ):
            issues.append("missing active routine " + key)
        if t["state"] == "completed" and (key, t.get("date")) not in seen:
            issues.append("missing exact completion " + key)
    return issues


def field_diff(base, local, remote):
    """Compare normalized snapshots. Absence never means permission to delete."""
    changes = []
    for key in sorted(set(base) | set(local) | set(remote)):
        if key not in local or key not in remote:
            if (
                base.get(key, {}).get("state") == "completed"
                and key not in local
                and key not in remote
            ):
                continue
            changes.append(
                [key, "presence", "verify activity", key in local, key in remote]
            )
            continue
        for f in (
            "title",
            "date",
            "rule",
            "labels",
            "priority",
            "state",
            "description_hash",
            "comment_ids",
        ):
            a, b, c = [s.get(key, {}).get(f) for s in (base, local, remote)]
            if b == c:
                continue
            op = "review both"
            if a == b and f in base.get(key, {}):
                op = "pull"
            elif (
                a == c
                and f in base.get(key, {})
                and f not in ("description_hash", "comment_ids")
            ):
                op = "push"
            changes.append([key, f, op, b, c])
    return changes


def board_state(v, tasks):
    observed = {}
    issues = []
    active = {
        k: t for k, t in tasks.items() if t["state"] in ("open", "paused", "reference")
    }
    lookup = {(t["client"], normalized_title(t["title"])): k for k, t in active.items()}
    for t in v.tasks:
        if not t.open:
            continue
        k = lookup.get((t.client, normalized_title(t.text)))
        if not k or k in observed:
            issues.append(f"unmapped or duplicate task at line {t.line}")
            continue
        snap = active[k]
        pr = next(
            (i + 1 for i, x in enumerate(("🔺", "⏫", "🔼", "🔽")) if x in t.text),
            4 if "⏬" in t.text else None,
        )
        labels = {
            l for l in snap["labels"] if l not in ("waiting", "deliverable", "upsell")
        } | (t.tags & {"waiting", "deliverable", "upsell"})
        title = re.split(
            r"\s(?:#(?:deliverable|waiting|upsell)\b|🔺|⏫|🔼|🔽|⏬|📅|🔁)",
            t.text,
            maxsplit=1,
        )[0].strip()
        observed[k] = dict(
            snap,
            title=title,
            priority=pr,
            labels=sorted(labels),
            date=t.dates.get("due").isoformat() if "due" in t.dates else None,
        )
        if t.bucket == "Paused":
            if snap["state"] not in ("paused", "reference"):
                issues.append("unexpected pause " + k)
        elif snap["state"] != "open" or snap.get("rule") != t.recurrence:
            issues.append("state or recurrence mismatch " + k)
        if observed[k] != snap:
            issues.append("metadata mismatch " + k)
    issues.extend("missing open task " + k for k in active.keys() - observed.keys())
    return issues


def audit(day):
    tasks = load("tasks")
    loops = load("commitments")
    events = load("occurrences")
    v = Validator(ROOT / "Tasks.md", day)
    result = v.validate()
    errors = [str(x.line) + " " + x.code for x in result.errors + result.warnings]
    errors += board_state(v, tasks) + check_loops(
        loops, previous("commitments") or {}, tasks
    )
    errors += check_occurrences(events, tasks, previous("occurrences") or [])
    known = {r["client"] for r in loops.values()}
    for client in known:
        if client not in v.clients and any(
            r["client"] == client and r["status"] in OPEN for r in loops.values()
        ):
            errors.append("missing client " + client)
    for k, old in (previous("tasks") or {}).items():
        cur = tasks.get(k)
        if not cur:
            errors.append("lost task identity " + k)
        elif (
            old.get("rule")
            and old.get("date") != cur.get("date")
            and cur["state"] == "open"
        ):
            if not any(
                e["task"] == k and e["date"] == old["date"] for e in events
            ) and not cur.get("move_source"):
                errors.append("missing recurring occurrence or reschedule " + k)
    for batch in ("legacy-deliveries", "legacy-questions"):
        errors += check_history(load(batch), loops, previous(batch) or [])
    return errors


def check_history(records, loops, previous_rows):
    errors = []
    ids = {r.get("id") for r in records}
    if None in ids or len(ids) != len(records):
        errors.append("missing or duplicate historical ID")
    if {r["id"] for r in previous_rows if "id" in r} - ids:
        errors.append("historical record disappeared")
    for row in records:
        status = row.get("status", row.get("state"))
        key = str(row.get("id"))
        ref = row.get("evidence")
        if not ref or not row.get("finding") or not valid_date(row.get("checked")):
            errors.append(key + " missing review evidence")
        if status == "duplicate":
            target = next((r for r in records if r.get("id") == ref), None)
            if (
                not target
                or target.get("status") == "duplicate"
                or target["client"] != row["client"]
            ):
                errors.append(key + " invalid duplicate reference")
        elif status == "linked":
            if ref not in loops or loops[ref]["client"] != row["client"]:
                errors.append(key + " invalid commitment link")
        elif status in ("partial", "open", "prepared", "unconfirmed"):
            if not row.get("owner") or not valid_date(row.get("review")):
                errors.append(key + " needs an owner and review date")
        elif status not in ("published", "answered"):
            errors.append(key + " unknown review status")
    return errors


def ranked(loops, day):
    def key(row):
        due = row.get("deadline", "9999")
        return (
            row["priority"],
            due > day.isoformat(),
            due,
            row["review"],
            row["opened"],
        )

    return sorted((r for r in loops.values() if r["status"] in OPEN), key=key)


def client_link(name):
    # Brackets around placeholders cannot be nested inside an Obsidian link.
    if name == INTERNAL or any(c in name for c in "[]"):
        return name
    return f"[[{name}/Deliverables/Deliverables\\|{name}]]"


def index(day):
    plan = next_workday(day)
    when = plan.isoformat()
    horizon = next_workday(plan + timedelta(days=7)).isoformat()
    rows = ranked(load("commitments"), plan)
    tasks = load("tasks")
    lines = [
        "# Work and follow-ups",
        "",
        f"last_refreshed: {day}",
        "",
        f"## Focus for {plan.strftime('%A, %B %d')}",
        "",
        "[[Tasks|Board]] · [[System/State/Open commitments|All commitments]] · [[System/State/Delivery review|Delivery evidence]] · [[System/State/Questions|Earlier questions]]",
        "",
    ]
    active = [
        t
        for t in tasks.values()
        if t["state"] == "open" and t.get("date") and t["date"] <= when
    ]
    obligations = {
        id(tasks[r["task"]]): r for r in reversed(rows) if r.get("task") in tasks
    }
    actions = sorted(
        [t for t in active if "waiting" not in t["labels"] and not t.get("rule")],
        key=lambda t: (
            t["priority"],
            obligations.get(id(t), {}).get("priority", 4),
            obligations.get(id(t), {}).get("deadline", "9999"),
            t["date"],
        ),
    )
    for i, t in enumerate(actions[:3], 1):
        lines.append(f"{i}. {t['title']} · {t['client']}")
    if len(actions) > 3:
        lines.append(
            f"\n{len(actions) - 3} more planned actions remain on the board. Check capacity before adding work."
        )
    due = sum(r["review"] <= when for r in rows)
    lines += [
        "",
        "## Deadlines and follow-ups",
        "",
        f"[[System/State/Open commitments|{due} records due for review by {when}]]. Related questions are grouped here.",
        "",
    ]
    focus = {id(t) for t in actions[:3]}
    shown = set()
    for r in rows:
        if r.get("deadline", "9999") <= horizon or (
            r["priority"] == 1 and r["review"] <= when
        ):
            if (
                r.get("task") in tasks
                and id(tasks[r["task"]]) in focus
                and r["kind"] == "delivery"
                and not r.get("deadline")
            ):
                continue
            label = r.get("group", r["item"])
            group = (r["client"], r["owner"], label, r.get("deadline"))
            if group not in shown:
                cutoff = f" · deadline {r['deadline']}" if r.get("deadline") else ""
                lines.append(f"- **{r['client']}** · {label} ({r['owner']}){cutoff}")
                shown.add(group)
    for title, group in [
        ("Waiting", [t for t in active if "waiting" in t["labels"]]),
        (
            "Routine",
            [t for t in active if t.get("rule") and "waiting" not in t["labels"]],
        ),
    ]:
        lines += ["", "## " + title, ""] + ["- " + t["title"] for t in group]
    replies = defaultdict(list)
    for r in rows:
        if (
            r["review"] <= when
            and r["priority"] > 1
            and r.get("deadline", "9999") > horizon
            and r["kind"]
            in (
                "question",
                "decision",
                "money",
                "contract",
                "team",
                "coverage",
                "security",
            )
            and not (r.get("task") in tasks and id(tasks[r["task"]]) in focus)
        ):
            replies[r["owner"]].append(r["client"] + " — " + r["item"])
    if replies:
        lines += ["", "## Checks by owner", ""]
        for owner, items in sorted(replies.items()):
            lines.append("- **" + owner + "**")
            lines.extend("  - " + item for item in items)
    lines += [
        "",
        "## Client risk",
        "",
        "Last relationship assessment and current open risks. A dash means no recorded flag.",
        "",
        "| Account | Relationship | Delivery | Commercial | Communication |",
        "|---|---|---|---|---|",
    ]
    from sweep import registry

    clients, _ = registry()
    for name in sorted(set(clients) - {INTERNAL}):
        path = ROOT / name / "Deliverables/Deliverables.md"
        m = re.search(
            r"^status: ([🟢🟡🔴]).*?last_assessed: ([0-9-]+)",
            path.read_text() if path.exists() else "",
            re.M,
        )
        health = " ".join(m.groups()) if m else "Unknown"

        def flag(kinds):
            subset = [r for r in rows if r["client"] == name and r["kind"] in kinds]
            if any(r["kind"] == "coverage" for r in subset):
                return "Unknown"
            if any(
                r["priority"] == 1 or r.get("deadline", "9999") < when for r in subset
            ):
                return "🔴"
            return "🟡" if subset else "—"

        lines.append(
            f"| {client_link(name)} | {health} | {flag(['delivery', 'team'])} | {flag(['money', 'contract'])} | {flag(['question', 'coverage'])} |"
        )
    return "\n".join(lines).rstrip() + "\n"


def commitments(day):
    rows = ranked(load("commitments"), day)
    lines = [
        "# Open commitments",
        "",
        f"{len(rows)} open records as of {day}. Review dates are internal checks. A deadline is a promise or external cutoff.",
        "",
        "[[System/Index|Return to focus]]",
    ]
    for section, kinds in [
        ("Money and terms", {"money", "contract"}),
        ("Unresolved questions and decisions", {"question", "decision"}),
        ("Handoffs and deliveries", {"team", "delivery"}),
        ("Access and coverage", {"coverage", "security"}),
    ]:
        group = [r for r in rows if r["kind"] in kinds]
        if not group:
            continue
        lines += [
            "",
            "## " + section,
            "",
            "| Client | Owner | Next check | Deadline | Outstanding |",
            "|---|---|---|---|---|",
        ]
        for r in group:
            name = r["client"]
            link = client_link(name)
            lines.append(
                f"| {link} | {r['owner']} | {r['review']} | {r.get('deadline', '—')} | {r['item']} |"
            )
    return "\n".join(lines).rstrip() + "\n"


def deliveries():
    tasks = load("tasks")
    lines = [
        "# Delivery review",
        "",
        "Only confirmed sent, published or approved events count toward the corresponding milestones.",
        "",
        "| Date | Client | Work | Status | Evidence |",
        "|---|---|---|---|---|",
    ]
    for e in sorted(load("occurrences"), key=lambda r: r["date"], reverse=True):
        t = tasks[e["task"]]
        if e["type"] == "delivery":
            follow = f" · {e['owner']} checks {e['review']}" if e.get("review") else ""
            lines.append(
                f"| {e['date']} | {t['client']} | {t['title']} | {e['status']} | {e['source']}{follow} |"
            )
    lines += [
        "",
        "## Historical delivery review",
        "",
        "Only verified publications enter totals. Match each row to its original delivery before counting it.",
        "",
    ]
    for e in load("legacy-deliveries"):
        follow = f" · {e['owner']} checks {e['review']}" if e.get("review") else ""
        lines += [
            f"- **{e['client']} · {e['date']} · {e['summary']}** ({e['state']}) — {e['finding']} {e['evidence']}{follow}"
        ]
    return "\n".join(lines).rstrip() + "\n"


def questions():
    rows = load("legacy-questions")
    lines = [
        "# Earlier questions",
        "",
        "Open and partial items need follow-up. Linked items are reviewed with the named commitment. Duplicates retain their original source. The review preserves the original wording in legacy-questions.json.",
        "",
    ]
    for status in ("open", "partial", "linked", "answered", "duplicate"):
        items = sorted(
            (r for r in rows if r["status"] == status),
            key=lambda r: (r.get("review", ""), r["client"], r["id"]),
        )
        if not items:
            continue
        lines += [f"## {status.title()} ({len(items)})", ""]
        for r in items:
            follow = f" · {r['owner']} checks {r['review']}" if r.get("review") else ""
            lines += [
                f"- **{r['id']} · {r['client']} · {r['opened']}** — {r['finding']} ({r['evidence']}){follow}"
            ]
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "mode",
        choices=[
            "audit",
            "views",
            "commitments",
            "index",
            "deliveries",
            "compare",
            "current",
            "questions",
        ],
    )
    p.add_argument("--date", type=date.fromisoformat, default=date.today())
    p.add_argument("--snapshots", nargs=2, type=Path)
    p.add_argument("--output", type=Path)
    a = p.parse_args()
    if a.mode == "views":
        if a.output is None or a.output.resolve().is_relative_to(ROOT):
            p.error("Provide a private overlay outside the workspace.")
        issues = audit(a.date)
        if issues:
            raise SystemExit("\n".join(issues))
        for path, body in {
            "Index.md": index(a.date),
            "State/Open commitments.md": commitments(a.date),
            "State/Questions.md": questions(),
            "State/Delivery review.md": deliveries(),
        }.items():
            dest = a.output / "System" / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(body)
        print("Generated four views.")
        sys.exit(0)
    if a.mode == "commitments":
        print(commitments(a.date), end="")
        sys.exit(0)
    if a.mode == "audit":
        issues = audit(a.date)
        print("\n".join(issues) or "Task identities, outcomes and occurrences checked.")
        sys.exit(bool(issues))
    elif a.mode == "questions":
        print(questions(), end="")
    elif a.mode == "current":
        rows = ranked(load("commitments"), a.date)
        for c in sorted({r["client"] for r in rows}):
            print("## " + c)
            if c != INTERNAL:
                path = ROOT / c / "Deliverables/Deliverables.md"
                text = path.read_text() if path.exists() else ""
                print(
                    text.partition("## Trajectory\n")[2].strip() or "Missing trajectory"
                )
            for r in rows:
                if (
                    r["review"] <= next_workday(a.date).isoformat()
                    or r["priority"] == 1
                ):
                    print("-", r["owner"], r["review"], r["item"])
        for key in ("legacy-questions", "legacy-deliveries", "occurrences"):
            due = [
                r
                for r in load(key)
                if r.get("review", "9999") <= str(a.date)
                and r.get("status", r.get("state"))
                in {"open", "needs review", "unconfirmed", "partial", "prepared"}
            ]
            if due:
                print(
                    key,
                    "due",
                    len(due),
                    "— check the linked evidence queue before closing the run.",
                )
    elif a.mode == "compare":
        if not a.snapshots:
            p.error("supply --snapshots local.json remote.json")
        diffs = field_diff(
            load("tasks"),
            *[json.loads(f.read_text(), object_pairs_hook=unique) for f in a.snapshots],
        )
        print(json.dumps(diffs, indent=2))
        sys.exit(bool(diffs))
    else:
        print(index(a.date) if a.mode == "index" else deliveries(), end="")
