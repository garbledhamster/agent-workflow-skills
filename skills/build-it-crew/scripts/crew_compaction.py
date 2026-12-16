"""Optional self-contained Codex compaction handler for Crew."""

import json
import os
import re
import sys
import tempfile
from pathlib import Path

ID = re.compile(r"[A-Za-z0-9_-]{1,128}\Z")


def read(path):
    try:
        with path.open("rb") as f:
            b = f.read(65537)
    except FileNotFoundError:
        return None, None
    try:
        if len(b) > 65536:
            return "invalid", None
        lines = [x.strip() for x in b.decode("utf-8-sig").splitlines() if x.strip()]
        if (
            len(lines) < 2
            or lines[0] != "# Build It Crew handoff"
            or lines[1] not in ("Status: active", "Status: waiting", "Status: complete")
        ):
            return "invalid", None
        return lines[1][8:], b
    except UnicodeError:
        return "invalid", None


def atomic(path, data):
    name = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
            name = f.name
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(name, path)
    finally:
        if name and os.path.exists(name):
            os.unlink(name)


def run(event, home):
    if not isinstance(event, dict):
        return
    kind = event.get("hook_event_name")
    sid = event.get("session_id")
    if not isinstance(sid, str) or not ID.fullmatch(sid):
        return
    if kind == "PreCompact" and event.get("trigger") not in (None, "manual", "auto"):
        return
    if kind != "PreCompact" and not (
        kind == "SessionStart" and event.get("source") == "compact"
    ):
        return
    directory = home / "build-it-crew-checkpoints"
    live = directory / (sid + ".md")
    snap = directory / (sid + ".before-compact.md")
    state, data = read(live)
    if kind == "PreCompact":
        if state in ("active", "waiting"):
            atomic(snap, data)
        elif state == "complete":
            snap.unlink(missing_ok=True)
        return
    selected = live
    if state is None:
        selected = snap
        state, _ = read(snap)
    if state in ("active", "waiting"):
        print(
            json.dumps(
                {
                    "hookSpecificOutput": {
                        "hookEventName": "SessionStart",
                        "additionalContext": f"Read the Build It Crew handoff at {selected}. Use the installed Build It Crew skill. Check latest user direction, goal, deadline, holds, tickets, worktree and live worker assignments. Preserve pauses and resume only the first authorized unfinished step.",
                    }
                }
            )
        )


if __name__ == "__main__":
    try:
        script = Path(__file__).resolve()
        installed_home = (
            script.parent.parent
            if script.parent.name == "hooks"
            and re.fullmatch(r"crew_compaction(?:-[a-f0-9]{16})?\.py", script.name)
            else Path.home() / ".codex"
        )
        run(
            json.load(sys.stdin),
            Path(os.environ.get("CODEX_HOME") or installed_home).resolve(),
        )
    except (OSError, ValueError, TypeError):
        sys.exit("Crew compaction handler failed; inspect profile and event safely.")
