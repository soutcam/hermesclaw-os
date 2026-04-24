from fastapi.testclient import TestClient
from services.identity.app.main import app


def test_create_principal_and_role_assignment():
    client = TestClient(app)

    tenant = client.post('/tenants', json={'name': 'SystemVerse Holdings'}).json()
    workspace = client.post('/workspaces', json={'tenant_id': tenant['id'], 'name': 'Operations'}).json()

    principal = client.post(
        '/principals',
        json={'type': 'agent', 'display_name': 'Chief of Staff Agent'}
    )
    assert principal.status_code == 201
    principal_body = principal.json()
    assert principal_body['type'] == 'agent'

    role_assignment = client.post(
        '/role-assignments',
        json={
            'principal_id': principal_body['id'],
            'tenant_id': tenant['id'],
            'workspace_id': workspace['id'],
            'role': 'operator'
        }
    )
    assert role_assignment.status_code == 201
    assignment = role_assignment.json()
    assert assignment['principal_id'] == principal_body['id']
    assert assignment['tenant_id'] == tenant['id']
    assert assignment['workspace_id'] == workspace['id']
    assert assignment['role'] == 'operator'

    principals = client.get('/principals')
    assert principals.status_code == 200
    assert any(item['id'] == principal_body['id'] for item in principals.json()['items'])

    assignments = client.get('/role-assignments')
    assert assignments.status_code == 200
    assert any(item['id'] == assignment['id'] for item in assignments.json()['items'])
