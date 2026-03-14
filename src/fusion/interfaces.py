"""Fusion interfaces."""

from __future__ import annotations

from abc import ABC, abstractmethod

from src.common.protocols import ModuleComponent
from src.common.schemas import FusedPlan, LanguageInterpretation, VisionObservation


class FusionModule(ModuleComponent, ABC):
    """Contract for fusion modules."""

    @abstractmethod
    def combine(
        self,
        vision: VisionObservation,
        language: LanguageInterpretation,
    ) -> FusedPlan:
        """Combine structured outputs into a fused plan."""
