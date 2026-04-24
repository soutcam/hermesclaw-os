from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session, selectinload

from ..database import get_session
from ..models import GoalRecord, WorkflowRecord
from ..planner import plan_goal
from ..schemas import GoalRequest


goals_router = APIRouter()
workflows_router = APIRouter()


def serialize_workflow(workflow: WorkflowRecord) -> dict:
    return {
        'id': workflow.id,
        'goal_id': workflow.goal_id,
        'status': workflow.status,
        'tasks': workflow.tasks,
    }


def serialize_goal(goal: GoalRecord) -> dict:
    return {
        'id': goal.id,
        'text': goal.text,
        'objective': goal.objective,
        'workflow': serialize_workflow(goal.workflow),
    }


@goals_router.get('')
async def list_goals(session: Session = Depends(get_session)):
    items = (
        session.query(GoalRecord)
        .options(selectinload(GoalRecord.workflow))
        .order_by(GoalRecord.id.asc())
        .all()
    )
    return {'items': [serialize_goal(item) for item in items]}


@goals_router.post('', status_code=status.HTTP_201_CREATED)
async def create_goal(goal: GoalRequest, session: Session = Depends(get_session)):
    plan = plan_goal(goal.text)
    goal_record = GoalRecord(text=goal.text, objective=plan['objective'])
    goal_record.workflow = WorkflowRecord(status='planned', tasks=plan['tasks'])
    session.add(goal_record)
    session.commit()
    session.refresh(goal_record)
    session.refresh(goal_record.workflow)
    return serialize_goal(goal_record)


@goals_router.get('/{goal_id}')
async def get_goal(goal_id: str, session: Session = Depends(get_session)):
    goal = (
        session.query(GoalRecord)
        .options(selectinload(GoalRecord.workflow))
        .filter(GoalRecord.id == goal_id)
        .first()
    )
    if not goal:
        raise HTTPException(status_code=404, detail='goal_not_found')
    return serialize_goal(goal)


@workflows_router.get('')
async def list_workflows(session: Session = Depends(get_session)):
    items = session.query(WorkflowRecord).order_by(WorkflowRecord.id.asc()).all()
    return {'items': [serialize_workflow(item) for item in items]}


@workflows_router.get('/{workflow_id}')
async def get_workflow(workflow_id: str, session: Session = Depends(get_session)):
    workflow = session.get(WorkflowRecord, workflow_id)
    if not workflow:
        raise HTTPException(status_code=404, detail='workflow_not_found')
    return serialize_workflow(workflow)
