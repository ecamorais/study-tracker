"""Commands package for study-tracker.

Each command should live in its own module and offer a `register(subparsers)`
function that attaches an `argparse` subparser and a `run(args)` function.
Modules are imported here so that tools which inspect the package see available
commands. New commands should be added to this list.
"""

from . import record, add, list as list_cmd, export

__all__ = ["record", "add", "list", "export"]
