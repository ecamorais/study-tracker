"""CSV export utilities for study-tracker.

Utilities ensure output directories exist and that CSV headers are written
even when no rows are provided.
"""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable, Mapping, List, Optional


def export_sessions_csv(
    rows: Iterable[Mapping[str, object]], file_path: Path, fieldnames: Optional[List[str]] = None
) -> None:
    """Export an iterable of mapping rows to CSV at `file_path`.

    - Creates parent directories if needed.
    - Writes header even if `rows` is empty. If `fieldnames` is not provided
      and rows are present, the header fields are inferred from the first row.
    """
    if not file_path.parent.exists():
        file_path.parent.mkdir(parents=True, exist_ok=True)

    iterator = iter(rows)
    try:
        first = next(iterator)
    except StopIteration:
        # No rows; write header only.
        if fieldnames is None:
            fieldnames = ["id", "subject", "duration_minutes", "date"]
        with file_path.open("w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=fieldnames)
            writer.writeheader()
        return

    # We have at least one row
    if fieldnames is None:
        fieldnames = list(first.keys())

    with file_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerow({k: first.get(k) for k in fieldnames})
        for row in iterator:
            writer.writerow({k: row.get(k) for k in fieldnames})
