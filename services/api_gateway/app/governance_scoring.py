from __future__ import annotations

from typing import Any


def approval_chain_for_level(risk_level: str) -> list[str]:
    if risk_level == 'high':
        return ['operator', 'compliance_reviewer', 'final_approver']
    if risk_level == 'medium':
        return ['operator', 'final_approver']
    return ['operator']


def score_action(action: dict[str, Any]) -> dict[str, Any]:
    score = 0
    reasons: list[str] = []

    if action.get('requires_external_execution'):
        score += 25
        reasons.append('external execution requested')
    if action.get('touches_customer_data'):
        score += 20
        reasons.append('customer or regulated data is involved')
    if action.get('financial_impact'):
        score += 20
        reasons.append('financial impact is possible')
    if action.get('legal_or_compliance_risk'):
        score += 20
        reasons.append('legal or compliance exposure exists')
    if action.get('irreversible_action'):
        score += 15
        reasons.append('action is difficult or impossible to reverse')

    if score >= 50:
        risk_level = 'high'
        approval_required = True
    elif score >= 25:
        risk_level = 'medium'
        approval_required = True
    else:
        risk_level = 'low'
        approval_required = False

    return {
        'action_type': action.get('action_type', 'unknown'),
        'description': action.get('description', ''),
        'governance_score': score,
        'risk_level': risk_level,
        'approval_required': approval_required,
        'approval_chain': approval_chain_for_level(risk_level),
        'reasons': reasons,
    }
