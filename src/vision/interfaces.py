"""Vision interfaces."""

from __future__ import annotations

from abc import ABC, abstractmethod

from src.common.protocols import ModuleComponent
from src.common.schemas import AgentRequest, VisionObservation


class VisionModule(ModuleComponent, ABC):
    """Contract for vision modules."""

    @abstractmethod
    def analyze(self, request: AgentRequest) -> VisionObservation:
        """Produce a structured vision observation."""
