from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class ModelProviderDefinition:
    id: str
    provider: str
    display_name: str
    model_family: str
    requires_api_key: bool
    env_var: str | None
    direct_attach_ready: bool
    governance_ready: bool
    learning_role: str
    summary: str
    capabilities: tuple[str, ...]


PROVIDER_DEFINITIONS = (
    ModelProviderDefinition(
        id='builtin-strategy',
        provider='hermesclaw',
        display_name='HermesClaw Built-in Governance Strategist',
        model_family='deterministic-governance',
        requires_api_key=False,
        env_var=None,
        direct_attach_ready=True,
        governance_ready=True,
        learning_role='core-governance-reasoning',
        summary='Built-in deterministic governance reasoning for offline reviews, action scoring, and strategic positioning.',
        capabilities=('governance-review', 'action-scoring', 'positioning-summary', 'offline-fallback'),
    ),
    ModelProviderDefinition(
        id='openai-gpt',
        provider='openai',
        display_name='OpenAI GPT Governance Adapter',
        model_family='gpt-5-class',
        requires_api_key=True,
        env_var='OPENAI_API_KEY',
        direct_attach_ready=True,
        governance_ready=True,
        learning_role='external-strategic-analyst',
        summary='Direct-attach adapter for OpenAI models to support governance analysis and future governed routing.',
        capabilities=('governance-review', 'reasoning', 'model-routing-ready', 'provider-attachment'),
    ),
    ModelProviderDefinition(
        id='anthropic-claude',
        provider='anthropic',
        display_name='Anthropic Claude Governance Adapter',
        model_family='claude-class',
        requires_api_key=True,
        env_var='ANTHROPIC_API_KEY',
        direct_attach_ready=True,
        governance_ready=True,
        learning_role='external-strategic-analyst',
        summary='Direct-attach adapter for Claude-class models under the same governed review architecture.',
        capabilities=('governance-review', 'reasoning', 'model-routing-ready', 'provider-attachment'),
    ),
    ModelProviderDefinition(
        id='openrouter-open-weights',
        provider='openrouter',
        display_name='OpenRouter / Open-Weights Adapter',
        model_family='multi-provider-open-weights',
        requires_api_key=True,
        env_var='OPENROUTER_API_KEY',
        direct_attach_ready=True,
        governance_ready=True,
        learning_role='external-open-model-router',
        summary='Provider abstraction for attaching open-weight and third-party frontier models through one governed routing surface.',
        capabilities=('provider-attachment', 'model-routing-ready', 'open-weights', 'future-fallback-routing'),
    ),
    ModelProviderDefinition(
        id='hermesclaw-learning-core',
        provider='hermesclaw',
        display_name='HermesClaw Learning Core',
        model_family='future-hermesclaw-foundation-model',
        requires_api_key=False,
        env_var=None,
        direct_attach_ready=False,
        governance_ready=True,
        learning_role='future-foundation-model-roadmap',
        summary='Roadmap slot for memory accumulation, distillation, supervised tuning, and future HermesClaw-native model development.',
        capabilities=('memory-accumulation', 'distillation-readiness', 'fine-tuning-roadmap', 'governed-learning-roadmap'),
    ),
)


def _is_configured(definition: ModelProviderDefinition) -> bool:
    if not definition.requires_api_key:
        return True
    if not definition.env_var:
        return False
    return bool(os.getenv(definition.env_var))


from .provider_adapters import provider_routing_status, selected_model_for_provider


def list_model_providers() -> list[dict]:
    providers: list[dict] = []
    for definition in PROVIDER_DEFINITIONS:
        configured = _is_configured(definition)
        provider_record = {
            'id': definition.id,
            'provider': definition.provider,
            'display_name': definition.display_name,
            'model_family': definition.model_family,
            'requires_api_key': definition.requires_api_key,
            'configured': configured,
            'enabled': True,
            'available': configured,
            'direct_attach_ready': definition.direct_attach_ready,
            'governance_ready': definition.governance_ready,
            'learning_role': definition.learning_role,
            'summary': definition.summary,
            'capabilities': list(definition.capabilities),
            'selected_model': selected_model_for_provider(definition.id),
        }
        live_routing_ready, routing_status = provider_routing_status(provider_record)
        provider_record['live_routing_ready'] = live_routing_ready
        provider_record['routing_status'] = routing_status
        providers.append(provider_record)
    return providers


def get_model_provider(provider_id: str) -> dict | None:
    for item in list_model_providers():
        if item['id'] == provider_id:
            return item
    return None


def default_provider_id() -> str:
    return 'builtin-strategy'


def supports_self_learning_roadmap() -> bool:
    return True
