#!/usr/bin/env python3
"""Local task registry and single-instance 60-second watchdog for Ryu 3D skills.

Uses only the Python standard library. It reports duplicate, stale, missing-
process, and recorded-failure conditions; it never kills/restarts user processes.
"""
from __future__ import annotations

import argparse
import json
import os
import sqlite3
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

DEFAULT_DB = Path(".ryu") / "task-registry.sqlite3"
ACTIVE_STATES = ("registered", "running", "blocked")
WATCHER_KEY = "project-watchdog"


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def parse_time(value: Optional[str]) -> Optional[datetime]:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None


def process_alive(pid: Optional[int]) -> Optional[bool]:
    if not pid:
        return None
    try:
        os.kill(int(pid), 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except (OSError, ValueError):
        return None


def connect(db_path: Path) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path), timeout=15)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            task_id TEXT PRIMARY KEY,
            dedupe_key TEXT NOT NULL,
            title TEXT NOT NULL,
            status TEXT NOT NULL CHECK(status IN ('registered','running','blocked','completed','failed')),
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            last_heartbeat TEXT NOT NULL,
            current_step TEXT,
            process_id INTEGER,
            output_path TEXT,
            error TEXT,
            attempt INTEGER NOT NULL DEFAULT 1,
            parent_task_id TEXT
        );
        CREATE INDEX IF NOT EXISTS idx_tasks_dedupe_status ON tasks(dedupe_key, status);
        CREATE INDEX IF NOT EXISTS idx_tasks_heartbeat ON tasks(last_heartbeat);
        CREATE TABLE IF NOT EXISTS events (
            event_id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_id TEXT NOT NULL,
            event_type TEXT NOT NULL,
            event_at TEXT NOT NULL,
            details TEXT,
            FOREIGN KEY(task_id) REFERENCES tasks(task_id)
        );
        CREATE TABLE IF NOT EXISTS watcher_leases (
            lease_key TEXT PRIMARY KEY,
            process_id INTEGER NOT NULL,
            started_at TEXT NOT NULL,
            last_seen TEXT NOT NULL,
            interval_seconds INTEGER NOT NULL
        );
        """
    )
    return conn


def emit(payload: Any) -> None:
    print(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), flush=True)


def row_to_dict(row: sqlite3.Row) -> Dict[str, Any]:
    item = dict(row)
    item["process_alive"] = process_alive(item.get("process_id"))
    return item


def record_event(conn: sqlite3.Connection, task_id: str, event_type: str, details: Optional[Dict[str, Any]] = None) -> None:
    conn.execute(
        "INSERT INTO events(task_id,event_type,event_at,details) VALUES(?,?,?,?)",
        (task_id, event_type, utc_now(), json.dumps(details or {}, ensure_ascii=False)),
    )


def cmd_init(args: argparse.Namespace) -> int:
    with connect(args.db):
        pass
    emit({"ok": True, "database": str(args.db.resolve()), "initialized": True})
    return 0


def cmd_register(args: argparse.Namespace) -> int:
    task_id = args.task_id or str(uuid.uuid4())
    now = utc_now()
    with connect(args.db) as conn:
        conn.execute("BEGIN IMMEDIATE")
        existing = conn.execute(
            "SELECT * FROM tasks WHERE dedupe_key=? AND status IN ('registered','running','blocked') ORDER BY created_at LIMIT 1",
            (args.dedupe_key,),
        ).fetchone()
        if existing:
            emit({"ok": True, "duplicate": True, "message": "An active task with this dedupe_key already exists; reuse it instead of starting a duplicate.", "task": row_to_dict(existing)})
            return 3
        if conn.execute("SELECT 1 FROM tasks WHERE task_id=?", (task_id,)).fetchone():
            emit({"ok": False, "error": f"task_id already exists: {task_id}"})
            return 2
        conn.execute(
            "INSERT INTO tasks(task_id,dedupe_key,title,status,created_at,updated_at,last_heartbeat,current_step,process_id,attempt,parent_task_id) VALUES(?,?,?,?,?,?,?,?,?,?,?)",
            (task_id, args.dedupe_key, args.title, "registered", now, now, now, "registered", args.pid, args.attempt, args.parent_task_id),
        )
        record_event(conn, task_id, "registered", {"title": args.title, "dedupe_key": args.dedupe_key})
        row = conn.execute("SELECT * FROM tasks WHERE task_id=?", (task_id,)).fetchone()
    emit({"ok": True, "duplicate": False, "task": row_to_dict(row)})
    return 0


def update_task(args: argparse.Namespace, status: Optional[str], event_type: str) -> int:
    now = utc_now()
    fields = ["updated_at=?", "last_heartbeat=?"]
    values: List[Any] = [now, now]
    for arg, column in (("step", "current_step"), ("pid", "process_id"), ("output", "output_path"), ("error", "error")):
        value = getattr(args, arg, None)
        if value is not None:
            fields.append(f"{column}=?")
            values.append(value)
    if status:
        fields.append("status=?")
        values.append(status)
    values.append(args.task_id)
    with connect(args.db) as conn:
        cur = conn.execute(f"UPDATE tasks SET {', '.join(fields)} WHERE task_id=?", values)
        if cur.rowcount == 0:
            emit({"ok": False, "error": f"Unknown task_id: {args.task_id}"})
            return 2
        details = {k: getattr(args, k, None) for k in ("step", "pid", "output", "error") if getattr(args, k, None) is not None}
        record_event(conn, args.task_id, event_type, details)
        row = conn.execute("SELECT * FROM tasks WHERE task_id=?", (args.task_id,)).fetchone()
    emit({"ok": True, "task": row_to_dict(row)})
    return 0


def cmd_heartbeat(args: argparse.Namespace) -> int:
    return update_task(args, "running", "heartbeat")


def cmd_blocked(args: argparse.Namespace) -> int:
    return update_task(args, "blocked", "blocked")


def cmd_complete(args: argparse.Namespace) -> int:
    return update_task(args, "completed", "completed")


def cmd_fail(args: argparse.Namespace) -> int:
    return update_task(args, "failed", "failed")


def cmd_status(args: argparse.Namespace) -> int:
    with connect(args.db) as conn:
        rows = conn.execute("SELECT * FROM tasks WHERE (? IS NULL OR task_id=?) ORDER BY created_at DESC LIMIT 100", (args.task_id, args.task_id)).fetchall()
        lease = conn.execute("SELECT * FROM watcher_leases WHERE lease_key=?", (WATCHER_KEY,)).fetchone()
    now = datetime.now(timezone.utc)
    tasks = []
    for row in rows:
        item = row_to_dict(row)
        heartbeat = parse_time(item.get("last_heartbeat"))
        age = (now - heartbeat).total_seconds() if heartbeat else None
        item["heartbeat_age_seconds"] = round(age, 1) if age is not None else None
        item["stale"] = bool(item["status"] in ACTIVE_STATES and age is not None and age > args.stale_after)
        tasks.append(item)
    watcher = None
    if lease:
        watcher = dict(lease)
        watcher["process_alive"] = process_alive(watcher["process_id"])
        last_seen = parse_time(watcher["last_seen"])
        age = (now - last_seen).total_seconds() if last_seen else None
        watcher["lease_age_seconds"] = round(age, 1) if age is not None else None
        watcher["fresh"] = bool(age is not None and age <= max(watcher["interval_seconds"] * 3, 90) and watcher["process_alive"] is not False)
    emit({"ok": True, "database": str(args.db.resolve()), "watcher": watcher, "tasks": tasks})
    return 0


def acquire_watcher_lease(db: Path, interval: int) -> tuple[bool, Optional[Dict[str, Any]]]:
    pid = os.getpid()
    now = utc_now()
    with connect(db) as conn:
        conn.execute("BEGIN IMMEDIATE")
        lease = conn.execute("SELECT * FROM watcher_leases WHERE lease_key=?", (WATCHER_KEY,)).fetchone()
        if lease:
            last_seen = parse_time(lease["last_seen"])
            age = (datetime.now(timezone.utc) - last_seen).total_seconds() if last_seen else 10**9
            alive = process_alive(lease["process_id"])
            fresh = age <= max(int(lease["interval_seconds"]) * 3, 90)
            if fresh and alive is not False and lease["process_id"] != pid:
                return False, dict(lease)
            conn.execute("DELETE FROM watcher_leases WHERE lease_key=?", (WATCHER_KEY,))
        conn.execute(
            "INSERT INTO watcher_leases(lease_key,process_id,started_at,last_seen,interval_seconds) VALUES(?,?,?,?,?)",
            (WATCHER_KEY, pid, now, now, interval),
        )
    return True, None


def release_watcher_lease(db: Path) -> None:
    with connect(db) as conn:
        conn.execute("DELETE FROM watcher_leases WHERE lease_key=? AND process_id=?", (WATCHER_KEY, os.getpid()))


def scan_registry(
    db: Path,
    stale_after: int,
    since: str,
    seen_alerts: set,
    include_recent_failures: bool = False,
) -> Dict[str, int]:
    """Perform one actual registry scan and emit deduplicated alerts."""
    with connect(db) as conn:
        rows = conn.execute(
            "SELECT * FROM tasks WHERE status IN ('registered','running','blocked') ORDER BY created_at"
        ).fetchall()
        duplicate_groups = conn.execute(
            "SELECT dedupe_key, COUNT(*) AS n FROM tasks "
            "WHERE status IN ('registered','running','blocked') "
            "GROUP BY dedupe_key HAVING COUNT(*) > 1"
        ).fetchall()
        if include_recent_failures:
            failed_rows = conn.execute(
                "SELECT * FROM tasks WHERE status='failed' ORDER BY updated_at DESC LIMIT 20"
            ).fetchall()
        else:
            failed_rows = conn.execute(
                "SELECT * FROM tasks WHERE status='failed' AND updated_at>=? ORDER BY updated_at",
                (since,),
            ).fetchall()

    now = datetime.now(timezone.utc)
    stale_count = 0
    for group in duplicate_groups:
        key = (group["dedupe_key"], "duplicate")
        if key not in seen_alerts:
            emit({
                "alert": "duplicate_active_tasks",
                "dedupe_key": group["dedupe_key"],
                "active_count": group["n"],
                "action": "Inspect records and verify process ownership before resuming or stopping anything.",
            })
            seen_alerts.add(key)
    for row in failed_rows:
        key = (row["task_id"], "failed")
        if key not in seen_alerts:
            emit({
                "alert": "task_failed",
                "task_id": row["task_id"],
                "title": row["title"],
                "error": row["error"],
                "action": "Inspect the recorded error and output/checkpoint before retrying.",
            })
            seen_alerts.add(key)
    for row in rows:
        task = row_to_dict(row)
        heartbeat = parse_time(task.get("last_heartbeat"))
        age = (now - heartbeat).total_seconds() if heartbeat else None
        if age is not None and age > stale_after:
            stale_count += 1
            key = (task["task_id"], "stale")
            if key not in seen_alerts:
                emit({
                    "alert": "possible_stale_task",
                    "task_id": task["task_id"],
                    "title": task["title"],
                    "status": task["status"],
                    "heartbeat_age_seconds": round(age, 1),
                    "process_alive": task["process_alive"],
                    "action": "Inspect logs/output/checkpoints; do not start a duplicate or kill a live process without verification.",
                })
                seen_alerts.add(key)
        if task["process_alive"] is False:
            key = (task["task_id"], "process_missing")
            if key not in seen_alerts:
                emit({
                    "alert": "recorded_process_not_found",
                    "task_id": task["task_id"],
                    "pid": task["process_id"],
                    "action": "Verify task output and mark completed/failed; only retry after confirming the process ended.",
                })
                seen_alerts.add(key)
    return {
        "active_tasks": len(rows),
        "duplicate_groups": len(duplicate_groups),
        "recent_failed_tasks": len(failed_rows),
        "stale_tasks": stale_count,
    }


def cmd_watch(args: argparse.Namespace) -> int:
    acquired, existing = acquire_watcher_lease(args.db, args.interval)
    if not acquired:
        emit({"watchdog": "already_running", "initial_check": "not_owned", "lease": existing, "database": str(args.db.resolve())})
        return 4
    started = utc_now()
    seen_alerts = set()
    try:
        # A real initial database/task scan is completed before reporting the
        # watcher as active. This keeps the activation notice honest.
        initial_scan = scan_registry(
            args.db, args.stale_after, started, seen_alerts, include_recent_failures=True
        )
        emit({
            "watchdog": "started",
            "initial_check": "ok",
            "initial_scan": initial_scan,
            "process_id": os.getpid(),
            "interval_seconds": args.interval,
            "stale_after_seconds": args.stale_after,
            "database": str(args.db.resolve()),
        })
        while True:
            time.sleep(args.interval)
            now_text = utc_now()
            with connect(args.db) as conn:
                conn.execute("BEGIN IMMEDIATE")
                lease_update = conn.execute(
                    "UPDATE watcher_leases SET last_seen=?, interval_seconds=? WHERE lease_key=? AND process_id=?",
                    (now_text, args.interval, WATCHER_KEY, os.getpid()),
                )
                if lease_update.rowcount != 1:
                    emit({"watchdog": "lease_lost", "action": "stop_this_watcher_and_verify_the_active_lease"})
                    return 5
            scan_registry(args.db, args.stale_after, started, seen_alerts)
    except KeyboardInterrupt:
        emit({"watchdog": "stopped"})
        return 0
    finally:
        release_watcher_lease(args.db)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Ryu 3D skills local task registry and watchdog")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB, help=f"registry path (pass the same absolute project DB to both skills; default: {DEFAULT_DB})")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("init", help="initialize registry")
    p.set_defaults(func=cmd_init)
    p = sub.add_parser("register", help="register a task; active duplicate keys are rejected")
    p.add_argument("--title", required=True)
    p.add_argument("--dedupe-key", required=True)
    p.add_argument("--task-id")
    p.add_argument("--pid", type=int, help="actual long-running worker PID only")
    p.add_argument("--attempt", type=int, default=1)
    p.add_argument("--parent-task-id")
    p.set_defaults(func=cmd_register)
    for name, fn in (("heartbeat", cmd_heartbeat), ("blocked", cmd_blocked), ("complete", cmd_complete), ("fail", cmd_fail)):
        p = sub.add_parser(name, help=f"mark task {name}")
        p.add_argument("--task-id", required=True)
        p.add_argument("--step")
        p.add_argument("--pid", type=int)
        p.add_argument("--output")
        p.add_argument("--error")
        p.set_defaults(func=fn)
    p = sub.add_parser("status", help="show task and watcher status")
    p.add_argument("--task-id")
    p.add_argument("--stale-after", type=int, default=180)
    p.set_defaults(func=cmd_status)
    p = sub.add_parser("watch", help="poll the registry (default 60-second interval; one watcher per DB)")
    p.add_argument("--interval", type=int, default=60)
    p.add_argument("--stale-after", type=int, default=180)
    p.set_defaults(func=cmd_watch)
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if getattr(args, "interval", 1) < 1:
        parser.error("--interval must be >= 1")
    if getattr(args, "stale_after", 1) < 1:
        parser.error("--stale-after must be >= 1")
    args.db = args.db.expanduser().resolve()
    try:
        return int(args.func(args))
    except sqlite3.Error as exc:
        emit({"ok": False, "error": f"SQLite error: {exc}"})
        return 2


if __name__ == "__main__":
    sys.exit(main())
