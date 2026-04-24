from __future__ import annotations

import sys
from pathlib import Path

from fastapi.testclient import TestClient


MODULES_TO_RESET = [
    'services.orchestrator.app.database',
    'services.orchestrator.app.models',
    'services.orchestrator.app.schemas',
    'services.orchestrator.app.planner',
    'services.orchestrator.app.routes.goals',
    'services.orchestrator.app.main',
]


def build_client(monkeypatch, db_path: Path) -> TestClient:
    monkeypatch.setenv('ORCHESTRATOR_DATABASE_URL', f'sqlite:///{db_path}')
    for module_name in MODULES_TO_RESET:
        sys.modules.pop(module_name, None)

    from services.orchestrator.app.main import app

    return TestClient(app)


def test_goal_intake_persists_goal_and_workflow_records(tmp_path, monkeypatch):
    db_path = tmp_path / 'orchestrator.db'
    client = build_client(monkeypatch, db_path)

    created = client.post('/goals', json={'text': 'Grow revenue'})
    assert created.status_code == 201
    goal = created.json()

    assert goal['id']
    assert goal['text'] == 'Grow revenue'
    assert goal['objective'] == 'Grow revenue'
    assert goal['workflow']['id']
    assert goal['workflow']['goal_id'] == goal['id']
    assert goal['workflow']['status'] == 'planned'
    assert goal['workflow']['tasks'] == [
        'Clarify KPI',
        'Create initiative',
        'Assign workflow',
    ]

    listed_goals = client.get('/goals')
    assert listed_goals.status_code == 200
    assert listed_goals.json() == {'items': [goal]}

    retrieved_goal = client.get(f"/goals/{goal['id']}")
    assert retrieved_goal.status_code == 200
    assert retrieved_goal.json() == goal

    listed_workflows = client.get('/workflows')
    assert listed_workflows.status_code == 200
    assert listed_workflows.json() == {'items': [goal['workflow']]}

    retrieved_workflow = client.get(f"/workflows/{goal['workflow']['id']}")
    assert retrieved_workflow.status_code == 200
    assert retrieved_workflow.json() == goal['workflow']

    reloaded_client = build_client(monkeypatch, db_path)
    persisted_goal = reloaded_client.get(f"/goals/{goal['id']}")
    assert persisted_goal.status_code == 200
    assert persisted_goal.json() == goal


def test_goal_and_workflow_lookup_returns_not_found_for_unknown_records(tmp_path, monkeypatch):
    client = build_client(monkeypatch, tmp_path / 'orchestrator.db')

    missing_goal = client.get('/goals/missing-goal')
    assert missing_goal.status_code == 404
    assert missing_goal.json() == {'detail': 'goal_not_found'}

    missing_workflow = client.get('/workflows/missing-workflow')
    assert missing_workflow.status_code == 404
    assert missing_workflow.json() == {'detail': 'workflow_not_found'}
