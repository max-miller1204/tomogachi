from __future__ import annotations

import sqlite3
from pathlib import Path

SCHEMA_VERSION = 1
BUSY_TIMEOUT_MS = 5000


def connect(db_path: Path) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.execute(f"PRAGMA busy_timeout = {BUSY_TIMEOUT_MS};")
    return conn


def migrate(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS meta (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        )
        """
    )
    version = conn.execute(
        "SELECT value FROM meta WHERE key = 'schema_version'"
    ).fetchone()
    current = int(version["value"]) if version else 0
    changed = current != SCHEMA_VERSION

    if current < 1:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS world (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                mode TEXT NOT NULL,
                rng_seed INTEGER NOT NULL,
                tick_seconds INTEGER NOT NULL,
                last_tick_ts INTEGER NOT NULL,
                tick_count INTEGER NOT NULL DEFAULT 0
            );

            CREATE TABLE IF NOT EXISTS pets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                species TEXT NOT NULL,
                alive INTEGER NOT NULL DEFAULT 1,
                hunger REAL NOT NULL,
                energy REAL NOT NULL,
                hygiene REAL NOT NULL,
                mood REAL NOT NULL,
                health REAL NOT NULL,
                trust REAL NOT NULL,
                last_event TEXT NOT NULL DEFAULT ''
            );

            CREATE TABLE IF NOT EXISTS event_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_ts INTEGER NOT NULL,
                level TEXT NOT NULL,
                message TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS productivity_checkins (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_ts INTEGER NOT NULL,
                note TEXT NOT NULL,
                score INTEGER NOT NULL
            );
            """
        )

    if changed:
        conn.execute(
            "INSERT OR REPLACE INTO meta (key, value) VALUES ('schema_version', ?)",
            (str(SCHEMA_VERSION),),
        )
        conn.commit()
