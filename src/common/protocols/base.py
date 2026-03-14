"""Abstract cross-module contracts."""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path


class ConfigurableComponent(ABC):
    """Contract for components initialized from configuration."""

    @abstractmethod
    def configure(self, config_path: Path) -> None:
        """Configure the component from a file path."""


class ModuleComponent(ABC):
    """Base contract for named module components."""

    @property
    @abstractmethod
    def component_name(self) -> str:
        """Return a stable component name."""
