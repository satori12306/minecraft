from src.common.schemas import AgentRequest, AgentResponse, FusedPlan


def test_agent_request_defaults() -> None:
    request = AgentRequest(request_id="req-1")
    assert request.metadata == {}
    assert request.text_command is None


def test_agent_response_creation() -> None:
    response = AgentResponse(
        request_id="req-1",
        status="placeholder",
        message="ok",
    )
    assert response.status == "placeholder"


def test_fused_plan_creation() -> None:
    plan = FusedPlan(
        request_id="req-1",
        action_plan="placeholder-plan",
        rationale="placeholder-rationale",
    )
    assert plan.action_plan == "placeholder-plan"
