"""Read-only Telegram sweep for the sync (OPTIONAL module), via your own Telethon session.

Reads every chat in the `## Telegram chats` table of System/Surfaces.md (by chat_id),
writes one dump per chat plus manifest.json to an out folder outside the vault, and
lists active group chats that are not in the registry (discovery). Never starts a
login, never sends, never marks anything read.

Run through the wrapper: .scripts/telegram_read.sh [--windows PLAN] [--since ISO] [--days N] [--out DIR]
Exit codes: 0 ok · 2 session not authorized (log in again) · 3 registry missing ·
5 partial read · 4 not configured (no chat rows with a numeric chat_id, no session folder, or no Telethon).

Setup (once, outside the sync):
1. Get an API id + hash for your account at my.telegram.org.
2. Make a folder for the session (outside the vault), e.g. ~/.config/agentic-am-telegram,
   with a `.env` holding TELEGRAM_API_ID=… and TELEGRAM_API_HASH=… (never commit it).
3. Install Telethon in its own venv and point TELEGRAM_PYTHON at that venv's python
   (the wrapper reads it); point TELEGRAM_SESSION_DIR at the folder. Set both in your
   shell profile or in the `env` block of .claude/settings.local.json.
4. Log in once, by hand, in that folder:
   $TELEGRAM_PYTHON -c "from telethon.sync import TelegramClient; TelegramClient('sync', API_ID, 'API_HASH').start()"
   This writes `sync.session`. The sweep reuses it and never logs in itself.
5. Fill the `## Telegram chats` table (Client | Chat | chat_id | Read | Note); `skip`
   rows are known chats outside your book: not read, not flagged by discovery.
"""
import argparse
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

# ---- CONFIG (environment variables win) ----------------------------------------
# Folder holding the Telethon session file and its .env (API id + hash).
SESSION_DIR = os.environ.get("TELEGRAM_SESSION_DIR", "")
# Session file name without `.session`.
SESSION_NAME = os.environ.get("TELEGRAM_SESSION_NAME", "sync")
DEFAULT_OUT = Path.home() / ".cache" / "agentic-am-telegram"
# ---------------------------------------------------------------------------------

VAULT = Path(__file__).resolve().parent.parent
SURFACES = VAULT / "System" / "Surfaces.md"


def load_registry(text):
    """Rows of the `## Telegram chats` table: client, chat, chat_id, read.

    None when the section is missing. A row whose chat_id is not a number (the
    template's `-100XXXXXXXXXX` placeholder) is skipped.
    """
    m = re.search(r"^## Telegram chats[^\n]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not m:
        return None
    rows = []
    for line in m.group(1).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 4 or not re.fullmatch(r"-?\d+", cells[2].strip("`")):
            continue
        rows.append({"client": cells[0], "chat": cells[1], "chat_id": int(cells[2].strip("`")), "read": cells[3]})
    return rows


def read_env(path):
    """KEY=VALUE lines of a .env file (quotes and `export ` stripped)."""
    out = {}
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return out
    for ln in lines:
        ln = ln.strip()
        if not ln or ln.startswith("#") or "=" not in ln:
            continue
        if ln.startswith("export "):
            ln = ln[len("export "):]
        key, value = ln.split("=", 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        out[key.strip()] = value
    return out


def credentials(session_dir):
    env = read_env(session_dir / ".env")
    api_id = os.environ.get("TELEGRAM_API_ID") or env.get("TELEGRAM_API_ID")
    api_hash = os.environ.get("TELEGRAM_API_HASH") or env.get("TELEGRAM_API_HASH")
    return api_id, api_hash


def sender_name(s, sid):
    if s is None:
        return str(sid)
    full = ((getattr(s, "first_name", None) or "") + " " + (getattr(s, "last_name", None) or "")).strip()
    handle = f" @{s.username}" if getattr(s, "username", None) else ""
    return (full or getattr(s, "title", None) or str(sid)) + handle


def dump_chat(client, entity, since, until=None, attachments=None):
    names, rows = {}, []
    for m in client.iter_messages(entity, limit=None):
        if m.date < since:
            break
        if until and m.date > until:
            continue
        sid = m.sender_id
        if sid not in names:
            names[sid] = sender_name(m.sender, sid)
        text = (m.message or "").replace("\n", " / ")
        if m.media:
            if (
                attachments is not None
                and type(m.media).__name__ != "MessageMediaWebPage"
            ):
                attachments.append(m.id)
            text = f"[{type(m.media).__name__}] {text}".strip()
        reply = topic = ""
        if m.reply_to and getattr(m.reply_to, "reply_to_msg_id", None):
            reply = f" ↩#{m.reply_to.reply_to_msg_id}"
            if getattr(m.reply_to, "forum_topic", False):
                topic = f" [topic {getattr(m.reply_to, 'reply_to_top_id', None) or m.reply_to.reply_to_msg_id}]"
        if getattr(m, "edit_date", None):
            reply += f" edited={m.edit_date.isoformat()}"
        rows.append(
            f"#{m.id} {m.date.astimezone().strftime('%Y-%m-%d %H:%M')}{topic} {names[sid]}{reply}: {text}"
        )
    rows.reverse()
    return rows


def not_configured(reason):
    print(f"NOT CONFIGURED: {reason}. The Telegram read is an optional module — "
          f"see the setup steps at the top of .scripts/telegram_read.py.")
    return 4


def main(argv=None):
    ap = argparse.ArgumentParser(description="Read-only Telegram sweep of the chats registered in "
                                             "System/Surfaces.md \"Telegram chats\" (optional module).")
    ap.add_argument("--since", help="ISO timestamp, e.g. 2026-06-24T09:00+02:00 (a single read window)")
    ap.add_argument("--days", type=float, default=7, help="window when --since is absent")
    ap.add_argument("--out", help="output folder (default ~/.cache/agentic-am-telegram/<run time>)")
    ap.add_argument("--windows", help="Read individual chat start times from a sync plan")
    args = ap.parse_args(argv)
    windows = json.loads(Path(args.windows).read_text())["windows"] if args.windows else {}

    since = datetime.fromisoformat(args.since) if args.since else datetime.now(timezone.utc) - timedelta(days=args.days)
    if since.tzinfo is None:
        since = since.astimezone()
    if args.windows and not any(k.startswith("telegram:") for k in windows):
        return not_configured("no Telegram reads in the plan")
    if windows:
        since = min((datetime.fromisoformat(v) for k,v in windows.items() if k.startswith("telegram:")), default=since)
    registry = load_registry(SURFACES.read_text(encoding="utf-8")) if SURFACES.exists() else None
    if registry is None:
        print("REGISTRY MISSING: no `## Telegram chats` section in System/Surfaces.md")
        return 3
    if not [r for r in registry if not r["read"].lower().startswith("skip")]:
        return not_configured("no chat row with a numeric chat_id to read in `## Telegram chats`")
    session_dir = Path(os.path.expanduser(SESSION_DIR)) if SESSION_DIR else None
    if session_dir is None or not session_dir.is_dir():
        return not_configured("TELEGRAM_SESSION_DIR is unset or not a folder")
    api_id, api_hash = credentials(session_dir)
    if not api_id or not api_hash:
        return not_configured(f"no TELEGRAM_API_ID / TELEGRAM_API_HASH in the environment or {session_dir}/.env")
    try:
        from telethon.sync import TelegramClient
    except ImportError:
        return not_configured(f"Telethon is not installed for {sys.executable} (set TELEGRAM_PYTHON to the venv's python)")

    out = Path(args.out) if args.out else DEFAULT_OUT / datetime.now().strftime("%Y-%m-%d-%H%M%S-%f")
    out.mkdir(parents=True, exist_ok=False, mode=0o700)
    client = TelegramClient(str(session_dir / SESSION_NAME), int(api_id), api_hash)
    client.connect()
    try:
        if not client.is_user_authorized():
            print("SESSION NOT AUTHORIZED: log in again by hand (setup step 4); the sweep never logs in.")
            return 2
        manifest = {"since": since.isoformat(), "run": datetime.now().astimezone().isoformat(), "out": str(out), "chats": [], "unregistered": []}
        known = {r["chat_id"] for r in registry}
        for r in registry:
            entry = dict(r)
            if r["read"].lower().startswith("skip"):
                continue  # known chat outside the book: no read, no discovery flag
            try:
                entity = client.get_entity(r["chat_id"])
                key = "telegram:" + str(r["chat_id"])
                start = datetime.fromisoformat(windows[key]) if windows else since
                until = datetime.now(timezone.utc)
                media = []
                rows = dump_chat(client, entity, start, until, media)
                entry.update(
                    since=start.isoformat(),
                    through=until.isoformat(),
                    media_review=media,
                )
                slug = re.sub(r"[^A-Za-z0-9]+", "-", r["client"]).strip("-")
                path = out / f"{slug}__{r['chat_id']}.txt"
                path.write_text(
                    f"# {r['client']} · {r['chat']} ({r['chat_id']}) · {len(rows)} msgs since {start.isoformat()}\n"
                    + "\n".join(rows)
                    + "\n",
                    encoding="utf-8",
                )
                entry.update(state="ok", messages=len(rows), file=str(path))
            except Exception as e:  # a failed read is never an empty read
                entry.update(state="read-FAILED", reason=type(e).__name__)
            manifest["chats"].append(entry)
        for d in client.iter_dialogs():
            if d.id in known or not (d.is_group or d.is_channel) or not d.date or d.date < since:
                continue
            manifest["unregistered"].append({"chat_id": d.id, "chat": d.name, "last": d.date.astimezone().strftime("%Y-%m-%d %H:%M")})
        (out / "manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False), encoding="utf-8")
    finally:
        client.disconnect()

    print(f"out: {out}")
    for c in manifest["chats"]:
        status = f"✓ {c['messages']}" if c["state"] == "ok" else f"⊘ {c['state']} ({c.get('reason')})"
        print(f"{c['client']}\t{c['chat_id']}\t{status}")
    print(f"unregistered active chats: {len(manifest['unregistered'])} (see manifest.json)")
    return 5 if any(r["state"] != "ok" for r in manifest["chats"]) else 0


if __name__ == "__main__":
    sys.exit(main())
