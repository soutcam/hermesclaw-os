from fastapi.testclient import TestClient
from services.orchestrator.app.main import app

def test_goal_intake():
    client = TestClient(app)
    res = client.post('/goals', json={'text': 'Grow revenue'})
    assert res.status_code == 200
    body = res.json()
    assert body['objective'] == 'Grow revenue'
    assert isinstance(body['tasks'], list)
