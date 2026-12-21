"""Standalone fictional journeys for reversible tests. Use disposable databases only."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
import json
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
from threading import Barrier
from typing import NamedTuple


class Result(NamedTuple):
    status: str
    detail: str = ""


@contextmanager
def database(path, *, write=False):
    connection = sqlite3.connect(path, timeout=5)
    try:
        with connection:
            if write:
                connection.execute("BEGIN IMMEDIATE")
            yield connection
    finally:
        connection.close()


class AuthorizedRecords:
    def __init__(self, path):
        self.path = path
        with database(path) as db:
            db.execute("CREATE TABLE IF NOT EXISTS grants (actor TEXT PRIMARY KEY, allowed INTEGER NOT NULL)")

    def set_access(self, actor, allowed):
        with database(self.path, write=True) as db:
            db.execute("INSERT OR REPLACE INTO grants VALUES (?, ?)", (actor, allowed))

    def may_write(self, db, actor):
        grant = db.execute("SELECT allowed FROM grants WHERE actor = ?", (actor,)).fetchone()
        return grant == (1,)


class Reservations(AuthorizedRecords):
    def __init__(self, path):
        super().__init__(path)
        with database(path) as db:
            db.execute("""CREATE TABLE IF NOT EXISTS bookings (
                request TEXT PRIMARY KEY, actor TEXT, room TEXT, start INTEGER, end INTEGER,
                notification TEXT DEFAULT 'pending'
            )""")

    def website(self, request, actor, room, start, end):
        return self._reserve(request, actor, room, start, end)

    def desk(self, request, actor, room, start, end):
        return self._reserve(request, actor, room, start, end)

    def import_row(self, request, actor, room, start, end):
        return self._reserve(request, actor, room, start, end)

    def callback(self, request, actor, room, start, end):
        return self._reserve(request, actor, room, start, end)

    def _reserve(self, request, actor, room, start, end):
        if not request or not room or not isinstance(start, int) or not isinstance(end, int) or start >= end:
            return Result("invalid", "Supply a request, room and increasing integer time range")
        payload = (actor, room, start, end)
        with database(self.path, write=True) as db:
            if not self.may_write(db, actor):
                return Result("forbidden", "Verify booking permission with the desk lead")
            existing = db.execute(
                "SELECT actor, room, start, end FROM bookings WHERE request = ?", (request,),
            ).fetchone()
            if existing is not None:
                if payload == existing:
                    return Result("accepted", request)
                return Result("changed retry", "Use the original request or start a new one")
            overlap = db.execute(
                "SELECT 1 FROM bookings WHERE room = ? AND start < ? AND end > ? LIMIT 1",
                (room, end, start),
            ).fetchone()
            if overlap:
                return Result("conflict", "Choose another time or room")
            db.execute("INSERT INTO bookings (request, actor, room, start, end) VALUES (?, ?, ?, ?, ?)",
                       (request, *payload))
            return Result("accepted", request)

    def keys(self):
        with database(self.path) as db:
            return [row[0] for row in db.execute("SELECT request FROM bookings ORDER BY request")]

    def notify(self, request, fake_delivery):
        with database(self.path, write=True) as db:
            record = db.execute("SELECT notification FROM bookings WHERE request = ?", (request,)).fetchone()
            if record is None:
                return Result("missing", "Check the original request")
            if record == ("delivered",):
                return Result("delivered", request)
            if not fake_delivery(request):
                return Result("pending", "Retry confirmation for the existing booking")
            db.execute("UPDATE bookings SET notification = 'delivered' WHERE request = ?", (request,))
            return Result("delivered", request)


class InspectionServer(AuthorizedRecords):
    def __init__(self, path):
        super().__init__(path)
        with database(path) as db:
            db.execute("CREATE TABLE IF NOT EXISTS inspection (id INTEGER PRIMARY KEY, version INTEGER, note TEXT)")
            db.execute("INSERT OR IGNORE INTO inspection VALUES (1, 1, 'No changes recorded')")
            db.execute("""CREATE TABLE IF NOT EXISTS submissions (
                ticket TEXT PRIMARY KEY, actor TEXT, base INTEGER, note TEXT, accepted_version INTEGER
            )""")

    def current(self):
        with database(self.path) as db:
            return db.execute("SELECT version, note FROM inspection WHERE id = 1").fetchone()

    def submit(self, ticket, actor, base, note):
        with database(self.path, write=True) as db:
            if not self.may_write(db, actor):
                return Result("rejected", "Access revoked or missing. Contact the inspection lead.")
            payload = (actor, base, note)
            existing = db.execute(
                "SELECT actor, base, note, accepted_version FROM submissions WHERE ticket = ?", (ticket,),
            ).fetchone()
            if existing is not None:
                if payload == existing[:3]:
                    return Result("accepted", f"revision {existing[3]}")
                return Result("changed retry", "Keep the original request. Resolve changed data separately.")
            (current_version,) = db.execute("SELECT version FROM inspection WHERE id = 1").fetchone()
            if current_version != base:
                return Result("needs review", "Inspection lead must review the newer edit")
            revision = current_version + 1
            db.execute("UPDATE inspection SET version = ?, note = ? WHERE id = 1", (revision, note))
            db.execute("INSERT INTO submissions VALUES (?, ?, ?, ?, ?)", (ticket, *payload, revision))
            return Result("accepted", f"revision {revision}")


class InspectionDevice:
    def __init__(self, path):
        self.path = path
        with database(path) as db:
            db.execute("""CREATE TABLE IF NOT EXISTS queue (
                ticket TEXT PRIMARY KEY, actor TEXT, base INTEGER, note TEXT, status TEXT, detail TEXT
            )""")

    def save(self, ticket, actor, base, note):
        payload = (actor, base, note)
        with database(self.path, write=True) as db:
            previous = db.execute("SELECT actor, base, note FROM queue WHERE ticket = ?", (ticket,)).fetchone()
            if previous is not None and previous != payload:
                raise ValueError("changed retry: keep the original queued edit for review")
            db.execute("INSERT OR IGNORE INTO queue VALUES (?, ?, ?, ?, 'pending', 'Saved on this device')",
                       (ticket, *payload))
        return self.state(ticket)

    def state(self, ticket):
        with database(self.path) as db:
            row = db.execute("SELECT status, detail FROM queue WHERE ticket = ?", (ticket,)).fetchone()
        return Result(*row) if row is not None else Result("missing", "This local copy does not contain the edit")

    def sync(self, ticket, server, *, lose_ack=False):
        return self._send(ticket, server, expected="pending", lose_ack=lose_ack)

    def retry_rejected(self, ticket, server):
        """Explicitly recheck authority and send the unchanged rejected request."""
        return self._send(ticket, server, expected="rejected")

    def _send(self, ticket, server, *, expected, lose_ack=False):
        with database(self.path, write=True) as db:
            row = db.execute("SELECT actor, base, note, status, detail FROM queue WHERE ticket = ?", (ticket,)).fetchone()
            if row is None:
                return Result("missing", "Open the queue on the original device")
            actor, base, note, status, detail = row
            if status != expected:
                return Result(status, detail)
            result = server.submit(ticket, actor, base, note)
            if lose_ack:
                result = Result("pending", "Remains queued until the server confirms")
            if result != (status, detail):
                db.execute("UPDATE queue SET status = ?, detail = ? WHERE ticket = ?", (*result, ticket))
            return result


class RuntimeMove:
    """Model two writers and an atomic install/recovery step in a test copy."""

    schemas = {"hosted": "hosted", "on-site": "onsite"}

    def __init__(self, root, *, stop_owner):
        self.root = Path(root)
        self.control = self.root / "migration-control.db"
        with database(self.control, write=True) as db:
            db.execute("CREATE TABLE IF NOT EXISTS writer (id INTEGER PRIMARY KEY, active TEXT, stop_owner TEXT)")
            db.execute("INSERT OR IGNORE INTO writer VALUES (1, 'hosted', ?)", (stop_owner,))
        for schema in self.schemas.values():
            with database(self.root / f"{schema}.db") as db:
                db.execute("CREATE TABLE IF NOT EXISTS records (key TEXT PRIMARY KEY, value TEXT)")

    def authoritative(self):
        with database(self.control) as db:
            return db.execute("SELECT active FROM writer WHERE id = 1").fetchone()[0]

    def records(self, writer):
        schema = self.schemas[writer]
        with database(self.root / f"{schema}.db") as db:
            return dict(db.execute("SELECT key, value FROM records ORDER BY key"))

    def write(self, writer, key, value):
        schema = self.schemas[writer]
        with database(self.control) as db:
            db.execute(f"ATTACH DATABASE ? AS {schema}", (str(self.root / f"{schema}.db"),))
            db.execute("BEGIN IMMEDIATE")
            (active,) = db.execute("SELECT active FROM writer WHERE id = 1").fetchone()
            if writer != active:
                return Result("held", f"Active writer is {active}")
            db.execute(f"INSERT OR REPLACE INTO {schema}.records VALUES (?, ?)", (key, value))
            return Result("accepted", key)

    def switch(self, target, *, actor):
        target_schema = self.schemas[target]
        with database(self.control) as db:
            for schema in self.schemas.values():
                db.execute(f"ATTACH DATABASE ? AS {schema}", (str(self.root / f"{schema}.db"),))
            db.execute("BEGIN IMMEDIATE")
            source, owner = db.execute("SELECT active, stop_owner FROM writer WHERE id = 1").fetchone()
            if actor != owner:
                return Result("forbidden", f"{owner} owns stop and recovery")
            source_schema = self.schemas[source]
            rows = list(db.execute(f"SELECT key, value FROM {source_schema}.records ORDER BY key"))
            if source != target:
                db.execute(f"DELETE FROM {target_schema}.records")
                db.executemany(f"INSERT INTO {target_schema}.records VALUES (?, ?)", rows)
            verified = list(db.execute(f"SELECT key, value FROM {target_schema}.records ORDER BY key"))
            if verified != rows:
                raise RuntimeError("Reconciliation failed. Keep the current writer active.")
            db.execute("UPDATE writer SET active = ? WHERE id = 1", (target,))
            return Result("reconciled", f"{len(rows)} record(s)")


def booking_demo(root):
    ledger = Reservations(root / "booking.db")
    ledger.set_access("clerk", True)
    starts = Barrier(4)

    def reserve(writer, number):
        starts.wait(timeout=5)
        return writer(f"b{number}", "clerk", "Elm", number, 10)

    writers = (ledger.website, ledger.desk, ledger.import_row, ledger.callback)
    with ThreadPoolExecutor(max_workers=len(writers)) as workers:
        attempts = [workers.submit(reserve, writer, number) for number, writer in enumerate(writers)]
        results = {writer.__name__: future.result(timeout=10) for writer, future in zip(writers, attempts)}
    (booking,) = ledger.keys()
    restarted = Reservations(root / "booking.db")
    return {"competing_writers": results, "confirmed_booking": booking,
            "lost_notification": ledger.notify(booking, lambda _: False),
            "recovered_notification": restarted.notify(booking, lambda _: True)}


def inspection_demo(root):
    remote = InspectionServer(root / "server.db")
    remote.set_access("inspector", True)
    device = InspectionDevice(root / "device.db")
    queued = device.save("edit", "inspector", 1, "Recheck bracket")
    restarted = InspectionDevice(root / "device.db")
    pending = restarted.sync("edit", remote, lose_ack=True)
    accepted = restarted.sync("edit", remote)
    return {"saved_locally": queued, "lost_confirmation": pending, "retried": accepted,
            "authoritative_inspection": remote.current()}


def migration_demo(root):
    move = RuntimeMove(root, stop_owner="operator")
    move.write("hosted", "before", "First record")
    forward = move.switch("on-site", actor="operator")
    move.write("on-site", "later", "After cutover")
    reverse = move.switch("hosted", actor="operator")
    return {"stop_owner": "operator", "forward": forward, "recovery": reverse,
            "active_writer": move.authoritative(), "reconciled_records": move.records("hosted")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    demos = {"booking": booking_demo, "offline": inspection_demo, "migration": migration_demo}
    parser.add_argument("journey", choices=demos)
    args = parser.parse_args()
    with TemporaryDirectory(prefix="builders-lens-demo-") as directory:
        observed = demos[args.journey](Path(directory))
    print(json.dumps({"environment": "synthetic local SQLite test copy", "observed": observed}, indent=2))


if __name__ == "__main__":
    main()
