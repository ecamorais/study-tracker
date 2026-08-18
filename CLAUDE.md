# Project: study-tracker

## Stack
- Python 3.x, argparse for CLI, sqlite3 for storage, csv module for export
- Tests: pytest

## Conventions
- Type hints on all function signatures
- One command per file under `commands/`
- No bare `except:` clauses
- All DB writes go through a single `db.py` module

## HILP rules (human-in-the-loop protocol) — Claude must follow these
- Always propose a plan first (plan mode). Never auto-run edits.
- Wait for explicit approval before writing/modifying files.
- Keep diffs small and scoped to the current task — no unrelated refactors.
- If a request is ambiguous, ask before proceeding rather than guessing.