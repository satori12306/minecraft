"""Configuration loading placeholders."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class ConfigReference:
    """Reference to a configuration file."""

    path: Path


def load_config(path: str | Path) -> ConfigReference:
    """Return a typed reference to a configuration file."""
    return ConfigReference(path=Path(path))
