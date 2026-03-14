"""Vision output schemas."""

from __future__ import annotations

from dataclasses import dataclass, field

from src.common.types import Metadata


@dataclass(slots=True)
class VisionObservation:
    """Structured output from the vision module."""

    request_id: str
    summary: str
    detections: list[str] = field(default_factory=list)
    metadata: Metadata = field(default_factory=dict)
