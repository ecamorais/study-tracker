"""`list` command: query and display sessions."""

from __future__ import annotations

import argparse
from typing import List, Tuple

from .. import db


def register(subparsers: argparse._SubParsersAction) -> None:  # type: ignore
    parser = subparsers.add_parser("list", help="list study sessions")
    parser.add_argument("--subject", help="filter by subject")
    parser.add_argument("--from", dest="from_date", help="start date (YYYY-MM-DD)")
    parser.add_argument("--to", dest="to_date", help="end date (YYYY-MM-DD)")
    parser.add_argument("--limit", type=int, help="limit results")
    parser.set_defaults(func=run)


def _build_query(args) -> Tuple[str, List]:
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
    if args.limit:
        sql += " LIMIT ?"
        params.append(args.limit)
    return sql, params


def run(args: argparse.Namespace) -> int:
    conn = db.connect(getattr(args, "db", None))
    cur = conn.cursor()
    sql, params = _build_query(args)
    cur.execute(sql, params)
    rows = cur.fetchall()

    # Print CSV-like output
    print("id,subject,duration_minutes,date")
    for r in rows:
        print(",".join(str(x) for x in r))

    return 0
