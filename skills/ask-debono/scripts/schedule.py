"""Print a read-only seven-pass schedule. No storage, waiting or dispatch."""
import argparse
from datetime import datetime, timedelta, timezone
import json

UTC = timezone.utc


def iso(t):
    return t.isoformat().replace("+00:00", "Z")


def schedule(start, seconds, now):
    # The full session uses a short Pulse pass and divides the rest by weight.
    pulse = min(16, seconds * 0.085)
    rest = seconds - pulse
    phases = (("Brief", 13), ("Evidence", 18), ("Pulse", 0), ("Options", 21),
              ("Benefits", 13), ("Risks", 19), ("Decision", 16))
    end = start + timedelta(seconds=seconds)
    result = {"start": iso(start), "end": iso(end), "passes": [],
              "state": "pending" if now < start else "expired"}
    cursor = start
    for phase, weight in phases:
        duration = pulse if phase == "Pulse" else rest * weight / 100
        boundary = cursor + timedelta(seconds=duration)
        if cursor <= now < boundary:
            result["state"] = phase
        result["passes"].append({"phase": phase, "seconds": round(duration, 6),
                                 "until": iso(boundary)})
        cursor = boundary
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=int, required=True, help="Whole session duration")
    clock = parser.add_mutually_exclusive_group(required=True)
    clock.add_argument("--now", action="store_true", help="Start a new schedule")
    clock.add_argument("--start", help="Existing start with timezone, e.g. 2030-01-01T12:00:00Z")
    args = parser.parse_args()
    if args.seconds < 1:
        parser.error("Use a positive duration in seconds.")
    now = datetime.now(UTC)
    try:
        start = now if args.now else datetime.fromisoformat(args.start.replace("Z", "+00:00"))
        if start.tzinfo is None:
            parser.error("Provide a UTC start or an explicit offset.")
        print(json.dumps(schedule(start.astimezone(UTC), args.seconds, now), indent=2))
    except (ValueError, OverflowError):
        parser.error("Check the ISO start time and duration.")


if __name__ == "__main__":
    main()
