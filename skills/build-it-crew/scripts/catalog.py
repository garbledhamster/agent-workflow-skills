"""Print the current workspace's enabled Codex skills as JSON lines."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
from threading import Timer


def rpc(process, number, method, params):
    message = {"id": number, "method": method, "params": params}
    process.stdin.write(json.dumps(message) + "\n")
    process.stdin.flush()
    for line in process.stdout:
        response = json.loads(line)
        if response.get("id") == number:
            if "error" in response:
                raise RuntimeError(response["error"])
            return response["result"]
    raise RuntimeError("Codex disconnected before returning the skill catalog")


def catalog(cwd):
    with subprocess.Popen(
        ["codex", "app-server", "--stdio"], stdin=subprocess.PIPE,
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, encoding="utf-8",
    ) as process:
        timeout = Timer(45, process.kill)
        timeout.start()
        try:
            rpc(process, 1, "initialize", {
                "clientInfo": {"name": "skill-router", "version": "1.0.0"},
                "capabilities": {"experimentalApi": True},
            })
            process.stdin.write('{"method":"initialized"}\n')
            data = rpc(process, 2, "skills/list", {"cwds": [str(cwd)], "forceReload": True})
            entries = data["data"]
            if len(entries) != 1 or Path(entries[0]["cwd"]).resolve() != cwd:
                raise RuntimeError("Unexpected workspace in Codex skill catalog")
            return entries[0]
        finally:
            timeout.cancel()
            process.kill()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cwd", type=Path, default=Path.cwd())
    args = parser.parse_args()
    entry = catalog(args.cwd.resolve(strict=True))
    for error in entry["errors"]:
        print(f"Discovery warning: {error}", file=sys.stderr)
    if entry["errors"]:
        raise RuntimeError("Incomplete skill inventory. Resolve discovery errors and retry.")
    enabled = [skill for skill in entry["skills"] if skill["enabled"]]
    if not enabled:
        raise RuntimeError("Codex reported zero enabled skills")
    for skill in sorted(enabled, key=lambda item: (item["name"], item["path"])):
        print(json.dumps({key: skill.get(key) for key in
                          ("name", "description", "path", "pluginId")}, ensure_ascii=True))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError, KeyError) as error:
        sys.exit(f"Skill catalog unavailable: {error}")
