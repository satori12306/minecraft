"""Vision service placeholder."""

from __future__ import annotations

from src.common.schemas import AgentRequest, VisionObservation
from src.vision.interfaces import VisionModule


class PlaceholderVisionService(VisionModule):
    """Placeholder vision service with no implementation."""

    @property
    def component_name(self) -> str:
        return "placeholder_vision_service"

    def analyze(self, request: AgentRequest) -> VisionObservation:
        raise NotImplementedError("TODO: implement vision analysis logic.")
