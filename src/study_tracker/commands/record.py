"""`record` command placeholder.

This module should implement `register(subparsers)` and `run(args)`.
"""

from __future__ import annotations

import argparse


def register(subparsers: argparse._SubParsersAction) -> None:  # type: ignore
    parser = subparsers.add_parser("record", help="record a study session")
    parser.add_argument("--minutes", type=int, help="minutes studied")
    parser.set_defaults(func=run)


def run(args: argparse.Namespace) -> int:
    print("record command not implemented")
    return 0
