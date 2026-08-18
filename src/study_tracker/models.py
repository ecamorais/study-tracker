"""Domain models for study-tracker.

Simple dataclasses describing stored entities.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class StudySession:
    id: Optional[int]
    started_at: datetime
    duration_minutes: int
    notes: Optional[str] = None
