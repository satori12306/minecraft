"""Language interfaces."""

from __future__ import annotations

from abc import ABC, abstractmethod

from src.common.protocols import ModuleComponent
from src.common.schemas import AgentRequest, LanguageInterpretation


class LanguageModule(ModuleComponent, ABC):
    """Contract for language modules."""

    @abstractmethod
    def parse(self, request: AgentRequest) -> LanguageInterpretation:
        """Produce a structured language interpretation."""
