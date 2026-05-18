from __future__ import annotations

import sys
from pathlib import Path

from fastapi.testclient import TestClient

MODULES_TO_RESET = [
    'services.identity.app.database',
    'services.identity.app.models',
    'services.identity.app.schemas',
    'services.identity.app.routes.tenants',
    'services.identity.app.routes.workspaces',
    'services.identity.app.main',
    'services.orchestrator.app.database',
    'services.orchestrator.app.models',
    'services.orchestrator.app.schemas',
    'services.orchestrator.app.planner',
    'services.orchestrator.app.routes.goals',
    'services.orchestrator.app.main',
    'services.approvals.app.database',
    'services.approvals.app.models',
    'services.approvals.app.schemas',
    'services.approvals.app.routes.approvals',
    'services.approvals.app.main',
    'services.execution.app.database',
    'services.execution.app.models',
    'services.execution.app.schemas',
    'services.execution.app.routes.jobs',
    'services.execution.app.main',
    'services.api_gateway.app.gateway_db',
    'services.api_gateway.app.schemas',
    'services.api_gateway.app.model_registry',
    'services.api_gateway.app.provider_adapters',
    'services.api_gateway.app.governance_analyst',
    'services.api_gateway.app.governance_scoring',
    'services.api_gateway.app.routes.governance',
    'services.api_gateway.app.main',
]


def clear_provider_env(monkeypatch) -> None:
    monkeypatch.delenv('OPENAI_API_KEY', raising=False)
    monkeypatch.delenv('OPENAI_MODEL', raising=False)
    monkeypatch.delenv('ANTHROPIC_API_KEY', raising=False)
    monkeypatch.delenv('ANTHROPIC_MODEL', raising=False)
    monkeypatch.delenv('OPENROUTER_API_KEY', raising=False)
    monkeypatch.delenv('OPENROUTER_MODEL', raising=False)
    monkeypatch.delenv('HERMESCLAW_ENABLE_LIVE_LLM_ROUTING', raising=False)


def build_client(monkeypatch, tmp_path: Path) -> TestClient:
    monkeypatch.setenv('APPROVALS_DATABASE_URL', f"sqlite:///{tmp_path / 'approvals.db'}")
    monkeypatch.setenv('EXECUTION_DATABASE_URL', f"sqlite:///{tmp_path / 'execution.db'}")
    monkeypatch.setenv('ORCHESTRATOR_DATABASE_URL', f"sqlite:///{tmp_path / 'orchestrator.db'}")
    monkeypatch.setenv('IDENTITY_DATABASE_URL', f"sqlite:///{tmp_path / 'identity.db'}")
    for module_name in MODULES_TO_RESET:
        sys.modules.pop(module_name, None)
    from services.api_gateway.app.main import app

    return TestClient(app)


def governance_review_payload() -> dict:
    return {
        'provider_id': 'openai-gpt',
        'platform_summary': 'HermesClaw is a governed AI operating system for safe enterprise execution.',
        'current_capabilities': [
            'approval-gated external execution',
            'persisted execution jobs',
            'artifact retention',
            'retry and recovery',
        ],
        'known_gaps': [
            'rbac not fully implemented',
            'immutable audit ledger not fully implemented',
        ],
        'actions': [
            {
                'action_type': 'crm.push_contact',
                'description': 'Push customer record to CRM',
                'requires_external_execution': True,
                'touches_customer_data': True,
                'financial_impact': False,
                'legal_or_compliance_risk': True,
                'irreversible_action': False,
            }
        ],
    }


def test_governance_models_manifest_exposes_multi_llm_attachment_and_learning_strategy(tmp_path, monkeypatch):
    clear_provider_env(monkeypatch)
    client = build_client(monkeypatch, tmp_path)

    response = client.get('/v1/governance/models')
    assert response.status_code == 200
    body = response.json()

    assert body['default_provider_id'] == 'builtin-strategy'
    assert body['supports_self_learning_roadmap'] is True
    provider_ids = {item['id'] for item in body['providers']}
    assert 'builtin-strategy' in provider_ids
    assert 'openai-gpt' in provider_ids
    assert 'anthropic-claude' in provider_ids
    assert 'openrouter-open-weights' in provider_ids
    assert 'hermesclaw-learning-core' in provider_ids

    learning_provider = next(item for item in body['providers'] if item['id'] == 'hermesclaw-learning-core')
    assert learning_provider['learning_role'] == 'future-foundation-model-roadmap'
    assert 'distillation-readiness' in learning_provider['capabilities']


def test_governance_models_manifest_marks_provider_ready_for_live_routing_when_configured(tmp_path, monkeypatch):
    monkeypatch.setenv('OPENAI_API_KEY', 'test-openai-key')
    monkeypatch.setenv('OPENAI_MODEL', 'gpt-5')
    monkeypatch.setenv('HERMESCLAW_ENABLE_LIVE_LLM_ROUTING', 'true')
    client = build_client(monkeypatch, tmp_path)

    response = client.get('/v1/governance/models')
    assert response.status_code == 200
    body = response.json()

    openai_provider = next(item for item in body['providers'] if item['id'] == 'openai-gpt')
    assert openai_provider['configured'] is True
    assert openai_provider['live_routing_ready'] is True
    assert openai_provider['routing_status'] == 'ready'
    assert openai_provider['selected_model'] == 'gpt-5'


def test_governance_score_action_requires_approval_for_high_risk_external_execution(tmp_path, monkeypatch):
    clear_provider_env(monkeypatch)
    client = build_client(monkeypatch, tmp_path)

    response = client.post(
        '/v1/governance/score-action',
        json={
            'action_type': 'finance.adjust_payment',
            'description': 'Trigger payment adjustment in finance system',
            'requires_external_execution': True,
            'touches_customer_data': True,
            'financial_impact': True,
            'legal_or_compliance_risk': True,
            'irreversible_action': True,
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body['governance_score'] == 100
    assert body['risk_level'] == 'high'
    assert body['approval_required'] is True
    assert body['approval_chain'] == ['operator', 'compliance_reviewer', 'final_approver']
    assert 'external execution requested' in body['reasons']


def test_governance_review_returns_positioning_sections_and_model_strategy(tmp_path, monkeypatch):
    clear_provider_env(monkeypatch)
    client = build_client(monkeypatch, tmp_path)

    response = client.post('/v1/governance/review', json=governance_review_payload())
    assert response.status_code == 200
    body = response.json()

    assert body['selected_provider']['id'] == 'openai-gpt'
    assert body['review_mode'] == 'builtin-fallback'
    assert body['sections']['Problem'].startswith('Organizations are rapidly deploying AI agents')
    assert 'explicit human authorization' in body['sections']['Safety Advantage']
    assert body['action_reviews'][0]['approval_required'] is True
    assert body['model_strategy']['self_learning_status'] == 'roadmap'
    assert 'governed model routing' in body['model_strategy']['next_steps']


def test_governance_review_uses_live_provider_when_routing_is_enabled(tmp_path, monkeypatch):
    monkeypatch.setenv('OPENAI_API_KEY', 'test-openai-key')
    monkeypatch.setenv('OPENAI_MODEL', 'gpt-5')
    monkeypatch.setenv('HERMESCLAW_ENABLE_LIVE_LLM_ROUTING', 'true')
    client = build_client(monkeypatch, tmp_path)

    from services.api_gateway.app import governance_analyst

    def fake_live_review(provider, payload, action_reviews):
        return {
            'provider_response': 'OpenAI live governance response',
            'sections': {
                'Problem': 'Live provider problem framing',
                'Why Now': 'Live provider urgency',
                'Solution': 'Live provider solution framing',
                'Governance Model': 'Live provider governance model',
                'Safety Advantage': 'Live provider safety advantage',
                'Technical Architecture': 'Live provider technical architecture',
                'Business Value': 'Live provider business value',
                'Market Opportunity': 'Live provider market opportunity',
                'Enterprise Readiness': {
                    'already_implemented': payload['current_capabilities'],
                    'partially_implemented': ['live provider routing'],
                    'not_yet_implemented': payload['known_gaps'],
                },
                'Risks': {
                    'compliance_risks': ['compliance risk'],
                    'security_risks': ['security risk'],
                    'production_gaps': ['production gap'],
                },
                'Next Improvements': ['live provider optimization'],
                'Investor-Ready Summary': 'Live provider summary',
            },
        }

    monkeypatch.setattr(governance_analyst, 'run_live_provider_review', fake_live_review)

    response = client.post('/v1/governance/review', json=governance_review_payload())
    assert response.status_code == 200
    body = response.json()

    assert body['review_mode'] == 'live-provider'
    assert body['provider_response'] == 'OpenAI live governance response'
    assert body['sections']['Problem'] == 'Live provider problem framing'
    assert body['model_strategy']['active_provider_id'] == 'openai-gpt'


def test_governance_review_falls_back_safely_when_live_provider_errors(tmp_path, monkeypatch):
    monkeypatch.setenv('OPENAI_API_KEY', 'test-openai-key')
    monkeypatch.setenv('OPENAI_MODEL', 'gpt-5')
    monkeypatch.setenv('HERMESCLAW_ENABLE_LIVE_LLM_ROUTING', 'true')
    client = build_client(monkeypatch, tmp_path)

    from services.api_gateway.app import governance_analyst

    def fake_live_review(provider, payload, action_reviews):
        raise RuntimeError('simulated provider failure')

    monkeypatch.setattr(governance_analyst, 'run_live_provider_review', fake_live_review)

    response = client.post('/v1/governance/review', json=governance_review_payload())
    assert response.status_code == 200
    body = response.json()

    assert body['review_mode'] == 'builtin-fallback'
    assert body['live_provider_error'] == 'simulated provider failure'
    assert body['sections']['Problem'].startswith('Organizations are rapidly deploying AI agents')


def test_openai_provider_request_and_normalization(monkeypatch):
    clear_provider_env(monkeypatch)
    monkeypatch.setenv('OPENAI_API_KEY', 'test-openai-key')
    monkeypatch.setenv('OPENAI_MODEL', 'gpt-5')

    from services.api_gateway.app import provider_adapters

    payload = governance_review_payload()
    action_reviews = [
        {
            'action_type': 'crm.push_contact',
            'description': 'Push customer record to CRM',
            'governance_score': 65,
            'risk_level': 'high',
            'approval_required': True,
            'approval_chain': ['operator', 'compliance_reviewer', 'final_approver'],
            'reasons': ['external execution requested'],
        }
    ]
    provider = {
        'id': 'openai-gpt',
        'provider': 'openai',
        'display_name': 'OpenAI GPT Governance Adapter',
    }

    captured = {}

    def fake_post_json(url, headers, body):
        captured['url'] = url
        captured['headers'] = headers
        captured['body'] = body
        return {
            'output': [
                {
                    'content': [
                        {
                            'type': 'output_text',
                            'text': '{"Problem":"OpenAI problem","Why Now":"OpenAI now","Solution":"OpenAI solution","Governance Model":"OpenAI governance","Safety Advantage":"OpenAI safety","Technical Architecture":"OpenAI architecture","Business Value":"OpenAI value","Market Opportunity":"OpenAI market","Enterprise Readiness":{"already_implemented":["approval-gated external execution"],"partially_implemented":["live provider routing"],"not_yet_implemented":["rbac not fully implemented"]},"Risks":{"compliance_risks":["c1"],"security_risks":["s1"],"production_gaps":["p1"]},"Next Improvements":["n1"],"Investor-Ready Summary":"OpenAI summary"}'
                        }
                    ]
                }
            ]
        }

    monkeypatch.setattr(provider_adapters, '_post_json', fake_post_json)

    review = provider_adapters.run_live_provider_review(provider, payload, action_reviews)
    assert captured['url'] == 'https://api.openai.com/v1/responses'
    assert captured['headers']['Authorization'] == 'Bearer test-openai-key'
    assert captured['body']['model'] == 'gpt-5'
    assert review['provider_response'].startswith('Live governance review via OpenAI GPT Governance Adapter')
    assert review['sections']['Problem'] == 'OpenAI problem'
    assert review['sections']['Enterprise Readiness']['already_implemented'] == ['approval-gated external execution']


def test_anthropic_provider_request_and_normalization(monkeypatch):
    clear_provider_env(monkeypatch)
    monkeypatch.setenv('ANTHROPIC_API_KEY', 'test-anthropic-key')
    monkeypatch.setenv('ANTHROPIC_MODEL', 'claude-sonnet-4-5')

    from services.api_gateway.app import provider_adapters

    payload = governance_review_payload()
    action_reviews = []
    provider = {
        'id': 'anthropic-claude',
        'provider': 'anthropic',
        'display_name': 'Anthropic Claude Governance Adapter',
    }

    captured = {}

    def fake_post_json(url, headers, body):
        captured['url'] = url
        captured['headers'] = headers
        captured['body'] = body
        return {
            'content': [
                {
                    'type': 'text',
                    'text': '{"Problem":"Claude problem","Why Now":"Claude now","Solution":"Claude solution","Governance Model":"Claude governance","Safety Advantage":"Claude safety","Technical Architecture":"Claude architecture","Business Value":"Claude value","Market Opportunity":"Claude market","Enterprise Readiness":{"already_implemented":["artifact retention"],"partially_implemented":["claude routing"],"not_yet_implemented":["immutable audit ledger not fully implemented"]},"Risks":{"compliance_risks":["c2"],"security_risks":["s2"],"production_gaps":["p2"]},"Next Improvements":["n2"],"Investor-Ready Summary":"Claude summary"}'
                }
            ]
        }

    monkeypatch.setattr(provider_adapters, '_post_json', fake_post_json)

    review = provider_adapters.run_live_provider_review(provider, payload, action_reviews)
    assert captured['url'] == 'https://api.anthropic.com/v1/messages'
    assert captured['headers']['x-api-key'] == 'test-anthropic-key'
    assert captured['body']['model'] == 'claude-sonnet-4-5'
    assert review['sections']['Problem'] == 'Claude problem'
    assert review['sections']['Enterprise Readiness']['partially_implemented'] == ['claude routing']


def test_openrouter_provider_request_and_normalization(monkeypatch):
    clear_provider_env(monkeypatch)
    monkeypatch.setenv('OPENROUTER_API_KEY', 'test-openrouter-key')
    monkeypatch.setenv('OPENROUTER_MODEL', 'openai/gpt-4.1-mini')

    from services.api_gateway.app import provider_adapters

    payload = governance_review_payload()
    action_reviews = []
    provider = {
        'id': 'openrouter-open-weights',
        'provider': 'openrouter',
        'display_name': 'OpenRouter / Open-Weights Adapter',
    }

    captured = {}

    def fake_post_json(url, headers, body):
        captured['url'] = url
        captured['headers'] = headers
        captured['body'] = body
        return {
            'choices': [
                {
                    'message': {
                        'content': '{"Problem":"Router problem","Why Now":"Router now","Solution":"Router solution","Governance Model":"Router governance","Safety Advantage":"Router safety","Technical Architecture":"Router architecture","Business Value":"Router value","Market Opportunity":"Router market","Enterprise Readiness":{"already_implemented":["retry and recovery"],"partially_implemented":["openrouter routing"],"not_yet_implemented":["policy engine not fully implemented"]},"Risks":{"compliance_risks":["c3"],"security_risks":["s3"],"production_gaps":["p3"]},"Next Improvements":["n3"],"Investor-Ready Summary":"Router summary"}'
                    }
                }
            ]
        }

    monkeypatch.setattr(provider_adapters, '_post_json', fake_post_json)

    review = provider_adapters.run_live_provider_review(provider, payload, action_reviews)
    assert captured['url'] == 'https://openrouter.ai/api/v1/chat/completions'
    assert captured['headers']['Authorization'] == 'Bearer test-openrouter-key'
    assert captured['body']['model'] == 'openai/gpt-4.1-mini'
    assert review['sections']['Problem'] == 'Router problem'
    assert review['sections']['Enterprise Readiness']['partially_implemented'] == ['openrouter routing']


def test_routing_policy_endpoint_prioritizes_builtin_for_high_risk_regulated_workflow(tmp_path, monkeypatch):
    monkeypatch.setenv('OPENAI_API_KEY', 'test-openai-key')
    monkeypatch.setenv('OPENAI_MODEL', 'gpt-5')
    monkeypatch.setenv('HERMESCLAW_ENABLE_LIVE_LLM_ROUTING', 'true')
    client = build_client(monkeypatch, tmp_path)

    response = client.post(
        '/v1/governance/routing-policy/evaluate',
        json={
            'preferred_provider_id': 'openai-gpt',
            'workflow_label': 'healthcare-medication-safety',
            'regulated_workflow': True,
            'actions': [
                {
                    'action_type': 'finance.adjust_payment',
                    'description': 'Trigger payment adjustment in finance system',
                    'requires_external_execution': True,
                    'touches_customer_data': True,
                    'financial_impact': True,
                    'legal_or_compliance_risk': True,
                    'irreversible_action': True,
                }
            ],
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body['selected_provider_id'] == 'builtin-strategy'
    assert body['routing_mode'] == 'human-oversight-priority'
    assert body['risk_level'] == 'high'
    assert 'regulated workflow requires builtin governance review' in body['reasons']


def test_routing_policy_endpoint_allows_configured_live_provider_for_medium_risk_workflow(tmp_path, monkeypatch):
    monkeypatch.setenv('OPENAI_API_KEY', 'test-openai-key')
    monkeypatch.setenv('OPENAI_MODEL', 'gpt-5')
    monkeypatch.setenv('HERMESCLAW_ENABLE_LIVE_LLM_ROUTING', 'true')
    client = build_client(monkeypatch, tmp_path)

    response = client.post(
        '/v1/governance/routing-policy/evaluate',
        json={
            'preferred_provider_id': 'openai-gpt',
            'workflow_label': 'sales-outreach',
            'regulated_workflow': False,
            'actions': [
                {
                    'action_type': 'crm.push_contact',
                    'description': 'Push customer record to CRM',
                    'requires_external_execution': True,
                    'touches_customer_data': False,
                    'financial_impact': False,
                    'legal_or_compliance_risk': False,
                    'irreversible_action': False,
                }
            ],
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body['selected_provider_id'] == 'openai-gpt'
    assert body['routing_mode'] == 'live-provider-preferred'
    assert body['risk_level'] == 'medium'
    assert 'preferred provider is live-routing ready' in body['reasons']


def test_governance_review_auto_provider_selection_uses_routing_policy(tmp_path, monkeypatch):
    monkeypatch.setenv('OPENAI_API_KEY', 'test-openai-key')
    monkeypatch.setenv('OPENAI_MODEL', 'gpt-5')
    monkeypatch.setenv('HERMESCLAW_ENABLE_LIVE_LLM_ROUTING', 'true')
    client = build_client(monkeypatch, tmp_path)

    from services.api_gateway.app import governance_analyst

    def fake_live_review(provider, payload, action_reviews):
        return {
            'provider_response': 'Auto-selected provider response',
            'sections': {
                'Problem': 'Auto problem',
                'Why Now': 'Auto now',
                'Solution': 'Auto solution',
                'Governance Model': 'Auto governance',
                'Safety Advantage': 'Auto safety',
                'Technical Architecture': 'Auto architecture',
                'Business Value': 'Auto value',
                'Market Opportunity': 'Auto market',
                'Enterprise Readiness': {
                    'already_implemented': payload['current_capabilities'],
                    'partially_implemented': ['auto routing'],
                    'not_yet_implemented': payload['known_gaps'],
                },
                'Risks': {
                    'compliance_risks': ['c'],
                    'security_risks': ['s'],
                    'production_gaps': ['p'],
                },
                'Next Improvements': ['n'],
                'Investor-Ready Summary': 'Auto summary',
            },
        }

    monkeypatch.setattr(governance_analyst, 'run_live_provider_review', fake_live_review)

    response = client.post(
        '/v1/governance/review',
        json={
            'provider_id': 'auto',
            'preferred_provider_id': 'openai-gpt',
            'workflow_label': 'sales-outreach',
            'regulated_workflow': False,
            'platform_summary': 'HermesClaw is a governed AI operating system for safe enterprise execution.',
            'current_capabilities': ['approval-gated external execution'],
            'known_gaps': ['rbac not fully implemented'],
            'actions': [
                {
                    'action_type': 'crm.push_contact',
                    'description': 'Push customer record to CRM',
                    'requires_external_execution': True,
                    'touches_customer_data': False,
                    'financial_impact': False,
                    'legal_or_compliance_risk': False,
                    'irreversible_action': False,
                }
            ],
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body['selected_provider']['id'] == 'openai-gpt'
    assert body['review_mode'] == 'live-provider'
    assert body['model_strategy']['routing_mode'] == 'live-provider-preferred'
    assert body['model_strategy']['routing_reasons']
    assert body['provider_response'] == 'Auto-selected provider response'
