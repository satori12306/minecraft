"""Demo pipeline placeholder."""

from __future__ import annotations

from dataclasses import dataclass

from src.common.schemas import (
    AgentRequest,
    AgentResponse,
    FusedPlan,
    LanguageInterpretation,
    VisionObservation,
)
from src.fusion.interfaces import FusionModule
from src.language.interfaces import LanguageModule
from src.vision.interfaces import VisionModule


@dataclass(slots=True)
class DemoPipeline:
    """Thin orchestration layer across the module contracts."""

    vision_module: VisionModule
    language_module: LanguageModule
    fusion_module: FusionModule

    def run(self, request: AgentRequest) -> AgentResponse:
        """Execute the module chain using the declared interfaces."""
        vision_result: VisionObservation = self.vision_module.analyze(request)
        language_result: LanguageInterpretation = self.language_module.parse(request)
        fused_result: FusedPlan = self.fusion_module.combine(vision_result, language_result)

        return AgentResponse(
            request_id=request.request_id,
            status="placeholder",
            message=f"Pipeline skeleton executed for plan: {fused_result.action_plan}",
        )
