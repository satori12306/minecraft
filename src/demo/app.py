"""Demo application placeholder."""

from __future__ import annotations

from src.common.schemas import AgentRequest, AgentResponse
from src.demo.pipeline import DemoPipeline


def run_demo(request: AgentRequest, pipeline: DemoPipeline) -> AgentResponse:
    """Run the demo pipeline using injected module implementations."""
    return pipeline.run(request)
