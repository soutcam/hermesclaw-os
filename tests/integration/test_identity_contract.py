from fastapi.testclient import TestClient
from services.identity.app.main import app


def test_create_and_list_tenant_and_workspace():
    client = TestClient(app)

    create_tenant = client.post('/tenants', json={'name': 'WeDoIt Insurance'})
    assert create_tenant.status_code == 201
    tenant = create_tenant.json()
    assert tenant['name'] == 'WeDoIt Insurance'
    assert tenant['id']

    create_workspace = client.post(
        '/workspaces',
        json={'tenant_id': tenant['id'], 'name': 'Growth'}
    )
    assert create_workspace.status_code == 201
    workspace = create_workspace.json()
    assert workspace['tenant_id'] == tenant['id']
    assert workspace['name'] == 'Growth'

    tenant_list = client.get('/tenants')
    assert tenant_list.status_code == 200
    assert any(item['id'] == tenant['id'] for item in tenant_list.json()['items'])

    workspace_list = client.get('/workspaces')
    assert workspace_list.status_code == 200
    assert any(item['id'] == workspace['id'] for item in workspace_list.json()['items'])
