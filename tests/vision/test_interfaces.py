import pytest

from src.common.schemas import AgentRequest
from src.vision.service import PlaceholderVisionService


def test_placeholder_vision_service_raises() -> None:
    service = PlaceholderVisionService()
    with pytest.raises(NotImplementedError):
        service.analyze(AgentRequest(request_id="req-vision"))
