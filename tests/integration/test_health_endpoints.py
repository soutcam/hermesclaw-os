from fastapi.testclient import TestClient
from services.api_gateway.app.main import app as api_app

def test_api_gateway_health():
    client = TestClient(api_app)
    res = client.get('/health')
    assert res.status_code == 200
    assert res.json()['ok'] is True
