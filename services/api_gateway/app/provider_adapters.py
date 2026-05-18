from __future__ import annotations

import json
import os
import urllib.request
from typing import Any


REQUIRED_SECTIONS = [
    'Problem',
    'Why Now',
    'Solution',
    'Governance Model',
    'Safety Advantage',
    'Technical Architecture',
    'Business Value',
    'Market Opportunity',
    'Enterprise Readiness',
    'Risks',
    'Next Improvements',
    'Investor-Ready Summary',
]


def live_routing_enabled() -> bool:
    return os.getenv('HERMESCLAW_ENABLE_LIVE_LLM_ROUTING', '').strip().lower() in {'1', 'true', 'yes', 'on'}


def selected_model_for_provider(provider_id: str) -> str | None:
    mapping = {
        'openai-gpt': os.getenv('OPENAI_MODEL', '').strip() or None,
        'anthropic-claude': os.getenv('ANTHROPIC_MODEL', '').strip() or None,
        'openrouter-open-weights': os.getenv('OPENROUTER_MODEL', '').strip() or None,
    }
    return mapping.get(provider_id)


def provider_routing_status(provider: dict[str, Any]) -> tuple[bool, str]:
    if provider['id'] in {'builtin-strategy', 'hermesclaw-learning-core'}:
        return (provider['id'] == 'builtin-strategy', 'builtin' if provider['id'] == 'builtin-strategy' else 'roadmap')
    if not provider.get('configured'):
        return False, 'missing-credentials'
    if not live_routing_enabled():
        return False, 'disabled'
    if not selected_model_for_provider(provider['id']):
        return False, 'missing-model'
    return True, 'ready'


def _openai_base_url() -> str:
    return os.getenv('OPENAI_BASE_URL', 'https://api.openai.com').rstrip('/')


def _anthropic_base_url() -> str:
    return os.getenv('ANTHROPIC_BASE_URL', 'https://api.anthropic.com').rstrip('/')


def _openrouter_base_url() -> str:
    return os.getenv('OPENROUTER_BASE_URL', 'https://openrouter.ai').rstrip('/')


def _post_json(url: str, headers: dict[str, str], body: dict[str, Any]) -> dict[str, Any]:
    request = urllib.request.Request(
        url,
        data=json.dumps(body).encode('utf-8'),
        headers={**headers, 'Content-Type': 'application/json'},
        method='POST',
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode('utf-8'))


def _instruction_payload(payload: dict[str, Any], action_reviews: list[dict[str, Any]]) -> str:
    return json.dumps(
        {
            'platform_summary': payload.get('platform_summary'),
            'current_capabilities': payload.get('current_capabilities') or [],
            'known_gaps': payload.get('known_gaps') or [],
            'action_reviews': action_reviews,
            'required_sections': REQUIRED_SECTIONS,
            'core_rule': 'AI may reason, recommend, draft, prepare, queue, and explain work, but external execution requires explicit human approval.',
        },
        indent=2,
    )


def _build_openai_request(provider: dict[str, Any], payload: dict[str, Any], action_reviews: list[dict[str, Any]]) -> tuple[str, dict[str, str], dict[str, Any]]:
    api_key = os.getenv('OPENAI_API_KEY', '').strip()
    model = selected_model_for_provider(provider['id'])
    if not api_key or not model:
        raise RuntimeError('OpenAI provider is not fully configured')
    instruction = _instruction_payload(payload, action_reviews)
    body = {
        'model': model,
        'input': [
            {
                'role': 'system',
                'content': [
                    {
                        'type': 'input_text',
                        'text': 'Return valid JSON using the required governance sections exactly. Keep external execution approval-gated.',
                    }
                ],
            },
            {
                'role': 'user',
                'content': [{'type': 'input_text', 'text': instruction}],
            },
        ],
    }
    headers = {'Authorization': f'Bearer {api_key}'}
    return f'{_openai_base_url()}/v1/responses', headers, body


def _build_anthropic_request(provider: dict[str, Any], payload: dict[str, Any], action_reviews: list[dict[str, Any]]) -> tuple[str, dict[str, str], dict[str, Any]]:
    api_key = os.getenv('ANTHROPIC_API_KEY', '').strip()
    model = selected_model_for_provider(provider['id'])
    if not api_key or not model:
        raise RuntimeError('Anthropic provider is not fully configured')
    instruction = _instruction_payload(payload, action_reviews)
    body = {
        'model': model,
        'max_tokens': 1800,
        'system': 'Return valid JSON using the required governance sections exactly. Keep external execution approval-gated.',
        'messages': [{'role': 'user', 'content': instruction}],
    }
    headers = {'x-api-key': api_key, 'anthropic-version': '2023-06-01'}
    return f'{_anthropic_base_url()}/v1/messages', headers, body


def _build_openrouter_request(provider: dict[str, Any], payload: dict[str, Any], action_reviews: list[dict[str, Any]]) -> tuple[str, dict[str, str], dict[str, Any]]:
    api_key = os.getenv('OPENROUTER_API_KEY', '').strip()
    model = selected_model_for_provider(provider['id'])
    if not api_key or not model:
        raise RuntimeError('OpenRouter provider is not fully configured')
    instruction = _instruction_payload(payload, action_reviews)
    body = {
        'model': model,
        'messages': [
            {'role': 'system', 'content': 'Return valid JSON using the required governance sections exactly. Keep external execution approval-gated.'},
            {'role': 'user', 'content': instruction},
        ],
    }
    headers = {'Authorization': f'Bearer {api_key}'}
    return f'{_openrouter_base_url()}/api/v1/chat/completions', headers, body


def _extract_openai_text(raw_response: dict[str, Any]) -> str:
    for item in raw_response.get('output', []):
        for content in item.get('content', []):
            if content.get('type') in {'output_text', 'text'} and content.get('text'):
                return content['text']
    raise RuntimeError('OpenAI response did not contain output text')


def _extract_anthropic_text(raw_response: dict[str, Any]) -> str:
    for content in raw_response.get('content', []):
        if content.get('type') == 'text' and content.get('text'):
            return content['text']
    raise RuntimeError('Anthropic response did not contain text content')


def _extract_openrouter_text(raw_response: dict[str, Any]) -> str:
    choices = raw_response.get('choices') or []
    if choices:
        message = choices[0].get('message') or {}
        content = message.get('content')
        if isinstance(content, str) and content:
            return content
    raise RuntimeError('OpenRouter response did not contain message content')


def _normalize_sections(sections: dict[str, Any]) -> dict[str, Any]:
    missing = [key for key in REQUIRED_SECTIONS if key not in sections]
    if missing:
        raise RuntimeError(f'Model response missing required sections: {", ".join(missing)}')
    return sections


def _normalize_provider_response(provider_id: str, raw_response: dict[str, Any]) -> dict[str, Any]:
    if provider_id == 'openai-gpt':
        text = _extract_openai_text(raw_response)
    elif provider_id == 'anthropic-claude':
        text = _extract_anthropic_text(raw_response)
    elif provider_id == 'openrouter-open-weights':
        text = _extract_openrouter_text(raw_response)
    else:
        raise RuntimeError(f'Unsupported provider {provider_id}')

    parsed = json.loads(text)
    return {
        'provider_response': text,
        'sections': _normalize_sections(parsed),
    }


def run_live_provider_review(provider: dict[str, Any], payload: dict[str, Any], action_reviews: list[dict[str, Any]]) -> dict[str, Any]:
    model_name = selected_model_for_provider(provider['id'])
    if not model_name:
        raise RuntimeError(f"No model configured for provider {provider['id']}")

    if provider['id'] == 'openai-gpt':
        url, headers, body = _build_openai_request(provider, payload, action_reviews)
    elif provider['id'] == 'anthropic-claude':
        url, headers, body = _build_anthropic_request(provider, payload, action_reviews)
    elif provider['id'] == 'openrouter-open-weights':
        url, headers, body = _build_openrouter_request(provider, payload, action_reviews)
    else:
        raise RuntimeError(f"Unsupported live provider {provider['id']}")

    raw_response = _post_json(url, headers, body)
    normalized = _normalize_provider_response(provider['id'], raw_response)
    normalized['provider_response'] = (
        f"Live governance review via {provider['display_name']} using model {model_name}. "
        f"Raw provider output normalized successfully."
    )
    return normalized
