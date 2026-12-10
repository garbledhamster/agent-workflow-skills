"""Preserve and locate the lead's Build It handoff for this Codex session."""

import json
from pathlib import Path
import re
import sys
from tempfile import NamedTemporaryFile


def read_checkpoint(path):
    try:
        with path.open("rb") as stream:
            content = stream.read(65537)
    except FileNotFoundError:
        return None, None
    if len(content) > 65536:
        return "invalid", None
    try:
        lines = [line.strip() for line in content.decode("utf-8-sig").splitlines() if line.strip()]
    except UnicodeDecodeError:
        return "invalid", None
    if len(lines) < 2 or lines[0] != "# Build It handoff":
        return "invalid", None
    match = re.fullmatch(r"Status: (active|waiting|complete)", lines[1])
    return (match[1], content) if match else ("invalid", None)


def save_snapshot(path, content):
    with NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        try:
            temp.write(content)
            temp.close()
            Path(temp.name).replace(path)
        finally:
            temp.close()
            Path(temp.name).unlink(missing_ok=True)


def run(event, codex_home):
    event_name = event.get("hook_event_name")
    if event_name != "PreCompact" and (event_name, event.get("source")) != ("SessionStart", "compact"):
        return
    session = event.get("session_id")
    if not isinstance(session, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,128}", session):
        return

    directory = codex_home / "build-it-checkpoints"
    checkpoint = directory / f"{session}.md"
    snapshot = directory / f"{session}.before-compact.md"
    status, content = read_checkpoint(checkpoint)
    if event_name == "PreCompact":
        if status in {"active", "waiting"}:
            save_snapshot(snapshot, content)
        elif status == "complete":
            snapshot.unlink(missing_ok=True)
        return

    if status is None:
        checkpoint = snapshot
        status, _ = read_checkpoint(snapshot)
    if status in {"active", "waiting"}:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "SessionStart",
            "additionalContext": (
                f"Read the Build It handoff at {checkpoint} before resuming. "
                "Use the installed Build It skill. Verify the existing Goal, tickets, worktree, "
                "and live worker assignments with list_agents. Honor a paused Goal, any hold, "
                "and the latest user direction. Resume the first authorized unfinished step."
            ),
        }}))


if __name__ == "__main__":
    try:
        run(json.load(sys.stdin), Path(__file__).resolve().parent.parent)
    except (OSError, ValueError) as error:
        sys.exit(f"Build It compaction checkpoint failed ({type(error).__name__}).")
