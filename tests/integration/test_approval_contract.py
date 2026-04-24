from fastapi.testclient import TestClient
from services.approvals.app.main import app


def test_create_list_and_transition_approval():
    client = TestClient(app)

    created = client.post('/approvals', json={'reason': 'External action'})
    assert created.status_code == 201
    approval = created.json()
    assert approval['status'] == 'pending'
    assert approval['reason'] == 'External action'
    assert approval['id']

    res = client.post(f"/approvals/{approval['id']}/approve")
    assert res.status_code == 200
    assert res.json()['status'] == 'approved'

    listed = client.get('/approvals')
    assert listed.status_code == 200
    items = listed.json()['items']
    assert any(item['id'] == approval['id'] and item['status'] == 'approved' for item in items)
