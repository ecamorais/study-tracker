"""Configuration helpers for study-tracker."""

from __future__ import annotations

from pathlib import Path
import os
from typing import Optional


def default_db_path() -> Path:
    env = os.environ.get("STUDY_TRACKER_DB")
    if env:
        return Path(env)
    return Path.home() / ".study_tracker.db"
