"""`add` command: insert a study session into the database."""

from __future__ import annotations

import argparse
from datetime import date
from typing import Optional

from .. import db


def register(subparsers: argparse._SubParsersAction) -> None:  # type: ignore
    parser = subparsers.add_parser("add", help="add a study session")
    parser.add_argument("--subject", required=True, help="subject studied")
    parser.add_argument("--minutes", "-m", required=True, type=int, help="duration in minutes")
    parser.add_argument("--date", help="date (YYYY-MM-DD); defaults to today")
    parser.add_argument("--notes", help="optional notes")
    parser.set_defaults(func=run)


def run(args: argparse.Namespace) -> int:
    db_path = getattr(args, "db", None)
    conn = db.connect(db_path)

    date_str = args.date or date.today().isoformat()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO sessions (subject, duration_minutes, date) VALUES (?, ?, ?)",
        (args.subject, args.minutes, date_str),
    )
    conn.commit()
    print(f"Added session: subject={args.subject} minutes={args.minutes} date={date_str}")
    return 0
