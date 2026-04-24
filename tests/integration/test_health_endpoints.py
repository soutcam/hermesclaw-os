from fastapi.testclient import TestClient
from services.api_gateway.app.main import app as api_app


def test_api_gateway_health():
    client = TestClient(api_app)
    res = client.get('/health')
    assert res.status_code == 200
    assert res.json()['ok'] is True


def test_api_gateway_service_status_manifest():
    client = TestClient(api_app)
    res = client.get('/v1/status/services')
    assert res.status_code == 200
    body = res.json()
    assert 'services' in body
    names = {service['name'] for service in body['services']}
    assert {'api-gateway', 'identity', 'orchestrator', 'approvals'} <= names
