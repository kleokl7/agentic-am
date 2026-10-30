#!/usr/bin/env python3
"""Standup sources: content-calendar cards and pipeline report links for one date.

OPTIONAL module. Read-only. Prints JSON that the sync turns into each client's
`### Standup` block (CLAUDE.md §7a, Templates "The Standup"). The registry is the
`## Standup sources` section of System/Surfaces.md: the board URL, the token file,
and one row per calendar project or pipeline (Kind `calendar`, or `newsroom` /
`pipeline` for an automated daily report that writes a last-ping state file).
The calendar token is read from $BOARD_API_TOKEN or the token file and is never
printed. Nothing is ever written to the calendar.

The API shape is the content-calendar board's: `GET <board>/api/board?thumbs=link`
with `Authorization: Bearer <token>` answers
    {"projects": [{"id", "name", "archived",
                   "activations": [{"id", "date", "type", "title", "body", "position",
                                    "meta": {"status": {"copy"|"design"|"status": "open"|"progress"|"ready"},
                                             "published"}}]}]}
and a card opens at `<board>/p/<project_id>/a/<card_id>`. For another calendar tool,
adapt `fetch_board()` (the request) and `card_entry()` / `status_words()` (the card
fields); the rest of the script and the standup rules stay the same. A pipeline's
ping file is JSON: {"stamp": "YYYY-MM-DD…", "link": "<the day's report>",
"latest": "<optional: the address that always opens the newest report>"}.

Placeholder rows (a ref or board URL holding `[…]`, `<…>` or an `.example` host, as
the template ships them) are skipped: an unconfigured module is not a failed read.

Usage:
    python3 .scripts/standup.py                          # today
    python3 .scripts/standup.py --date 2026-06-24
    python3 .scripts/standup.py --board-file board.json  # offline, tests

Exit codes: 0 the sources were read · 2 bad arguments or an unreadable registry
(nothing printed) · 3 the calendar read failed (the JSON still prints, with
calendar.state "failed", so the standup can be written from the cadence lines) ·
4 the module is not configured (placeholders only; the JSON prints with
calendar.state "unconfigured" and the standup comes from the cadence lines).
"""

from __future__ import annotations

import argparse
import datetime as dt
import http.client
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
SECTION = "## Standup sources"
TOKEN_VAR = "BOARD_API_TOKEN"
TIMEOUT_SECONDS = 60
# Cards this many days either side of the date come back as `nearby`, with their date,
# so a deliverable in progress can link its own card when the card sits on another day.
NEARBY_DAYS = 14
KINDS = ("calendar", "newsroom", "pipeline")   # `pipeline` reads like `newsroom`

# Card type -> the standup's scope label (Templates "The Standup").
TYPE_LABELS = {
    "post": "Social",
    "announcement": "Social",
    "pr": "PR",
    "kol": "KOL",
    "growth": "Growth",
    "strategy": "Strategy",
}
# The board's own words for each state: `open` is "Idea", except on the design
# track, where it is "Needed".
STATE_WORDS = {"open": "idea", "progress": "in progress", "ready": "ready"}
URL_RE = re.compile(r"https?://[^\s<>()\[\]\"'`]+")
TOKEN_CLAUSE_RE = re.compile(r"token:\s*`([^`]+)`\s+in\s+`([^`]+)`")
# A growth card is an SEO article when its title says so: "SEO: …" or "[BLOG] …".
SEO_TITLE_RE = re.compile(r"^\s*(?:seo\b|\[blog\])", re.I)
# An "X article: …" card is a long-form article on X and fills the article line whatever
# its type.
X_ARTICLE_TITLE_RE = re.compile(r"^\s*x\s+article\b", re.I)
# When a ping carries no `latest`, a report link of the shape `<site>/n/<key>/r/<stamp>`
# gives it: `<site>/n/<key>` opens the newest report, the link to use before the day's
# report is out.
REPORT_LINK_RE = re.compile(r"^(https?://[^/\s]+/n/[^/\s]+)/r/[^/\s]+/?$")
LOOPBACK_HOSTS = ("127.0.0.1", "localhost", "::1")
# A value the template ships unfilled: `[calendar-project-id]`, `<board>`, `*.example`.
PLACEHOLDER_RE = re.compile(r"[\[\]<>]|\.example(?:[/:]|$)", re.I)


class RegistryError(Exception):
    """The Standup sources section is missing or has no usable rows."""


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """Never follow a redirect: urllib would carry the bearer token to the new origin."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: D102
        return None


_OPENER = urllib.request.build_opener(_NoRedirect)


def read_registry(path: Path) -> dict:
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        raise RegistryError(f"cannot read {path} ({exc.strerror})") from None
    start = next((i for i, ln in enumerate(lines) if ln.startswith(SECTION)), None)
    if start is None:
        raise RegistryError(f"no `{SECTION}` section in {path}")
    board, token_file, rows = None, None, []
    for ln in lines[start + 1:]:
        if ln.startswith("## "):
            break
        if ln.startswith("- Board:"):
            urls = [v for v in re.findall(r"`([^`]+)`", ln) if v.startswith("http")]
            board = urls[0].rstrip("/") if urls else None
            # The token file is named by its clause, `token: `VAR` in `<path>``, not
            # guessed from its name: a path without ".env" in it is still the file.
            clause = TOKEN_CLAUSE_RE.search(ln)
            if clause and clause.group(1) != TOKEN_VAR:
                raise RegistryError(f"the Board line names token `{clause.group(1)}`, "
                                    f"but the script reads {TOKEN_VAR}")
            token_file = clause.group(2) if clause else None
            continue
        if ln.startswith("|"):
            cells = [c.strip().strip("`") for c in ln.strip().strip("|").split("|")]
            if len(cells) == 4 and cells[2] in KINDS:
                rows.append({"client": cells[0], "name": cells[1], "kind": cells[2], "ref": cells[3]})
    for row in rows:
        if row["kind"] == "pipeline":
            row["kind"] = "newsroom"
    placeholders = [r for r in rows if is_placeholder(r["ref"])]
    rows = [r for r in rows if not is_placeholder(r["ref"])]
    if board and is_placeholder(board):
        board = None
    if not rows and placeholders:
        # The shipped template: the module is there, but nothing is filled in yet.
        return {"board": board, "token_file": token_file, "rows": [], "placeholders": placeholders}
    if not board and any(r["kind"] == "calendar" for r in rows):
        raise RegistryError("calendar rows but no board URL on the `- Board:` line")
    if not rows:
        raise RegistryError("no calendar or newsroom rows")
    return {"board": board, "token_file": token_file, "rows": rows, "placeholders": placeholders}


def is_placeholder(value: str) -> bool:
    return bool(PLACEHOLDER_RE.search(value or ""))


def read_token(token_file: str | None) -> str | None:
    if os.environ.get(TOKEN_VAR):
        return os.environ[TOKEN_VAR]
    if not token_file:
        return None
    try:
        text = Path(os.path.expanduser(token_file)).read_text(encoding="utf-8")
    except OSError:
        return None
    for ln in text.splitlines():
        ln = ln.strip()
        if ln.startswith("export "):
            ln = ln[len("export "):].strip()
        if ln.startswith(TOKEN_VAR + "="):
            value = ln.split("=", 1)[1].strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            return value or None
    return None


def fetch_board(board: str, token: str | None) -> dict:
    """GET the whole board. Every error names the failure, never the token."""
    if not token:
        raise RuntimeError(f"no {TOKEN_VAR} in the environment or the token file")
    parts = urllib.parse.urlsplit(board)
    if parts.scheme != "https" and parts.hostname not in LOOPBACK_HOSTS:
        raise RuntimeError("the board URL must be https: the token is never sent over plain http")
    request = urllib.request.Request(
        f"{board}/api/board?thumbs=link",
        headers={"Authorization": f"Bearer {token}", "User-Agent": "agentic-am-standup"},
    )
    try:
        with _OPENER.open(request, timeout=TIMEOUT_SECONDS) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"the board answered HTTP {exc.code}") from None
    except urllib.error.URLError as exc:
        raise RuntimeError(f"the board is unreachable ({exc.reason})") from None
    except TimeoutError:
        raise RuntimeError(f"the board did not answer within {TIMEOUT_SECONDS}s") from None
    except (http.client.HTTPException, OSError) as exc:
        raise RuntimeError(f"the board read broke off ({exc.__class__.__name__})") from None
    except ValueError:
        raise RuntimeError("the board answered with something that is not JSON") from None


def status_words(card: dict) -> str:
    status = (card.get("meta") or {}).get("status")
    if not isinstance(status, dict):
        return ""
    words = []
    for track in ("copy", "design", "status"):
        state = status.get(track)
        if state not in STATE_WORDS:
            continue
        word = "needed" if track == "design" and state == "open" else STATE_WORDS[state]
        words.append(word if track == "status" else f"{track} {word}")
    return ", ".join(words)


def label_for(card: dict) -> str:
    title = str(card.get("title", ""))
    if X_ARTICLE_TITLE_RE.match(title):
        return "SEO"
    if card.get("type") == "growth" and SEO_TITLE_RE.match(title):
        return "SEO"
    return TYPE_LABELS.get(card.get("type"), "Other")


def links_in(body: str) -> list[str]:
    found = []
    for url in URL_RE.findall(body or ""):
        url = url.rstrip(".,;:!?")
        if url not in found:
            found.append(url)
    return found


def _quoted(value: object) -> str:
    return urllib.parse.quote(str(value), safe="")


def card_entry(board: str, project: dict, card: dict) -> dict:
    meta = card.get("meta") or {}
    return {
        "project": project.get("name"),
        "id": card.get("id"),
        "type": card.get("type"),
        "label": label_for(card),
        "title": str(card.get("title", "")).strip(),
        "status": status_words(card),
        "published": bool(meta.get("published") or meta.get("results")),
        "link": f"{board}/p/{_quoted(project.get('id'))}/a/{_quoted(card.get('id'))}",
        "body_links": links_in(card.get("body", "")),
    }


def _days_from(value: object, day: dt.date) -> int | None:
    try:
        return (dt.date.fromisoformat(str(value)) - day).days
    except ValueError:
        return None


def read_newsroom(ref: str, day: dt.date) -> dict:
    """The day's report link when the last ping is the day's; otherwise only `latest`,
    the address that always opens the newest report."""
    path = Path(os.path.expanduser(ref))
    if not path.exists():
        return {"state": "missing", "stamp": None, "link": None, "latest": None}
    try:
        ping = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"state": "failed", "stamp": None, "link": None, "latest": None}
    if not isinstance(ping, dict):
        return {"state": "failed", "stamp": None, "link": None, "latest": None}
    stamp = str(ping.get("stamp") or "")
    link = str(ping.get("link") or "")
    report = REPORT_LINK_RE.match(link)
    latest = str(ping.get("latest") or "") or (report.group(1) if report else None)
    if stamp.startswith(day.isoformat()) and link:
        return {"state": "ok", "stamp": stamp, "link": link, "latest": latest}
    return {"state": "stale", "stamp": stamp or None, "link": None, "latest": latest}


def _previous_weekday(day: dt.date) -> dt.date:
    before = day - dt.timedelta(days=1)
    while before.weekday() >= 5:
        before -= dt.timedelta(days=1)
    return before


def newsroom_problem(news: dict, day: dt.date) -> str | None:
    """A ping that is gone, unreadable, or older than the previous weekday is a problem.
    A stamp from the previous weekday is the normal state before the day's run."""
    if news["state"] in ("missing", "failed"):
        return f"newsroom {news['name']}: the ping file is {news['state']}"
    if news["state"] == "stale":
        stamp_day = _days_from(str(news["stamp"] or "")[:10], day)
        if stamp_day is None or day + dt.timedelta(days=stamp_day) < _previous_weekday(day):
            return f"newsroom {news['name']}: no report since {news['stamp'] or 'ever'}"
    return None


def build(registry: dict, board_data: dict | None, day: dt.date, error: str | None) -> dict:
    board = registry["board"]
    projects = {p.get("id"): p for p in (board_data or {}).get("projects", []) if isinstance(p, dict)}
    calendar_rows = [r for r in registry["rows"] if r["kind"] == "calendar"]
    state = "unconfigured" if not board or not calendar_rows else ("failed" if error else "ok")
    result = {
        "date": day.isoformat(),
        "weekday": day.strftime("%a"),
        "board": board,
        "calendar": {"state": state, "error": error},
        "clients": {},
        "problems": [],
        "skipped_placeholders": len(registry.get("placeholders", [])),
    }
    for row in registry["rows"]:
        client = result["clients"].setdefault(
            row["client"], {"projects": [], "cards": [], "nearby": [], "newsrooms": []})
        if row["kind"] == "newsroom":
            news = {"name": row["name"], **read_newsroom(row["ref"], day)}
            client["newsrooms"].append(news)
            problem = newsroom_problem(news, day)
            if problem:
                result["problems"].append(f"{row['client']}: {problem}")
            continue
        project = projects.get(row["ref"])
        client["projects"].append({
            "name": row["name"],
            "id": row["ref"],
            "found": None if error else project is not None,
            "archived": bool(project and project.get("archived")),
        })
        if error:
            continue
        if project is None:
            result["problems"].append(
                f"{row['client']}: calendar project {row['name']} ({row['ref']}) is not on the board")
            continue
        if project.get("archived"):
            result["problems"].append(f"{row['client']}: calendar project {row['name']} is archived on the board")
        if project.get("name") != row["name"]:
            # Cadence lines name the registry's project, so a rename must not pass quietly.
            result["problems"].append(
                f"{row['client']}: calendar project {row['name']} ({row['ref']}) is now named "
                f"{project.get('name')!r} on the board; update Surfaces and the cadence lines")
        activations = [a for a in project.get("activations", []) if isinstance(a, dict)]
        cards = [a for a in activations if a.get("date") == day.isoformat()]
        cards.sort(key=lambda a: (a.get("position") or 0, str(a.get("id"))))
        client["cards"].extend({**card_entry(board, project, a), "source": row["name"]} for a in cards)
        nearby = [a for a in activations
                  if (offset := _days_from(a.get("date"), day)) is not None and 0 < abs(offset) <= NEARBY_DAYS]
        nearby.sort(key=lambda a: (str(a.get("date")), a.get("position") or 0, str(a.get("id"))))
        client["nearby"].extend(
            {"date": a.get("date"), **card_entry(board, project, a), "source": row["name"]} for a in nearby)
    # Live board projects with no registry row, for the Friday registry confirmation
    # (Surfaces "Standup sources"); empty when the calendar read failed.
    registered = {row["ref"] for row in registry["rows"] if row["kind"] == "calendar"}
    result["unregistered"] = sorted(
        str(p.get("name")) for pid, p in projects.items() if pid not in registered and not p.get("archived"))
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Content-calendar cards and pipeline report links for one date (read-only).")
    parser.add_argument("--date", help="YYYY-MM-DD; default today")
    parser.add_argument("--surfaces", default=str(VAULT / "System" / "Surfaces.md"), help="the registry file")
    parser.add_argument("--board-file", help="read the board JSON from this file instead of the API")
    args = parser.parse_args(argv)
    try:
        day = dt.date.fromisoformat(args.date) if args.date else dt.date.today()
    except ValueError:
        print(f"standup: --date must be YYYY-MM-DD, not {args.date!r}", file=sys.stderr)
        return 2
    try:
        registry = read_registry(Path(args.surfaces))
    except RegistryError as exc:
        print(f"standup: registry: {exc}", file=sys.stderr)
        return 2

    board_data, error = None, None
    calendar_rows = [r for r in registry["rows"] if r["kind"] == "calendar"]
    if not registry["board"] or not calendar_rows:
        # No calendar is set up (optional module, or pipelines only): no read, no failure.
        result = build(registry, None, day, None)
        json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
        sys.stdout.write("\n")
        if not registry["rows"]:
            print("standup: not configured: the `## Standup sources` section holds placeholders only "
                  "(optional module; fill in System/Surfaces.md to use it)", file=sys.stderr)
            return 4
        return 0
    try:
        if args.board_file:
            board_data = json.loads(Path(args.board_file).read_text(encoding="utf-8"))
        else:
            board_data = fetch_board(registry["board"], read_token(registry["token_file"]))
        if not isinstance(board_data, dict) or not isinstance(board_data.get("projects"), list):
            raise RuntimeError("the board JSON has no projects list")
    except RuntimeError as exc:
        board_data, error = None, str(exc)
    except (OSError, ValueError, http.client.HTTPException) as exc:
        source = "the board file is unreadable" if args.board_file else "the board read failed"
        board_data, error = None, f"{source} ({exc.__class__.__name__})"

    json.dump(build(registry, board_data, day, error), sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    if error:
        print(f"standup: calendar read failed: {error}", file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
