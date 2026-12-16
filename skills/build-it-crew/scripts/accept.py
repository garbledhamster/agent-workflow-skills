"""Cross-check a review against a separately preserved agreement. Read-only."""

import argparse
import json
import sys
from pathlib import Path


def distinct(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate field")
    return obj


def present(value):
    return isinstance(value, str) and bool(value.strip())


def selection_names(value):
    """Return normalized individual registered names, or None for ambiguous input."""
    values = [value] if isinstance(value, str) else value
    if not isinstance(values, list) or not values:
        return None
    names = []
    for item in values:
        if not present(item):
            return None
        item = item.strip().casefold().lstrip("$").replace("\\", "/")
        if any(c in item for c in ",;|\n\r"):
            return None
        parts = item.rstrip("/").split("/")
        if parts[-1] == "skill.md":
            if len(parts) < 2:
                return None
            item = parts[-2]
        else:
            item = parts[-1]
        item = item.rsplit(":", 1)[-1]
        if not item or any(c.isspace() for c in item):
            return None
        names.append(item)
    return names


def gaps(base, report, legacy=False):
    for key in ("agreement", "target"):
        if not present(base.get(key)) or report.get(key) != base[key]:
            yield "unmatched " + key
    for key in ("revision", "integrated"):
        if not present(report.get(key)):
            yield "missing " + key
    if report.get("holds") != []:
        yield "unresolved or unknown holds"
    roles = report.get("workers", {})
    ids = [roles.get(k) for k in ("planner", "builder", "qa", "approver")]
    if not all(map(present, ids)) or len({s.strip().casefold() for s in ids}) != 4:
        yield "missing or repeated worker"
    if not legacy:
        if base.get("routing_required") is not True:
            yield "routing required for new agreements"
        stages = base.get("routing_stages")
        routing = report.get("routing")
        if not isinstance(stages, list) or not stages or not all(map(present, stages)) or len(set(stages)) != len(stages):
            yield "invalid routing stages"
        elif not isinstance(routing, dict) or set(routing) != set(stages):
            yield "missing or unexpected routing stages"
        else:
            triagers = set()
            worker_ids = {v.strip().casefold() for v in ids if present(v)}
            for stage in stages:
                row = routing[stage]
                if not isinstance(row, dict):
                    yield stage + " invalid routing record"
                    continue
                triager = row.get("triager")
                if present(triager):
                    identity = triager.strip().casefold()
                    if identity in triagers or identity in worker_ids:
                        yield stage + " repeated or conflicting triager"
                    triagers.add(identity)
                for key in ("task", "discovery", "triager", "contribution", "proof"):
                    if not present(row.get(key)):
                        yield stage + " missing routing " + key
                if row.get("revision") != report.get("revision"):
                    yield stage + " stale routing revision"
                names = selection_names(row.get("selection"))
                if names is None:
                    yield stage + " missing or invalid routing selection"
                elif set(names) & {"skills", "what-skills-should-i-use", "build-it-crew"}:
                    yield stage + " recursive routing selection"
                if row.get("status") == "no-match" and not present(row.get("reason")):
                    yield stage + " missing no-match reason"
                if row.get("status") == "no-match" and names != ["none"]:
                    yield stage + " no-match requires selection none"
                if row.get("status") == "applied" and names is not None and "none" in names:
                    yield stage + " applied selection cannot be none"
                if row.get("status") not in ("applied", "no-match"):
                    yield stage + " routing not resolved"
    elif base.get("schema") != "pre-routing-legacy" or "routing_required" in base or "routing_stages" in base:
        yield "legacy mode requires a pre-routing agreement without routing fields"
    required, results = base["checks"], report["checks"]
    if not isinstance(required, dict) or not required or not isinstance(results, dict):
        raise ValueError("expected named checks")
    for name in sorted(required.keys() | results.keys()):
        row = results.get(name, {})
        if not present(name) or not present(required.get(name)):
            yield name + " absent from agreement"
        if row.get("revision") != report.get("revision"):
            yield name + " stale or missing"
        for key, value in (("qa", "pass"), ("approval", "accepted")):
            if row.get(key) != value:
                yield name + " pending " + key
        for key in ("proof", "observed"):
            if not present(row.get(key)):
                yield name + " missing " + key


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("agreement", type=Path)
    parser.add_argument("review", type=Path)
    parser.add_argument("--legacy", action="store_true", help="review an independently identified pre-routing-legacy agreement")
    args = parser.parse_args()
    try:
        issues = list(
            gaps(
                *(
                    json.loads(
                        path.read_text(encoding="utf-8-sig"), object_pairs_hook=distinct
                    )
                    for path in (args.agreement, args.review)
                ), legacy=args.legacy
            )
        )
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(
            "Unreadable or invalid review data:", type(error).__name__, file=sys.stderr
        )
        return 2
    print(json.dumps({"gaps": issues, "scope": "record consistency only"}))
    return int(bool(issues))


if __name__ == "__main__":
    sys.exit(main())
