"""Inspect or change optional Crew hooks in an explicitly selected profile."""

import argparse
import hashlib
import json
import os
import re
import shlex
import sys
import tempfile
from pathlib import Path

HOOKS = {
    "PreCompact": (
        "^(manual|auto)$",
        "Saving the Build It Crew handoff",
        "Saving the Build It handoff",
    ),
    "SessionStart": (
        "^compact$",
        "Recovering the Build It Crew handoff",
        "Recovering the Build It handoff",
    ),
}


def quote(value):
    value = str(value)
    return (
        "'" + value.replace("'", "''") + "'" if os.name == "nt" else shlex.quote(value)
    )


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


def read(path):
    raw = path.read_bytes() if path.exists() else None
    cfg = json.loads(raw.decode("utf-8-sig")) if raw is not None else {"hooks": {}}
    if not isinstance(cfg, dict) or not isinstance(cfg.get("hooks", {}), dict):
        raise ValueError("invalid hooks object")
    cfg.setdefault("hooks", {})
    for event in HOOKS:
        if not isinstance(cfg["hooks"].get(event, []), list):
            raise ValueError("invalid hook group list")
    return raw, cfg


def owned(group, event, folder, legacy=False):
    if not isinstance(group, dict):
        return False
    matcher, crew_label, old_label = HOOKS[event]
    hooks = group.get("hooks")
    if (
        group.get("matcher") != matcher
        or not isinstance(hooks, list)
        or len(hooks) != 1
        or not isinstance(hooks[0], dict)
    ):
        return False
    hook = hooks[0]
    if hook.get("type") != "command" or hook.get("statusMessage") != (
        old_label if legacy else crew_label
    ):
        return False
    cmd = hook.get("command", "")
    if not isinstance(cmd, str):
        return False
    if os.name == "nt":
        m = re.fullmatch(r"& '((?:[^']|'')*)' '((?:[^']|'')*)'", cmd)
        if not m:
            return False
        handler = Path(m.group(2).replace("''", "'"))
    else:
        try:
            parts = shlex.split(cmd)
        except ValueError:
            return False
        if len(parts) != 2:
            return False
        handler = Path(parts[1])
    pattern = (
        r"build-it-compaction(?:-[a-f0-9]{16})?\.py"
        if legacy
        else r"crew_compaction(?:-[a-f0-9]{16})?\.py"
    )
    return handler.parent == folder and bool(re.fullmatch(pattern, handler.name))


def matches(cfg, folder, legacy=False):
    return {
        event: [
            g for g in cfg["hooks"].get(event, []) if owned(g, event, folder, legacy)
        ]
        for event in HOOKS
    }


def prepare(home, source):
    path = home / "hooks.json"
    raw, cfg = read(path)
    folder = home / "hooks"
    digest = hashlib.sha256(source).hexdigest()[:16]
    handler = folder / ("crew_compaction-" + digest + ".py")
    command = (
        ("& " if os.name == "nt" else "")
        + quote(Path(sys.executable).resolve())
        + " "
        + quote(handler)
    )
    found = matches(cfg, folder)
    configured = all(
        found[event]
        == [
            {
                "matcher": matcher,
                "hooks": [
                    {
                        "type": "command",
                        "command": command,
                        "timeout": 10,
                        "statusMessage": label,
                    }
                ],
            }
        ]
        for event, (matcher, label, _) in HOOKS.items()
    )
    configured = configured and handler.is_file() and handler.read_bytes() == source
    return path, raw, cfg, folder, handler, command, configured


def commit(path, old, cfg):
    current = path.read_bytes() if path.exists() else None
    if current != old:
        raise ValueError("configuration changed concurrently")
    backup = None
    if old is not None:
        with tempfile.NamedTemporaryFile(
            prefix="hooks.json.before-crew-", dir=path.parent, delete=False
        ) as f:
            f.write(old)
            f.flush()
            os.fsync(f.fileno())
            backup = f.name
    if (path.read_bytes() if path.exists() else None) != old:
        raise ValueError("configuration changed concurrently")
    data = (json.dumps(cfg, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    atomic(path, data)
    if path.read_bytes() != data:
        raise ValueError("configuration readback failed")
    return backup


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "action",
        choices=[
            "status",
            "install",
            "rollback",
            "migrate-legacy",
            "rollback-migration",
        ],
    )
    p.add_argument("--profile", required=True)
    p.add_argument("--confirmed", action="store_true")
    p.add_argument("--backup")
    a = p.parse_args()
    home = Path(a.profile).expanduser().resolve()
    if not home.is_dir():
        raise ValueError("profile must already exist")
    if a.action != "status" and not a.confirmed:
        raise ValueError("explicit user consent and --confirmed required")
    source = Path(__file__).with_name("crew_compaction.py").read_bytes()
    path, raw, cfg, folder, handler, cmd, ready = prepare(home, source)
    legacy = matches(cfg, folder, True)
    crew = matches(cfg, folder)
    legacy_count = sum(map(len, legacy.values()))
    backup = None
    if a.action == "install" and legacy_count:
        raise ValueError(
            "legacy hook detected; preserve it and assess migration separately"
        )
    if a.action in ("install", "migrate-legacy") and (
        not ready or a.action == "migrate-legacy"
    ):
        if a.action == "migrate-legacy":
            if any(len(legacy[e]) != 1 or crew[e] for e in HOOKS):
                raise ValueError(
                    "migration requires exactly one legacy pair and no Crew hooks"
                )
            for event in HOOKS:
                cfg["hooks"][event][:] = [
                    g for g in cfg["hooks"][event] if not owned(g, event, folder, True)
                ]
        if handler.exists() and handler.read_bytes() != source:
            raise ValueError("versioned handler differs")
        folder.mkdir(exist_ok=True)
        if not handler.exists():
            atomic(handler, source)
        if handler.read_bytes() != source:
            raise ValueError("handler readback failed")
        for event, (matcher, label, _) in HOOKS.items():
            groups = cfg["hooks"].setdefault(event, [])
            groups[:] = [g for g in groups if not owned(g, event, folder)]
            groups.append(
                {
                    "matcher": matcher,
                    "hooks": [
                        {
                            "type": "command",
                            "command": cmd,
                            "timeout": 10,
                            "statusMessage": label,
                        }
                    ],
                }
            )
        backup = commit(path, raw, cfg)
        ready = prepare(home, source)[-1]
        if not ready:
            raise ValueError("configuration verification failed")
    elif a.action in ("rollback", "rollback-migration"):
        if a.action == "rollback-migration":
            if not a.backup:
                raise ValueError("migration backup required")
            back = Path(a.backup).resolve()
            if back.parent != home or not back.name.startswith(
                "hooks.json.before-crew-"
            ):
                raise ValueError("backup must be a Crew backup in the selected profile")
            _, original = read(back)
            old_groups = matches(original, folder, True)
            if any(
                len(old_groups[e]) != 1 or legacy[e] or len(crew[e]) != 1 for e in HOOKS
            ):
                raise ValueError("ambiguous migration state; reconcile manually")
        changed = False
        for event in HOOKS:
            groups = cfg["hooks"].get(event, [])
            remaining = [g for g in groups if not owned(g, event, folder)]
            if len(remaining) != len(groups):
                groups[:] = remaining
                changed = True
            if a.action == "rollback-migration":
                groups.append(old_groups[event][0])
        if changed:
            backup = commit(path, raw, cfg)
        ready = False
    legacy = matches(cfg, folder, True)
    legacy_count = sum(map(len, legacy.values()))
    state = (
        "configured"
        if ready
        else ("legacy-detected" if legacy_count else "setup-needed")
    )
    print(
        json.dumps(
            {
                "state": state,
                "legacy_counts": {k: len(v) for k, v in legacy.items()},
                "config": str(path),
                "handler": str(handler),
                "backup": backup,
                "native_loading": "unverified",
                "native_trust": "unverified",
                "other_configuration_layers": "unverified",
            }
        )
    )


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, UnicodeError):
        sys.exit(
            "Crew hook setup failed; inspect profile, configuration, consent and conflicts safely."
        )
