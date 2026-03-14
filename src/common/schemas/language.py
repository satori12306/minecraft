"""Language output schemas."""

from __future__ import annotations

from dataclasses import dataclass, field

from src.common.types import Metadata


@dataclass(slots=True)
class LanguageInterpretation:
    """Structured output from the language module."""

    request_id: str
    intent: str
    arguments: dict[str, str] = field(default_factory=dict)
    metadata: Metadata = field(default_factory=dict)
