"""Find design references, materialize verified originals and recall scoped choices."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile


def require(condition, message):
    if not condition:
        raise ValueError(message)


def string(value):
    return isinstance(value, str) and bool(value.strip())


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def scoped_path(base, value):
    require(string(value), "Expected a relative path")
    relative = Path(value)
    require(not relative.is_absolute() and not relative.drive and ".." not in relative.parts,
            f"Path leaves the library: {value}")
    result = (base / relative).resolve()
    require(result.is_relative_to(base.resolve()) and result != base.resolve(),
            f"Path leaves the library: {value}")
    return result


def validate(record, preference=False):
    require(isinstance(record, dict), "Expected a JSON object")
    identifier = record.get("id", "")
    require(isinstance(identifier, str) and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", identifier),
            "Use a lowercase, hyphenated ID")
    fields = ["choice", "medium", "scope", "source", "example"] if preference else [
        "name", "medium", "source", "origin", "preview", "liked_detail", "rights_note"]
    for field in fields:
        require(string(record.get(field)), f"Missing {field} in {identifier}")
    if preference:
        require(record.get("status") in ("confirmed", "inferred"), "State whether the owner confirmed the choice")
        require(record.get("reason_status") in ("stated", "inferred", "unknown"), "Set reason_status")
        if record["reason_status"] != "unknown":
            require(string(record.get("reason")), "Supply the reason and its status")
        return
    require(record.get("kind") in ("reference", "module", "template"), "Set reference, module or template")
    require(record.get("rights") in ("unknown", "link-only", "private-use", "redistributable"), "Set rights")
    require(isinstance(record.get("aliases"), list) and all(string(a) for a in record["aliases"]), "Set aliases")
    if record["kind"] in ("template", "module"):
        for field in ("derived_from", "defaults", "adjustments", "reset"):
            require(string(record.get(field)), f"Missing {field}")
    files = record.get("files", {})
    require(isinstance(files, dict), "files must map relative paths to expected SHA-256")
    for name, digest in files.items():
        require(string(name) and isinstance(digest, str) and re.fullmatch("[0-9a-f]{64}", digest),
                "Each source file needs its SHA-256")


def catalog(root, folder):
    base = root / folder
    records = []
    for path in sorted(base.glob("*.json")):
        row = read(path)
        validate(row, folder == "preferences")
        require(path.stem == row["id"], f"Filename differs from ID in {path}")
        records.append(row)
    return records


def add(root, record, preference):
    validate(record, preference)
    folder = root / ("preferences" if preference else "entries")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / (record["id"] + ".json")
    # Publish a complete record once. A concurrent add cannot replace it.
    with tempfile.NamedTemporaryFile(dir=folder, delete=False) as stream:
        staged = Path(stream.name)
    try:
        staged.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        os.link(staged, target)
    finally:
        staged.unlink(missing_ok=True)
    return {"saved": record["id"]}


def named(rows, name):
    name = name.strip().casefold()
    matches = [r for r in rows if name in {s.casefold() for s in (r["id"], r["name"], *r["aliases"])}]
    require(matches, "Lookup gap: no exact named original. Ask for the source or offer a labeled alternative.")
    require(len(matches) == 1, "Ambiguous name. Choose an ID: " + ", ".join(r["id"] for r in matches))
    return matches[0]


def materialize(row, root, destination):
    require(row["kind"] in ("module", "template"), "Inspiration only: this record is a reference")
    require(row["rights"] in ("private-use", "redistributable"), "Reuse is unverified. Keep the source link only.")
    files = row.get("files")
    require(files, "Lookup gap: the original files or hashes are missing. Request the original.")
    destination = destination.absolute()
    require(not destination.exists() and not destination.is_symlink(), "Use a new output directory")
    destination.parent.mkdir(parents=True, exist_ok=True)
    source = scoped_path(root, row.get("source_folder"))
    # Work beside the destination so that committing uses one filesystem.
    with tempfile.TemporaryDirectory(dir=destination.parent) as temp:
        stage = Path(temp) / "verified"
        stage.mkdir()
        for name, expected in files.items():
            original = scoped_path(source, name)
            require(original.is_file(), f"Lookup gap: original file missing: {name}")
            out = scoped_path(stage, name)
            require(not out.exists(), f"Duplicate output path: {name}")
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(original, out)
            require(hashlib.sha256(out.read_bytes()).hexdigest() == expected,
                    f"Lookup gap: source digest changed: {name}. Verify provenance before reuse.")
        # A verified module always contains files. Concurrent successful runs cannot
        # replace another completed result. A reader sees the entire tree at once.
        require(not destination.exists(), "Use a new output directory")
        stage.rename(destination)
    return {"materialized": str(destination), "id": row["id"], "files": len(files),
            "rights": row["rights"], "defaults": row["defaults"], "reset": row["reset"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--library", required=True, type=Path,
                        help="Explicit directory containing entries/, preferences/ and any originals")
    sub = parser.add_subparsers(dest="command", required=True)
    for cmd in ("add", "remember"):
        sub.add_parser(cmd).add_argument("json", type=Path)
    sub.add_parser("find").add_argument("query")
    sub.add_parser("get").add_argument("name")
    take = sub.add_parser("materialize")
    take.add_argument("name")
    take.add_argument("destination", type=Path)
    prefs = sub.add_parser("recall")
    prefs.add_argument("--medium", required=True)
    prefs.add_argument("--scope", required=True)
    args = parser.parse_args()
    root = args.library
    if args.command in ("add", "remember"):
        return add(root, read(args.json), args.command == "remember")
    require(root.is_dir(), "Library unavailable. Select an existing library or add its first record.")
    if args.command == "recall":
        rows = catalog(root, "preferences")
        matched = []
        for row in rows:
            if row["medium"].casefold() != args.medium.casefold() or row["scope"].casefold() != args.scope.casefold():
                continue
            if row["status"] == "confirmed":
                item = {k: row[k] for k in ("id", "choice", "scope", "source", "example", "reason_status")}
                if row["reason_status"] == "stated":
                    item["reason"] = row["reason"]
                matched.append(item)
        return {"applicable_confirmed": matched}
    rows = catalog(root, "entries")
    if args.command == "find":
        terms = args.query.casefold().split()
        def searchable(row):
            return " ".join([row["name"], row["id"], row["origin"], row["medium"], row["kind"],
                             row["liked_detail"], *row["aliases"]]).casefold()
        return [r for r in rows if all(t in searchable(r) for t in terms)]
    row = named(rows, args.name)
    return row if args.command == "get" else materialize(row, root, args.destination)


if __name__ == "__main__":
    try:
        print(json.dumps(main(), ensure_ascii=True, indent=2))
    except (ValueError, OSError) as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        sys.exit(2)
