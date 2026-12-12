"""Plan read windows, check merged evidence and emit the next checkpoint without mutating it."""

from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from collections import Counter
import argparse
import hashlib
import json
import re
import sys
import uuid

from workflow import ROOT, OPEN, age, audit, load, unique, valid_date


def table(name, heading):
    body = (ROOT / "System" / name).read_text().partition("## " + heading)[2]
    body = body.split("\n## ", 1)[0]
    return [
        [v.strip(" `*") for v in line.strip("|").split("|")]
        for line in body.splitlines()
        if line.startswith("| ")
    ][1:]


def registry():
    clients = {}
    for row in table("ClientRoster.md", "Active clients"):
        if not row[1].startswith(("active", "light")):
            continue
        limits = [
            None if x.strip() == "off" else int(x.strip()) for x in row[2].split("/")
        ]
        if len(limits) != 3:
            raise ValueError("Missing thresholds for " + row[0])
        if row[0] in clients:
            raise ValueError("Duplicate client " + row[0])
        clients[row[0]] = limits
    sources = {"inbox": "*", "meeting-notes": "*"}
    for key in load("settings")["sources"]:
        if not re.fullmatch(r"[a-z][a-z0-9-]*", key) or key == "task-app":
            raise ValueError("Invalid optional source " + key)
        sources[key] = "*"
    app = ROOT / "System/Task app.md"
    if app.exists() and re.search(r"(?m)^status: on *$", app.read_text()):
        sources["task-app"] = "*"

    seen = set()
    for heading, idx in [
        ("Agency-internal channels", 1),
        ("Per active client", 2),
        ("DMs (read by", 1),
    ]:
        for row in table("Surfaces.md", heading):
            if heading.startswith("DMs") and row[2] != "✓":
                continue
            channel = row[idx]
            if channel in ("C0XXXXXXXXX", "U0XXXXXXXXX"):
                continue
            if not re.fullmatch(r"[CUG][A-Z0-9]+", channel) or channel in seen:
                raise ValueError("Invalid or duplicate Slack row " + row[0])
            seen.add(channel)
            direct = idx == 2 and row[3].lower() in (
                "client",
                "private (slack connect)",
            )
            prefix = "client-slack:" if direct else "slack:"
            sources[prefix + channel] = row[0] if idx == 2 else "*"
    for row in table("Surfaces.md", "Telegram chats"):
        if row[3].lower().startswith("skip") or row[2] == "-100XXXXXXXXXX":
            continue
        key = "telegram:" + row[2]
        if not re.fullmatch(r"-?\d+", row[2]) or key in sources:
            raise ValueError("Invalid or duplicate chat " + row[0])
        sources[key] = row[0]
    if not clients or set(sources.values()) - {"*"} - set(clients):
        raise ValueError("Missing roster or source with unknown client")
    return clients, sources


def stamp(value):
    t = datetime.fromisoformat(value)
    if not t.tzinfo:
        raise ValueError("Timezone missing")
    return t


def fingerprint():
    files = ["Tasks.md", "System/Surfaces.md", "System/ClientRoster.md"] + [
        "System/State/" + f + ".json" for f in ("tasks", "commitments", "occurrences")
    ]
    files += [
        "System/State/calendar.json",
        "System/State/settings.json",
        "System/Task app.md",
        "System/State/checkpoint.json",
        "System/State/legacy-questions.json",
        "System/State/legacy-deliveries.json",
    ]
    return {
        p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest()
        if (ROOT / p).exists()
        else None
        for p in files
    }


def report_work(day, mode, last):
    """An earlier quick refresh cannot consume a standup or a weekly review."""
    done = last.get("reports", {}).get(str(day), {})
    required = []
    if mode in {"daily", "weekly"}:
        required.append("standup")
    if mode == "weekly":
        required.append("weekly")
    return {stage: "" for stage in required if stage not in done}


def plan(day, mode, last, now):
    clients, sources = registry()
    windows = {}
    for k in sources:
        initial = last.get("bootstrap") or (now - timedelta(days=7)).isoformat()
        base = stamp(last["through"].get(k, initial))
        start = base - timedelta(minutes=30)
        if k == "recorder":
            start = min(start, now - timedelta(days=7))
        if k.startswith("telegram:"):
            start = min(start, now - timedelta(days=2))
        windows[k] = start.isoformat()
    checks = {}
    for name, (silence, blocker, reply) in clients.items():
        checks[name] = {
            f"C{i}": {"status": "unknown", "evidence": ""}
            for i in range(1, 11)
            if (i != 3 or silence is not None) and (i != 9 or reply is not None)
        }
    template = {
        "status": "pending",
        "through": None,
        "evidence": "",
        "processed": False,
        "questions": None,
    }
    pushes = {}
    receipts = last.get("pushes", {})
    retry = set(last.get("pending_pushes", []))
    for row in table("Surfaces.md", "Client brain repos"):
        if row[3] in ("—", "off", "frozen"):
            continue
        if row[3] not in ("Mon, Wed, Fri", "every sync") or row[0] not in clients:
            raise ValueError("Check push schedule for " + row[0])
        if (
            not row[1]
            or row[1] == "none"
            or not row[2]
            or row[2] == "—"
            or "[" in row[1]
            or "[" in row[2]
        ):
            raise ValueError("Missing private destination for " + row[0])
        if row[3] == "every sync":
            pushes[row[0]] = None
            continue
        due = day.weekday() in (0, 2, 4) or row[0] in retry
        if (
            due
            and row[3] == "Mon, Wed, Fri"
            and receipts.get(row[0], {}).get("day") != str(day)
        ):
            pushes[row[0]] = None
    return dict(
        pushes=pushes,
        reports=report_work(day, mode, last),
        run=uuid.uuid4().hex,
        day=str(day),
        mode=mode,
        started=now.isoformat(),
        baseline=last.get("run"),
        inputs=fingerprint(),
        windows=windows,
        reads={k: template.copy() for k in sources},
        checks=checks,
        asks=[],
        dispositions={},
        issues={},
        stages={},
        verified=False,
    )


def source_ok(key, r, start, end):
    try:
        return (
            r["status"] == "ok"
            and r["processed"] is True
            and bool(r["evidence"].strip())
            and stamp(start) <= stamp(r["through"]) <= end
            and not r.get("partial")
            and (
                not key.startswith(("slack:", "client-slack:"))
                or (r.get("pages") is True and r.get("threads") is True)
            )
            and (not key.startswith("telegram:") or r.get("media_checked") is True)
        )
    except (KeyError, ValueError, TypeError, AttributeError):
        return False


def compare_issues(prior, issues, day):
    changed = []
    for k, v in issues.items():
        old = prior.get(k)
        deadline = v.get("deadline")
        previous_day = old.get("assessed_on") if old else None
        crossed = False
        if valid_date(deadline) and valid_date(previous_day):
            crossed = any(
                (date.fromisoformat(deadline) - day).days
                <= n
                < (date.fromisoformat(deadline) - date.fromisoformat(previous_day)).days
                for n in (14, 7, 2, 0)
            )
        if (
            crossed
            or not old
            or any(
                v.get(f) != old.get(f)
                for f in ("severity", "fact", "deadline", "owner", "status")
            )
            or (
                v.get("review")
                and v["review"] <= str(day)
                and v.get("review") != old.get("alerted_for")
            )
        ):
            changed.append(k)
    return changed


def verify(run, last, loops, end, clients=None, sources=None):
    from_registry = clients is None
    if from_registry:
        clients, sources = registry()
    gaps = []
    if run["mode"] not in ("quick", "daily", "weekly"):
        raise ValueError("Unknown sync mode")
    if run["baseline"] != last.get("run") or run["run"] == last.get("run"):
        raise ValueError("Stale or replayed run")
    day = date.fromisoformat(run["day"])
    template = (
        plan(day, run["mode"], last, stamp(run["started"])) if from_registry else run
    )
    expected = template["windows"]
    if set(run["reads"]) - set(sources):
        raise ValueError("Unexpected sources in read manifest")
    if run["windows"] != expected:
        raise ValueError("Window changed after preflight")
    next_state = dict(last, through=dict(last["through"]), run=run["run"])
    if not next_state.get("bootstrap"):
        next_state["bootstrap"] = (
            stamp(run["started"]) - timedelta(days=7)
        ).isoformat()
    failed = set()
    for key, owner in sources.items():
        r = run["reads"].get(key, {})
        old = last["through"].get(key) or last.get("bootstrap") or run["windows"][key]
        if not source_ok(key, r, run["windows"][key], end) or stamp(
            r["through"]
        ) < stamp(old):
            failed.update(clients if owner == "*" else [owner])
            gaps.append("incomplete " + key)
        else:
            next_state["through"][key] = r["through"]
    next_state["pushes"] = dict(last.get("pushes", {}))
    next_state["pending_pushes"] = []
    for client in template.get("pushes", {}):
        rev = run.get("pushes", {}).get(client)
        if isinstance(rev, str) and re.fullmatch(r"[0-9a-f]{7,64}", rev):
            next_state["pushes"][client] = {"day": str(day), "commit": rev}
        else:
            failed.add(client)
            next_state["pending_pushes"].append(client)
            gaps.append("incomplete push " + client)
    # Only the source and destination failures above permit a partial checkpoint.
    transport_gaps = len(gaps)
    reports = report_work(day, run["mode"], last)
    for stage in reports:
        ref = run.get("reports", {}).get(stage)
        if not isinstance(ref, str) or not ref.strip():
            gaps.append("missing report evidence " + stage)
        else:
            reports[stage] = ref
    # Retain earlier dates when preparing a report ahead of time.
    if reports and not transport_gaps:
        history = dict(last.get("reports", {}))
        history[str(day)] = {**history.get(str(day), {}), **reports}
        next_state["reports"] = {k: history[k] for k in sorted(history)[-14:]}
    extracted = set()
    for source in sources:
        row = run["reads"].get(source, {})
        if row.get("status") == "ok" and not isinstance(row.get("questions"), list):
            gaps.append("missing source question list " + source)
        extracted.update(row.get("questions") or [])
    actual = set(run["asks"])
    if actual != extracted:
        gaps.append("question inventory differs from source lists")
    if len(actual) != len(run["asks"]):
        gaps.append("duplicate question keys")
    for k in actual:
        if (
            k not in loops
            or loops[k]["kind"] != "question"
            or run["dispositions"].get(k) != loops[k]["status"]
        ):
            gaps.append("missing question disposition " + k)
    counts = Counter()
    matrix = {}
    for client, (silence, blocker, reply) in clients.items():
        row = run["checks"].get(client, {})
        matrix[client] = {}
        items = [
            r for r in loops.values() if r["client"] == client and r["status"] in OPEN
        ]
        direct = any(
            v == client and k.startswith(("telegram:", "client-slack:"))
            for k, v in sources.items()
        )
        for i in range(1, 11):
            if (i == 3 and silence is None) or (i == 9 and reply is None):
                continue
            key = f"C{i}"
            cell = row.get(key, {})
            status = cell.get("status")
            reason = cell.get("evidence", "").strip()
            if status not in ("clear", "trip", "unknown") or not reason:
                status = "unknown"
                gaps.append(f"{client} {key} evidence missing")
            if client in failed and i != 10 and status == "clear":
                status = "unknown"
                reason = "Incomplete evidence"
            if i in (3, 9) and (not direct or client in failed):
                status = "unknown"
                reason = "Client contact coverage incomplete"
            if i == 10 and (client in failed or (reply and not direct)):
                status = "trip"
                reason = "Missing source or direct contact route"
            if status == "clear":
                if i == 9 and any(
                    r["kind"] == "question" and age(r["opened"], day) > reply
                    for r in items
                ):
                    gaps.append(client + " stale unanswered question scored clear")
                if i == 2 and any(
                    r["kind"] == "money" and r.get("deadline", "9999") <= str(day)
                    for r in items
                ):
                    gaps.append(client + " past-due money scored clear")
                if i == 1 and any(r.get("deadline", "9999") <= str(day) for r in items):
                    gaps.append(client + " past date scored clear")
                if (
                    i == 4
                    and blocker
                    and any(
                        r["status"] in ("waiting", "routed")
                        and age(r["opened"], day) > blocker
                        for r in items
                    )
                ):
                    gaps.append(client + " aged blocker scored clear")
            if (
                status == "trip"
                and i != 10
                and not any(
                    r.get("client") == client and key in r.get("checks", [])
                    for r in run["issues"].values()
                )
            ):
                gaps.append(client + " " + key + " needs an issue ID")
            counts[status] += 1
            matrix[client][key] = [status, reason]
    for k, v in run["issues"].items():
        if not all(
            v.get(f) for f in ("client", "fact", "severity", "owner", "checks")
        ) or not valid_date(v.get("review")):
            gaps.append("incomplete issue " + k)
    for k in set(last.get("issues", {})) - set(run["issues"]):
        if not run.get("resolved", {}).get(k):
            gaps.append("unexplained alarm removal " + k)
    new = compare_issues(last.get("issues", {}), run["issues"], day)
    next_state["issues"] = {k: dict(v) for k, v in run["issues"].items()}
    next_state["coverage"] = {
        "day": str(day),
        "mode": run["mode"],
        "matrix": matrix,
        "stages": run["stages"],
    }
    for k, r in next_state["issues"].items():
        r["assessed_on"] = str(day)
        if r.get("review", "9999") <= str(day):
            r["alerted_for"] = r["review"]
    total = sum(counts.values())
    checked = total - counts["unknown"]
    if run["verified"] is not True:
        gaps.append("writes and read-back pending")
    if len(gaps) > transport_gaps:
        # Invalid merges are replayed. A failed read alone holds just that source.
        next_state = last
    coverage = (
        f"Checked {len(clients) - len(failed)} of {len(clients)} clients, "
        f"{checked} of {total} conditions. {counts['unknown']} unverifiable."
    )
    if next_state is not last:
        next_state["coverage"]["summary"] = coverage
    return dict(
        coverage=coverage,
        matrix=matrix,
        new=new,
        carried=sorted(set(run["issues"]) - set(new)),
        gaps=gaps,
        next=next_state,
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=["plan", "verify", "check-base", "stage"])
    p.add_argument("file", nargs="?", type=Path)
    p.add_argument("--stage")
    p.add_argument("--mode", choices=["quick", "daily", "weekly"], default="daily")
    p.add_argument("--date", type=date.fromisoformat, default=date.today())
    a = p.parse_args()
    last = load("checkpoint")
    now = datetime.now(timezone.utc)
    failed = False
    if a.action == "plan":
        data = plan(a.date, a.mode, last, now)
    else:
        if not a.file:
            p.error("provide manifest")
        run = json.loads(a.file.read_text(), object_pairs_hook=unique)
        if a.action == "stage":
            if not a.stage:
                p.error("provide --stage name")
            run["stages"][a.stage] = round(
                (now - stamp(run["started"])).total_seconds(), 1
            )
            data = run
        elif a.action == "check-base":
            if run["inputs"] != fingerprint() or run["baseline"] != last.get("run"):
                raise SystemExit("Inputs changed. Reconcile the new edits first.")
            return
        else:
            issues = audit(date.fromisoformat(run["day"]))
            if issues:
                raise SystemExit("\n".join(issues))
            data = verify(run, last, load("commitments"), now)
            failed = bool(data["gaps"])
    print(json.dumps(data, indent=2, ensure_ascii=False))
    sys.exit(failed)


if __name__ == "__main__":
    main()
