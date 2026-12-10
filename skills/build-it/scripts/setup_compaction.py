"""Check or install the optional Build It hooks in the current Codex home."""

import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import shlex
import sys
from tempfile import NamedTemporaryFile


HOOKS = {
    "PreCompact": ("^(manual|auto)$", "Saving the Build It handoff"),
    "SessionStart": ("^compact$", "Recovering the Build It handoff"),
}


def shell_quote(path):
    value = str(path)
    if os.name != "nt":
        return shlex.quote(value)
    if any(character in value for character in '%!"\r\n'):
        raise ValueError("The Windows Python and Codex paths must be safe to pass to the hook shell.")
    return f'"{value}"'


def atomic_write(path, data):
    with NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        staging = Path(temp.name)
        try:
            temp.write(data)
            temp.close()
            staging.replace(path)
        finally:
            temp.close()
            staging.unlink(missing_ok=True)


def load_config(path):
    raw = path.read_bytes() if path.exists() else None
    config = json.loads(raw.decode("utf-8-sig")) if raw is not None else {"hooks": {}}
    if not isinstance(config, dict) or not isinstance(config.setdefault("hooks", {}), dict):
        raise ValueError("Expected an object with a hooks object in hooks.json.")
    return raw, config


def is_build_it_group(group, matcher, label, hook_dir):
    if group.get("matcher") != matcher or len(group.get("hooks", [])) != 1:
        return False
    handler = group["hooks"][0]
    if handler.get("type") != "command" or handler.get("statusMessage") != label:
        return False
    try:
        arguments = shlex.split(handler.get("command", ""), posix=os.name != "nt")
    except ValueError:
        return False
    if len(arguments) != 2:
        return False
    path = Path(arguments[1].strip('"') if os.name == "nt" else arguments[1])
    return path.parent == hook_dir and bool(re.fullmatch(r"build-it-compaction(?:-[a-f0-9]{16})?\.py", path.name))


def prepare(home, source):
    config_path = home / "hooks.json"
    raw, config = load_config(config_path)
    hook_dir = home / "hooks"
    digest = sha256(source).hexdigest()
    hook_path = hook_dir / f"build-it-compaction-{digest[:16]}.py"
    command = f"{shell_quote(Path(sys.executable).resolve())} {shell_quote(hook_path)}"
    installed = []
    for event, (matcher, label) in HOOKS.items():
        groups = config["hooks"].setdefault(event, [])
        if not isinstance(groups, list):
            raise ValueError(f"Expected a list for {event} in hooks.json.")
        owned = [group for group in groups if is_build_it_group(group, matcher, label, hook_dir)]
        legacy = hook_dir / "build-it-compaction.py"
        legacy_current = (
            legacy.is_file()
            and legacy.read_bytes().replace(b"\r\n", b"\n") == source.replace(b"\r\n", b"\n")
            and owned
            and owned[0]["hooks"][0]["command"].endswith(f" {legacy}")
            and owned[0]["hooks"][0]["command"].startswith(shell_quote(Path(sys.executable).resolve()))
        )
        current = (
            len(owned) == 1
            and (
                (owned[0]["hooks"][0]["command"] == command and hook_path.is_file() and hook_path.read_bytes() == source)
                or legacy_current
            )
        )
        installed.append(current)
        if not current:
            groups[:] = [group for group in groups if group not in owned]
            groups.append({"matcher": matcher, "hooks": [{
                "type": "command", "command": command, "timeout": 10, "statusMessage": label,
            }]})
    return dict(
        state="configured" if all(installed) else "setup-needed",
        config_path=config_path,
        hook_path=hook_path,
        raw=raw,
        config=config,
    )


def install(home, plan, source):
    config_path, hook_path, raw = (plan[key] for key in ("config_path", "hook_path", "raw"))
    home.mkdir(parents=True, exist_ok=True)
    hook_path.parent.mkdir(exist_ok=True)
    if hook_path.exists() and hook_path.read_bytes() != source:
        raise ValueError("The versioned hook file differs from the package. Inspect it before installing.")
    if not hook_path.exists():
        atomic_write(hook_path, source)
    backup = None
    if raw is not None:
        with NamedTemporaryFile(prefix="hooks.json.before-build-it-", dir=home, delete=False) as file:
            file.write(raw)
            backup = file.name
    current = config_path.read_bytes() if config_path.exists() else None
    if current != raw:
        raise ValueError("hooks.json changed during setup. Check the current configuration before retrying.")
    atomic_write(config_path, (json.dumps(plan["config"], indent=2) + "\n").encode("utf-8"))
    verified = prepare(home, source)
    if verified["state"] != "configured":
        raise ValueError("The hook configuration could not be verified.")
    return backup


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("status", "install"))
    parser.add_argument("--confirmed", action="store_true", help="Use only after the user agrees to hook setup.")
    args = parser.parse_args()
    if args.action == "install" and not args.confirmed:
        parser.error("Installation requires the user's approval and --confirmed.")
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").resolve()
    source = Path(__file__).with_name("build-it-compaction.py").read_bytes()
    plan = prepare(home, source)
    backup = None
    if args.action == "install" and plan["state"] == "setup-needed":
        backup = install(home, plan, source)
        plan["state"] = "configured"
    print(json.dumps({"state": plan["state"], "hooks_file": str(plan["config_path"]), "backup": backup}))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, AttributeError) as error:
        sys.exit(f"Build It hook setup failed: {error}")
