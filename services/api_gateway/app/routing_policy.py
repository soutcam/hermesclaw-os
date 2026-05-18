from __future__ import annotations

from typing import Any

from .governance_scoring import score_action
from .model_registry import default_provider_id, get_model_provider


def evaluate_routing_policy(payload: dict[str, Any]) -> dict[str, Any]:
    actions = payload.get('actions') or []
    action_reviews = [score_action(action) for action in actions]
    preferred_provider_id = payload.get('preferred_provider_id') or payload.get('provider_id') or default_provider_id()
    regulated_workflow = bool(payload.get('regulated_workflow'))
    workflow_label = payload.get('workflow_label') or 'general'

    highest_score = max((review['governance_score'] for review in action_reviews), default=0)
    highest_risk = 'low'
    for review in action_reviews:
        if review['risk_level'] == 'high':
            highest_risk = 'high'
            break
        if review['risk_level'] == 'medium':
            highest_risk = 'medium'

    reasons: list[str] = []
    selected_provider_id = default_provider_id()
    routing_mode = 'builtin-default'

    preferred_provider = get_model_provider(preferred_provider_id) if preferred_provider_id not in {None, 'auto'} else None

    if regulated_workflow and highest_risk == 'high':
        selected_provider_id = default_provider_id()
        routing_mode = 'human-oversight-priority'
        reasons.append('regulated workflow requires builtin governance review')
    elif preferred_provider and preferred_provider.get('live_routing_ready'):
        selected_provider_id = preferred_provider['id']
        routing_mode = 'live-provider-preferred'
        reasons.append('preferred provider is live-routing ready')
    elif preferred_provider and preferred_provider['id'] == default_provider_id():
        selected_provider_id = default_provider_id()
        routing_mode = 'builtin-default'
        reasons.append('builtin provider was explicitly requested')
    else:
        selected_provider_id = default_provider_id()
        routing_mode = 'builtin-fallback'
        reasons.append('preferred provider is unavailable or not ready; falling back to builtin governance')

    return {
        'selected_provider_id': selected_provider_id,
        'routing_mode': routing_mode,
        'risk_level': highest_risk,
        'highest_governance_score': highest_score,
        'workflow_label': workflow_label,
        'regulated_workflow': regulated_workflow,
        'reasons': reasons,
        'action_reviews': action_reviews,
    }
