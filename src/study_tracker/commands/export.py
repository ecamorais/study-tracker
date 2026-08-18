"""`export` command: export sessions to CSV."""

from __future__ import annotations

import argparse
from typing import List

from .. import db, export
from pathlib import Path
import sys


def register(subparsers: argparse._SubParsersAction) -> None:  # type: ignore
    parser = subparsers.add_parser("export", help="export sessions to CSV")
    parser.add_argument("--output", "-o", required=True, type=Path, help="output CSV path")
    parser.add_argument("--subject", help="filter by subject")
    parser.add_argument("--from", dest="from_date", help="start date (YYYY-MM-DD)")
    parser.add_argument("--to", dest="to_date", help="end date (YYYY-MM-DD)")
    parser.set_defaults(func=run)


def _build_query(args) -> (str, List):
    sql = "SELECT id, subject, duration_minutes, date FROM sessions"
    where = []
    params: List = []
    if args.subject:
        where.append("subject = ?")
        params.append(args.subject)
    if args.from_date:
        where.append("date >= ?")
        params.append(args.from_date)
    if args.to_date:
        where.append("date <= ?")
        params.append(args.to_date)
    if where:
        sql += " WHERE " + " AND ".join(where)
    sql += " ORDER BY date DESC"
    return sql, params


def run(args: argparse.Namespace) -> int:
    conn = db.connect(getattr(args, "db", None))
    cur = conn.cursor()
    sql, params = _build_query(args)
    cur.execute(sql, params)
    rows = cur.fetchall()

    # Convert to list of dicts
    keys = ["id", "subject", "duration_minutes", "date"]
    dict_rows = [dict(zip(keys, r)) for r in rows]

    try:
        export.export_sessions_csv(dict_rows, args.output)
        print(f"Exported {len(dict_rows)} rows to {args.output}")
        return 0
    except Exception as exc:  # pragma: no cover - basic CLI error handling
        print(f"Failed to export CSV: {exc}", file=sys.stderr)
        return 2
