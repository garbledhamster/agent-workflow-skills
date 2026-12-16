"""Portable, explicit-start UTC deadline calculator. No background enforcement."""

import argparse
import json
import math
import os
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path


def _seconds(value, name, optional=False):
    if value is None and optional:
        return None
    if (
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not math.isfinite(value)
        or value <= 0
    ):
        raise ValueError(name + " must be a positive finite number of seconds")
    return float(value)


def _utc(value):
    if (
        not isinstance(value, datetime)
        or value.tzinfo is None
        or value.utcoffset() is None
    ):
        raise ValueError("an aware UTC timestamp is required")
    return value.astimezone(timezone.utc)


def _stamp(value):
    return _utc(value).isoformat().replace("+00:00", "Z")


def _parse(value):
    return _utc(datetime.fromisoformat(value.replace("Z", "+00:00")))


def hat_schedule(total_seconds):
    total = _seconds(total_seconds, "total_seconds")
    red = min(16.0, total * 0.085)
    rest = total - red
    return [
        ("blue_open", rest * 0.13),
        ("white", rest * 0.18),
        ("red", red),
        ("green", rest * 0.21),
        ("yellow", rest * 0.13),
        ("black", rest * 0.19),
        ("blue_close", rest * 0.16),
    ]


def start(
    mode,
    now,
    shared_seconds=None,
    planning_seconds=None,
    execution_seconds=None,
    reserve_seconds=0,
):
    now = _utc(now)
    if mode not in ("regular", "shared", "separate"):
        raise ValueError("unknown mode")
    if (
        isinstance(reserve_seconds, bool)
        or not isinstance(reserve_seconds, (int, float))
        or not math.isfinite(reserve_seconds)
        or reserve_seconds < 0
    ):
        raise ValueError("reserve must be nonnegative and finite")
    if mode == "regular" and (
        shared_seconds is not None
        or planning_seconds is not None
        or execution_seconds is not None
        or reserve_seconds
    ):
        raise ValueError("regular mode cannot include budgets")
    if mode == "shared" and (
        planning_seconds is not None or execution_seconds is not None
    ):
        raise ValueError("shared and separate budgets cannot be combined")
    if mode == "separate" and shared_seconds is not None:
        raise ValueError("shared and separate budgets cannot be combined")
    shared = _seconds(shared_seconds, "shared_seconds") if mode == "shared" else None
    planning = _seconds(planning_seconds, "planning_seconds", True)
    execution = _seconds(execution_seconds, "execution_seconds", True)
    if mode == "separate" and planning is None and execution is None:
        raise ValueError("choose at least one timed phase or regular mode")
    limit = shared if mode == "shared" else execution
    if reserve_seconds and (limit is None or reserve_seconds >= limit):
        raise ValueError(
            "reserve must be shorter than the timed execution or shared budget"
        )
    deadline = (
        now + timedelta(seconds=shared if shared is not None else planning)
        if shared is not None or planning is not None
        else None
    )
    return {
        "version": 1,
        "mode": mode,
        "phase": "planning",
        "started": _stamp(now),
        "phase_started": _stamp(now),
        "expiry": _stamp(deadline) if deadline else None,
        "execution_seconds": execution,
        "reserve_seconds": float(reserve_seconds),
    }


def begin_execution(state, now):
    state = loads(dumps(state))
    now = _utc(now)
    if state["phase"] != "planning":
        raise ValueError("execution already started")
    if now < _parse(state["phase_started"]):
        raise ValueError("clock moved before phase start")
    if status(state, now)["status"] in ("cutoff", "expired"):
        raise ValueError(
            "planning deadline or shared cutoff reached; no automatic restart"
        )
    state["phase"] = "execution"
    state["phase_started"] = _stamp(now)
    if state["mode"] == "separate":
        seconds = state["execution_seconds"]
        state["expiry"] = (
            _stamp(now + timedelta(seconds=seconds)) if seconds is not None else None
        )
    return state


def status(state, now):
    now = _utc(now)
    if now < _parse(state["phase_started"]):
        raise ValueError("clock moved before phase start; check system time")
    expiry = _parse(state["expiry"]) if state["expiry"] else None
    if expiry is None:
        return {
            "status": "regular",
            "phase": state["phase"],
            "expiry": None,
            "cutoff": None,
        }
    reserve = (
        state["reserve_seconds"]
        if state["mode"] == "shared" or state["phase"] == "execution"
        else 0
    )
    cutoff = expiry - timedelta(seconds=reserve)
    result = "expired" if now >= expiry else "cutoff" if now >= cutoff else "active"
    return {
        "status": result,
        "phase": state["phase"],
        "expiry": _stamp(expiry),
        "cutoff": _stamp(cutoff),
    }


def dumps(state):
    return json.dumps(state, sort_keys=True, indent=2)


def _distinct(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate clock field")
    return result


def loads(raw):
    state = json.loads(raw, object_pairs_hook=_distinct)
    if not isinstance(state, dict) or state.get("version") != 1:
        raise ValueError("unsupported clock state")
    required = {
        "version",
        "mode",
        "phase",
        "started",
        "phase_started",
        "expiry",
        "execution_seconds",
        "reserve_seconds",
    }
    if (
        set(state) != required
        or state["mode"] not in ("regular", "shared", "separate")
        or state["phase"] not in ("planning", "execution")
    ):
        raise ValueError("invalid clock state")
    _parse(state["started"])
    _parse(state["phase_started"])
    if state["expiry"] is not None:
        _parse(state["expiry"])
    reserve = state["reserve_seconds"]
    if (
        isinstance(reserve, bool)
        or not isinstance(reserve, (int, float))
        or not math.isfinite(reserve)
        or reserve < 0
    ):
        raise ValueError("invalid reserve")
    _seconds(state["execution_seconds"], "execution_seconds", True)
    if state["mode"] == "regular" and (
        state["expiry"] is not None or reserve or state["execution_seconds"] is not None
    ):
        raise ValueError("invalid regular clock")
    if state["mode"] == "shared" and (
        state["expiry"] is None or state["execution_seconds"] is not None
    ):
        raise ValueError("invalid shared clock")
    if (
        state["mode"] == "separate"
        and state["phase"] == "execution"
        and (state["expiry"] is None) != (state["execution_seconds"] is None)
    ):
        raise ValueError("invalid execution clock")
    started = _parse(state["started"])
    phase_started = _parse(state["phase_started"])
    expiry = _parse(state["expiry"]) if state["expiry"] else None
    if phase_started < started:
        raise ValueError("invalid phase timeline")
    if state["phase"] == "planning" and phase_started != started:
        raise ValueError("invalid planning timeline")
    if expiry is not None and expiry <= phase_started:
        raise ValueError("invalid expiry timeline")
    if state["mode"] == "shared" and expiry is not None:
        if (expiry - started).total_seconds() <= reserve:
            raise ValueError("invalid shared reserve")
    if state["mode"] == "separate" and state["phase"] == "execution" and expiry is not None:
        if expiry != phase_started + timedelta(seconds=state["execution_seconds"]):
            raise ValueError("execution expiry does not match budget")
        if reserve >= state["execution_seconds"]:
            raise ValueError("invalid execution reserve")
    return state


def _save_new(path, state):
    # Exclusive create prevents a retry silently restarting an existing clock.
    with open(path, "x", encoding="utf-8") as stream:
        stream.write(dumps(state) + "\n")
        stream.flush()
        os.fsync(stream.fileno())


def _save_existing(path, state):
    # Single coordinator only: atomic replace is not a concurrent-writer lock.
    target = Path(path)
    fd, temp = tempfile.mkstemp(prefix=".crew-clock-", dir=str(target.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            stream.write(dumps(state) + "\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp, target)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    init = sub.add_parser("start")
    init.add_argument("file")
    init.add_argument(
        "--mode", required=True, choices=["regular", "shared", "separate"]
    )
    init.add_argument("--shared-seconds", type=float)
    init.add_argument("--planning-seconds", type=float)
    init.add_argument("--execution-seconds", type=float)
    init.add_argument("--reserve-seconds", type=float, default=0)
    for command in ("status", "begin-execution"):
        sub.add_parser(command).add_argument("file")
    hats = sub.add_parser("hats")
    hats.add_argument("seconds", type=float)
    args = parser.parse_args()
    try:
        now = datetime.now(timezone.utc)
        if args.command == "hats":
            result = hat_schedule(args.seconds)
        elif args.command == "start":
            state = start(
                args.mode,
                now,
                args.shared_seconds,
                args.planning_seconds,
                args.execution_seconds,
                args.reserve_seconds,
            )
            _save_new(args.file, state)
            result = status(state, now)
        else:
            state = loads(Path(args.file).read_text(encoding="utf-8"))
            if args.command == "begin-execution":
                state = begin_execution(state, now)
                _save_existing(args.file, state)
            result = status(state, now)
        print(json.dumps(result, indent=2))
    except (ValueError, OSError, KeyError, TypeError) as error:
        parser.exit(2, "clock: " + str(error) + "\n")


if __name__ == "__main__":
    main()
