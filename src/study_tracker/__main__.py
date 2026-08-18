"""CLI entrypoint for study-tracker.

Builds an argparse parser and dynamically registers subcommands from the
`study_tracker.commands` package. Each command module should expose a
`register(subparsers)` function and set `func` on the returned parser defaults.
"""
from __future__ import annotations

import argparse
import importlib
import pkgutil
from typing import Iterable

from . import commands as commands_pkg


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="study-tracker")
    subparsers = parser.add_subparsers(dest="command")

    # Dynamically discover command modules under the commands package and
    # let them register their subparsers.
    for _finder, name, _ispkg in pkgutil.iter_modules(commands_pkg.__path__):
        module = importlib.import_module(f"{commands_pkg.__name__}.{name}")
        if hasattr(module, "register"):
            module.register(subparsers)

    return parser


def main(argv: Iterable[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    if args.command in (None, "help"):
        parser.print_help()
        return 0

    func = getattr(args, "func", None)
    if not callable(func):
        print(f"No implementation for command: {args.command}")
        return 2

    result = func(args)
    return int(result or 0)


if __name__ == "__main__":
    raise SystemExit(main())
