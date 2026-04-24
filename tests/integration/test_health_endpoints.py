from fastapi.testclient import TestClient
from services.api_gateway.app.main import app as api_app


client = TestClient(api_app)


def test_api_gateway_health():
    res = client.get('/health')
    assert res.status_code == 200
    assert res.json()['ok'] is True


def test_api_gateway_service_status_manifest():
    res = client.get('/v1/status/services')
    assert res.status_code == 200
    body = res.json()
    assert body['service_count'] >= 4
    assert body['environment'] == 'local'
    assert body['generated_at']
    assert body['shell'] == {
        'web_default_route': 'overview',
        'desktop_default_route': 'mission-control',
    }
    assert 'services' in body
    ids = {service['id'] for service in body['services']}
    assert {'api-gateway', 'identity', 'orchestrator', 'approvals'} <= ids
    api_gateway = next(service for service in body['services'] if service['id'] == 'api-gateway')
    assert api_gateway['kind'] == 'control-plane'
    assert api_gateway['status'] == 'healthy'
    assert api_gateway['healthcheck_path'] == '/health'
    assert api_gateway['latency_ms'] == 18
    assert api_gateway['summary']
    assert api_gateway['updated_at']

    orchestrator = next(service for service in body['services'] if service['id'] == 'orchestrator')
    assert orchestrator['status'] == 'degraded'


def test_api_gateway_runtime_registry_manifest():
    res = client.get('/v1/status/runtimes')
    assert res.status_code == 200

    body = res.json()
    assert body['runtime_count'] >= 2
    assert body['default_runtime_id'] == 'browser-runtime'

    runtimes = {runtime['id']: runtime for runtime in body['runtimes']}
    assert {'browser-runtime', 'openclaw'} <= set(runtimes)

    openclaw = runtimes['openclaw']
    assert openclaw['provider'] == 'openclaw'
    assert openclaw['status'] == 'planned'
    assert openclaw['enabled'] is False
    assert openclaw['session_mode'] == 'external-linked'
    assert 'browser-automation' in openclaw['capabilities']
    assert openclaw['health']['status'] == 'unavailable'
    assert openclaw['health']['checked_at']


def test_api_gateway_runtime_detail_manifest():
    res = client.get('/v1/status/runtimes/openclaw')
    assert res.status_code == 200

    runtime = res.json()
    assert runtime['id'] == 'openclaw'
    assert runtime['provider'] == 'openclaw'
    assert runtime['display_name'] == 'OpenClaw Adapter'
    assert runtime['launch_stage'] == 'planned'
    assert runtime['health']['status'] == 'unavailable'
    assert runtime['health']['details']['reason'] == 'adapter not configured'


def test_missing_runtime_returns_404():
    res = client.get('/v1/status/runtimes/missing-runtime')
    assert res.status_code == 404
    assert res.json()['detail'] == 'Runtime not found'
