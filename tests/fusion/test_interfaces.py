import pytest

from src.common.schemas import LanguageInterpretation, VisionObservation
from src.fusion.service import PlaceholderFusionService


def test_placeholder_fusion_service_raises() -> None:
    service = PlaceholderFusionService()
    with pytest.raises(NotImplementedError):
        service.combine(
            VisionObservation(request_id="req-fusion", summary="placeholder"),
            LanguageInterpretation(request_id="req-fusion", intent="placeholder"),
        )
