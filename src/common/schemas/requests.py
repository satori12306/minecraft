"""Request schemas shared across modules."""

from __future__ import annotations

from dataclasses import dataclass, field

from src.common.types import Metadata


@dataclass(slots=True)
class AgentRequest:
    """Common request passed into the pipeline."""

    request_id: str
    text_command: str | None = None
    image_path: str | None = None
    metadata: Metadata = field(default_factory=dict)
