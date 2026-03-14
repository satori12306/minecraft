"""Language service placeholder."""

from __future__ import annotations

from src.common.schemas import AgentRequest, LanguageInterpretation
from src.language.interfaces import LanguageModule


class PlaceholderLanguageService(LanguageModule):
    """Placeholder language service with no implementation."""

    @property
    def component_name(self) -> str:
        return "placeholder_language_service"

    def parse(self, request: AgentRequest) -> LanguageInterpretation:
        raise NotImplementedError("TODO: implement language parsing logic.")
