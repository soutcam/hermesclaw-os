from __future__ import annotations

from typing import Any

from .model_registry import default_provider_id, get_model_provider, list_model_providers
from .provider_adapters import run_live_provider_review
from .routing_policy import evaluate_routing_policy


PROBLEM_TEXT = (
    'Organizations are rapidly deploying AI agents across operations, finance, customer support, cybersecurity, '
    'healthcare, logistics, and automation workflows. Most current AI systems still emphasize capability faster than '
    'governance, leaving enterprises exposed to unauthorized execution, compliance failures, insecure automation, '
    'and untraceable decision-making.'
)

WHY_NOW_TEXT = (
    'Large language models and autonomous agents are being adopted faster than enterprise controls can mature. '
    'HermesClaw addresses the widening gap between AI capability and governed operational readiness.'
)


def _render_solution(payload: dict[str, Any]) -> str:
    capabilities = ', '.join(payload.get('current_capabilities') or ['approval-gated execution', 'persistent job tracking'])
    return (
        'HermesClaw is a governed AI operating system that separates reasoning, approval, and execution. '
        f'It combines {capabilities} so organizations can scale AI operations without surrendering human authority.'
    )


def _render_governance_model(action_reviews: list[dict[str, Any]]) -> str:
    high_risk_count = sum(1 for review in action_reviews if review['risk_level'] == 'high')
    return (
        'HermesClaw uses a governed execution doctrine: AI may reason, recommend, draft, prepare, queue, and document work, '
        'but external execution requires explicit human authorization. '
        f'This review detected {high_risk_count} high-risk action(s) that should remain under multi-step approval control.'
    )


def _render_safety_advantage() -> str:
    return (
        'HermesClaw reduces uncontrolled automation by requiring explicit human authorization before external execution. '
        'This keeps operator authority above model autonomy and lowers the risk of compliance breaches, destructive actions, '
        'and unsafe agent behavior.'
    )


def _render_architecture(payload: dict[str, Any]) -> str:
    return (
        'HermesClaw combines orchestration intelligence, governed execution pipelines, approval-layer enforcement, '
        'persistent execution tracking, artifact lifecycle management, retry/recovery systems, and operator interfaces '
        'across web and desktop surfaces. The architecture is modular enough to attach OpenAI, Claude-class, open-weight, '
        'and future HermesClaw-native model layers behind the same governance boundary.'
    )


def _render_business_value() -> str:
    return (
        'The platform creates business value by giving enterprises a safer path to operational AI adoption: governed automation, '
        'approval accountability, execution traceability, and a trust layer for scaling multi-agent workflows.'
    )


def _render_market_opportunity() -> str:
    return (
        'HermesClaw sits at the intersection of AI infrastructure, workflow orchestration, AI safety, operational automation, '
        'and enterprise governance. Demand is growing for platforms that control AI execution rather than simply expanding autonomy.'
    )


def _render_enterprise_readiness(payload: dict[str, Any]) -> dict[str, list[str]]:
    already = list(payload.get('current_capabilities') or [])
    partial = [
        'approval-chain enforcement for external actions',
        'execution traceability with artifacts and retries',
        'multi-provider model attachment architecture',
    ]
    not_yet = list(payload.get('known_gaps') or [])
    if 'policy engine not fully implemented' not in not_yet:
        not_yet.append('policy engine not fully implemented')
    if 'provider-authenticated live LLM routing not fully implemented' not in not_yet:
        not_yet.append('provider-authenticated live LLM routing not fully implemented')
    return {
        'already_implemented': already,
        'partially_implemented': partial,
        'not_yet_implemented': not_yet,
    }


def _render_risks(payload: dict[str, Any]) -> dict[str, list[str]]:
    return {
        'compliance_risks': [
            'regulated actions still need stronger policy enforcement and role-based approval authority',
            'audit export/reporting is not fully implemented yet',
        ],
        'security_risks': [
            'multi-provider credential management needs stronger secrets and RBAC controls',
            'connector security boundaries and scoped credentials still need hardening',
        ],
        'production_gaps': [
            'distributed worker architecture remains a future scaling step',
            'HermesClaw-native model learning is still a roadmap item, not a trained foundation model today',
        ],
    }


def _render_next_improvements() -> list[str]:
    return [
        'governed model routing',
        'rbac and approval authority policies',
        'immutable audit ledger',
        'live provider adapters for OpenAI, Anthropic, and open-weight routing',
        'HermesClaw learning pipeline for memory, distillation, and future fine-tuning',
    ]


def _render_investor_summary(payload: dict[str, Any]) -> str:
    return (
        'HermesClaw is building governed AI infrastructure for enterprises that want the gains of autonomous systems without '
        'accepting uncontrolled execution risk. Its strongest advantage is architectural: AI can reason and prepare, but '
        'authority over external action remains explicitly human-controlled, creating a safer and more enterprise-ready category position.'
    )


def review_platform(payload: dict[str, Any]) -> dict[str, Any]:
    routing_policy = evaluate_routing_policy(payload)
    requested_provider_id = payload.get('provider_id') or default_provider_id()
    if requested_provider_id == 'auto':
        provider_id = routing_policy['selected_provider_id']
    else:
        provider_id = requested_provider_id
    selected_provider = get_model_provider(provider_id) or get_model_provider(default_provider_id())
    action_reviews = routing_policy['action_reviews']

    review_mode = 'builtin-strategy' if selected_provider and selected_provider['id'] == default_provider_id() else 'builtin-fallback'
    live_provider_error: str | None = None
    provider_response: str | None = None

    sections = {
        'Problem': PROBLEM_TEXT,
        'Why Now': WHY_NOW_TEXT,
        'Solution': _render_solution(payload),
        'Governance Model': _render_governance_model(action_reviews),
        'Safety Advantage': _render_safety_advantage(),
        'Technical Architecture': _render_architecture(payload),
        'Business Value': _render_business_value(),
        'Market Opportunity': _render_market_opportunity(),
        'Enterprise Readiness': _render_enterprise_readiness(payload),
        'Risks': _render_risks(payload),
        'Next Improvements': _render_next_improvements(),
        'Investor-Ready Summary': _render_investor_summary(payload),
    }

    if selected_provider and selected_provider.get('live_routing_ready'):
        try:
            live_review = run_live_provider_review(selected_provider, payload, action_reviews)
            sections = live_review['sections']
            provider_response = live_review.get('provider_response')
            review_mode = 'live-provider'
        except Exception as exc:
            live_provider_error = str(exc)
            review_mode = 'builtin-fallback'

    provider_ids = [provider['id'] for provider in list_model_providers() if provider['direct_attach_ready']]
    return {
        'selected_provider': selected_provider,
        'review_mode': review_mode,
        'sections': sections,
        'action_reviews': action_reviews,
        'provider_response': provider_response,
        'live_provider_error': live_provider_error,
        'model_strategy': {
            'attached_provider_ids': provider_ids,
            'active_provider_id': selected_provider['id'] if selected_provider else default_provider_id(),
            'routing_mode': routing_policy['routing_mode'],
            'routing_reasons': routing_policy['reasons'],
            'self_learning_status': 'roadmap',
            'self_learning_summary': (
                'HermesClaw is accumulating the architecture needed for future memory aggregation, distillation, and supervised '
                'fine-tuning so it can evolve from a governed orchestration layer toward a HermesClaw-native model stack.'
            ),
            'next_steps': _render_next_improvements(),
        },
    }
