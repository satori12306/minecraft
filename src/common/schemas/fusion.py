"""Fusion output schemas."""

from __future__ import annotations

from dataclasses import dataclass, field

from src.common.types import Metadata


@dataclass(slots=True)
class FusedPlan:
    """Structured output after combining module results."""

    request_id: str
    action_plan: str
    rationale: str
    metadata: Metadata = field(default_factory=dict)
