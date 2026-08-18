"""Database helpers for study-tracker.

Provides a single place for SQLite connections and schema management.
All DB writes should go through functions in this module.
"""

from __future__ import annotations

import sqlite3

from pathlib import Path
from typing import Optional

from .config import default_db_path


DB_SCHEMA = """
CREATE TABLE IF NOT EXISTS sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject TEXT NOT NULL,
    duration_minutes INTEGER NOT NULL,
    date TEXT NOT NULL
);
"""


def connect(db_path: Optional[Path] = None) -> sqlite3.Connection:
    path = db_path or default_db_path()
    conn = sqlite3.connect(path)
    init_db(conn)
    return conn


def init_db(conn: sqlite3.Connection) -> None:
    cur = conn.cursor()
    cur.executescript(DB_SCHEMA)
    conn.commit()
