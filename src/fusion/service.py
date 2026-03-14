"""Fusion service placeholder."""

from __future__ import annotations

from src.common.schemas import FusedPlan, LanguageInterpretation, VisionObservation
from src.fusion.interfaces import FusionModule


class PlaceholderFusionService(FusionModule):
    """Placeholder fusion service with no implementation."""

    @property
    def component_name(self) -> str:
        return "placeholder_fusion_service"

    def combine(
        self,
        vision: VisionObservation,
        language: LanguageInterpretation,
    ) -> FusedPlan:
        raise NotImplementedError("TODO: implement fusion strategy.")
