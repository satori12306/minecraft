from src.common.schemas import (
    AgentRequest,
    FusedPlan,
    LanguageInterpretation,
    VisionObservation,
)
from src.demo.pipeline import DemoPipeline
from src.fusion.interfaces import FusionModule
from src.language.interfaces import LanguageModule
from src.vision.interfaces import VisionModule


class FakeVision(VisionModule):
    @property
    def component_name(self) -> str:
        return "fake_vision"

    def analyze(self, request: AgentRequest) -> VisionObservation:
        return VisionObservation(request_id=request.request_id, summary="seen")


class FakeLanguage(LanguageModule):
    @property
    def component_name(self) -> str:
        return "fake_language"

    def parse(self, request: AgentRequest) -> LanguageInterpretation:
        return LanguageInterpretation(request_id=request.request_id, intent="observe")


class FakeFusion(FusionModule):
    @property
    def component_name(self) -> str:
        return "fake_fusion"

    def combine(
        self,
        vision: VisionObservation,
        language: LanguageInterpretation,
    ) -> FusedPlan:
        return FusedPlan(
            request_id=vision.request_id,
            action_plan="placeholder-plan",
            rationale=language.intent,
        )


def test_demo_pipeline_runs_against_contracts() -> None:
    pipeline = DemoPipeline(
        vision_module=FakeVision(),
        language_module=FakeLanguage(),
        fusion_module=FakeFusion(),
    )

    response = pipeline.run(AgentRequest(request_id="req-demo"))
    assert response.request_id == "req-demo"
    assert response.status == "placeholder"
