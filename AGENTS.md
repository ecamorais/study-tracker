# AGENTS.md — Agent customization for study-tracker

Purpose
- Provide concise, actionable guidance for AI coding agents working in this repository.

Quick tasks
- Run tests: `pytest`
- Run CLI entry (if present): `python -m <package>` or run command modules under `commands/`.

Key project conventions (summary — full details in CLAUDE.md)
- Type hints on all function signatures.
- One command per file under `commands/`.
- No bare `except:` clauses.
- All DB writes go through a single `db.py` module.

Human-in-the-loop (HILP) rules
- Follow the HILP rules in [CLAUDE.md](CLAUDE.md#L1). Agents must propose a plan before edits and wait for explicit approval.

How agents should behave (concise)
- Link, don't embed: Reference existing docs instead of copying them.
- Minimal edits: Keep diffs small and focused to the requested task.
- Preserve style: Follow repository conventions; do not refactor unrelated code.
- Verify: Run tests when making changes that affect behavior.

Where to look
- Primary repo notes: [CLAUDE.md](CLAUDE.md#L1)
- Source roots: look for `commands/`, `db.py`, and tests; prefer reading small files rather than searching large dumps.

Suggested next customizations
- Add `.github/copilot-instructions.md` for CI/run instructions if you want an organization-level default.
- Create a skill that exposes common commands (run-tests, run-lint, create-venv).

If you want, I can create `.github/copilot-instructions.md` or a short skill next — tell me which.