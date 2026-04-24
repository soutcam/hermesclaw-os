from fastapi.testclient import TestClient
from services.approvals.app.main import app

def test_approval_transition():
    client = TestClient(app)
    res = client.post('/approvals/approval_1/approve')
    assert res.status_code == 200
    assert res.json()['status'] == 'approved'
