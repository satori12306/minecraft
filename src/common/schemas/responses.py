"""Response schemas shared across modules."""

from __future__ import annotations

from dataclasses import dataclass, field

from src.common.types import Metadata


@dataclass(slots=True)
class AgentResponse:
    """Top-level pipeline response."""

    request_id: str
    status: str
    message: str
    metadata: Metadata = field(default_factory=dict)
