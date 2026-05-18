from __future__ import annotations

from fastapi import APIRouter

from ..governance_analyst import review_platform
from ..governance_scoring import score_action
from ..model_registry import default_provider_id, list_model_providers, supports_self_learning_roadmap
from ..routing_policy import evaluate_routing_policy
from ..schemas import (
    GovernanceActionRequest,
    GovernanceActionScoreResponse,
    GovernanceModelManifestResponse,
    GovernanceReviewRequest,
    GovernanceReviewResponse,
    GovernanceRoutingPolicyRequest,
    GovernanceRoutingPolicyResponse,
)

router = APIRouter()


@router.get('/models', response_model=GovernanceModelManifestResponse)
async def governance_models() -> GovernanceModelManifestResponse:
    providers = list_model_providers()
    return GovernanceModelManifestResponse(
        default_provider_id=default_provider_id(),
        supports_self_learning_roadmap=supports_self_learning_roadmap(),
        providers=providers,
    )


@router.post('/score-action', response_model=GovernanceActionScoreResponse)
async def governance_score_action(payload: GovernanceActionRequest) -> GovernanceActionScoreResponse:
    return GovernanceActionScoreResponse(**score_action(payload.model_dump()))


@router.post('/routing-policy/evaluate', response_model=GovernanceRoutingPolicyResponse)
async def governance_routing_policy(payload: GovernanceRoutingPolicyRequest) -> GovernanceRoutingPolicyResponse:
    return GovernanceRoutingPolicyResponse(**evaluate_routing_policy(payload.model_dump()))


@router.post('/review', response_model=GovernanceReviewResponse)
async def governance_review(payload: GovernanceReviewRequest) -> GovernanceReviewResponse:
    return GovernanceReviewResponse(**review_platform(payload.model_dump()))
