import pytest

from src.common.schemas import AgentRequest
from src.language.service import PlaceholderLanguageService


def test_placeholder_language_service_raises() -> None:
    service = PlaceholderLanguageService()
    with pytest.raises(NotImplementedError):
        service.parse(AgentRequest(request_id="req-language"))
