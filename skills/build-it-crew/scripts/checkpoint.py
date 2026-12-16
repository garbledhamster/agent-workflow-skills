"""Manage Crew handoffs. Supply already-redacted Markdown on stdin."""

import argparse
import os
import re
import sys
import tempfile
from pathlib import Path

ID = re.compile(r"[A-Za-z0-9_-]{1,128}\Z")
SECRET = re.compile(
    r"(?im)(?:api[_ -]?key|password|secret|access[_ -]?token|authorization)\s*[:=]\s*(?!\[redacted\]|<redacted>|redacted\b)\S+"
)


def atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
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


def validate(data, legacy=False):
    if len(data) > 65536:
        raise ValueError("handoff exceeds 65536 bytes")
    text = data.decode("utf-8-sig")
    lines = [x.strip() for x in text.splitlines() if x.strip()]
    header = "# Build It handoff" if legacy else "# Build It Crew handoff"
    if (
        len(lines) < 2
        or lines[0] != header
        or lines[1] not in ("Status: active", "Status: waiting", "Status: complete")
    ):
        raise ValueError("invalid handoff header or status")
    if SECRET.search(text):
        raise ValueError("possible secret; redact before saving")
    return text


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=["save", "read", "import-legacy"])
    p.add_argument("--profile", required=True)
    p.add_argument("--thread", required=True)
    p.add_argument("--source-thread")
    a = p.parse_args()
    if not ID.fullmatch(a.thread) or (
        a.source_thread and not ID.fullmatch(a.source_thread)
    ):
        raise ValueError("invalid thread identifier")
    home = Path(a.profile).expanduser().resolve()
    if not home.is_dir():
        raise ValueError("profile must already exist")
    path = home / "build-it-crew-checkpoints" / f"{a.thread}.md"
    if a.action == "read":
        data = path.read_bytes()
        validate(data)
        sys.stdout.buffer.write(data)
        return
    if a.action == "import-legacy":
        if not a.source_thread:
            raise ValueError("source thread required")
        if path.exists():
            raise ValueError("destination exists; reconcile manually")
        source = home / "build-it-checkpoints" / f"{a.source_thread}.md"
        with source.open("rb") as f:
            data = f.read(65537)
        text = validate(data, True).replace(
            "# Build It handoff", "# Build It Crew handoff", 1
        )
        data = text.encode("utf-8")
    else:
        data = sys.stdin.buffer.read(65537)
        validate(data)
    atomic(path, data)
    if path.read_bytes() != data:
        raise ValueError("readback failed")
    print("Saved and verified:", path)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, UnicodeError) as e:
        sys.exit("Checkpoint failed: " + str(e))
