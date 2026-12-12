"""Coordinate a vault writer across CLI calls. Read-only collection needs no lock."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
import time

ROOT = Path(__file__).resolve().parents[1]
LOCK = ROOT / "System/State/.work/writer"
ROOTS = {
    ".scripts",
    "System",
    "Archive",
    "Companies",
    "People",
    "Attachments",
    "Inbox.md",
    "Tasks.md",
    ".gitignore",
}


def paths(names):
    roster = (
        (ROOT / "System/ClientRoster.md")
        .read_text()
        .split("## Active clients")[1]
        .split("\n## ")[0]
    )
    allowed = ROOTS | {
        l.split("|")[1].strip()
        for l in roster.splitlines()
        if l.startswith("| ")
        and l.split("|")[2].strip().startswith(("active", "light"))
    }
    result = []
    for name in names:
        p = Path(name)
        if (
            not p.parts
            or p.is_absolute()
            or p.parts[0] not in allowed
            or p.parts[0] in ("Private", "Quick note.md")
            or ".." in p.parts
            or (ROOT / p).resolve() != ROOT / p
            or (ROOT / p).is_dir()
            or any(
                part in (".work", ".git", ".claude", "__pycache__") for part in p.parts
            )
            or any(part.startswith(".env") for part in p.parts)
            or p.suffix in (".session", ".pem", ".key", ".token", ".session-journal")
            or any(x in str(p) for x in ["\n", "\r", "`"])
        ):
            raise SystemExit("Refusing path: " + name)
        result.append(str(p))
    return sorted(set(result))


def digest(p):
    return (
        hashlib.sha256((ROOT / p).read_bytes()).hexdigest()
        if (ROOT / p).exists()
        else None
    )


def git(*args):
    return subprocess.check_output(
        ["git", "--literal-pathspecs", *args], cwd=ROOT, text=True
    ).strip("\n")


def check(state):
    if state["head"] != git("rev-parse", "HEAD"):
        raise SystemExit("HEAD moved. Reconcile before writing.")
    changed = [p for p, h in state["base"].items() if digest(p) != h]
    if changed:
        raise SystemExit("Changed since capture: " + repr(changed))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--include-reviewed",
        action="store_true",
        help="Include verified pre-existing edits to the named files",
    )
    parser.add_argument(
        "op",
        choices=["snapshot", "acquire", "check", "apply", "release", "files", "commit"],
    )
    parser.add_argument("args", nargs="*")
    a = parser.parse_intermixed_args()
    if a.op == "snapshot":
        if not a.args:
            parser.error("provide exact paths")
        dirty = [f for f in paths(a.args) if git("status", "--porcelain", "--", f)]
        if dirty and not a.include_reviewed:
            raise SystemExit("Review existing edits before snapshot: " + repr(dirty))
        print(
            json.dumps(
                dict(
                    head=git("rev-parse", "HEAD"),
                    base={p: digest(p) for p in paths(a.args)},
                    start=time.time(),
                )
            )
        )
        return
    if a.op == "acquire":
        state = json.loads(Path(a.args[0]).read_text())
        paths(state["base"])
        LOCK.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        try:
            with LOCK.open("x") as f:
                state.update(token=secrets.token_hex(12), acquired=time.time())
                json.dump(state, f)
        except FileExistsError:
            raise SystemExit(
                "Another run holds the writer lock. Check its owner before recovery."
            )
        try:
            check(state)
        except BaseException:
            LOCK.unlink()
            raise
        print(state["token"])
        return
    state = json.loads(LOCK.read_text())
    if not secrets.compare_digest(state["token"], a.args[0]):
        raise SystemExit("Different writer")
    if a.op == "release":
        LOCK.unlink()
        return
    if a.op == "check":
        check(state)
        return
    if a.op == "apply":
        # An overlay contains only this run's proposed files. Keep a recovery copy on interruption.
        overlay = Path(a.args[1]).resolve()
        check(state)
        supplied = {
            str(p.relative_to(overlay)) for p in overlay.rglob("*") if p.is_file()
        }
        if supplied - set(state["base"]):
            raise SystemExit("Unapproved overlay paths")
        pending = []
        for p in paths(state["base"]):
            src = overlay / p
            if not src.exists():
                continue
            if src.resolve() != src or not src.is_file():
                raise SystemExit("Unexpected overlay path")
            if src.read_bytes() != (
                (ROOT / p).read_bytes() if (ROOT / p).exists() else None
            ):
                pending.append((p, src))
        for p, src in pending:
            target = ROOT / p
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists():
                recovery = LOCK.parent / state["token"] / p
                recovery.parent.mkdir(parents=True, exist_ok=True)
                if not recovery.exists():
                    recovery.write_bytes(target.read_bytes())
            tmp = LOCK.parent / (state["token"] + ".part")
            tmp.write_bytes(src.read_bytes())
            if target.exists():
                tmp.chmod(target.stat().st_mode & 0o777)
            if digest(p) != state["base"][p]:
                raise SystemExit("Concurrent edit: " + p)
            os.replace(tmp, target)
            state["base"][p] = digest(p)
            meta = LOCK.with_suffix(".new")
            meta.write_text(json.dumps(state))
            os.replace(meta, LOCK)
        return
    files = paths(state["base"])
    check(state)
    if a.op == "files":
        print("\n".join(p for p in files if git("status", "--porcelain", "--", p)))
        return
    if git("diff", "--cached", "--name-only"):
        raise SystemExit("Unrelated staged work present. Leave it intact.")
    dirty = [p for p in files if git("status", "--porcelain", "--", p)]
    if not dirty:
        raise SystemExit("No changes")
    git("add", "--", *dirty)
    check(state)
    staged = sorted(
        filter(
            None,
            git("diff", "--cached", "--name-only", "--no-renames", "-z").split("\0"),
        )
    )
    if staged != dirty:
        raise SystemExit("Staged paths differ from approved paths")
    if git("diff", "--name-only", "--", *dirty):
        raise SystemExit("Files changed after staging. Reconcile before committing.")
    if "System/Log.md" in dirty:
        log = (ROOT / "System/Log.md").read_text().split("\n## [", 2)[1]
        claims = re.search(r"(?m)^- Writes: (.+)$", log)
        if not claims or set(re.findall(r"`([^`]+)`", claims[1])) != set(dirty):
            raise SystemExit("Log path list differs from staged changes")
    print(git("commit", "-m", a.args[1], "--only", "--", *dirty))
    print("Elapsed seconds", round(time.time() - state["start"], 1))


if __name__ == "__main__":
    main()
