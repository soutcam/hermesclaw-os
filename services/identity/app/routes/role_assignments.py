from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_session
from ..models import Principal, RoleAssignment, Tenant, Workspace
from ..schemas import CreateRoleAssignmentRequest

router = APIRouter()

@router.get('')
async def list_role_assignments(session: Session = Depends(get_session)):
    items = session.query(RoleAssignment).order_by(RoleAssignment.id.asc()).all()
    return {"items": [{"id": item.id, "principal_id": item.principal_id, "tenant_id": item.tenant_id, "workspace_id": item.workspace_id, "role": item.role} for item in items]}

@router.post('', status_code=status.HTTP_201_CREATED)
async def create_role_assignment(payload: CreateRoleAssignmentRequest, session: Session = Depends(get_session)):
    principal = session.get(Principal, payload.principal_id)
    tenant = session.get(Tenant, payload.tenant_id)
    workspace = session.get(Workspace, payload.workspace_id)
    if not principal:
        raise HTTPException(status_code=404, detail='principal_not_found')
    if not tenant:
        raise HTTPException(status_code=404, detail='tenant_not_found')
    if not workspace:
        raise HTTPException(status_code=404, detail='workspace_not_found')
    assignment = RoleAssignment(
        principal_id=payload.principal_id,
        tenant_id=payload.tenant_id,
        workspace_id=payload.workspace_id,
        role=payload.role,
    )
    session.add(assignment)
    session.commit()
    session.refresh(assignment)
    return {"id": assignment.id, "principal_id": assignment.principal_id, "tenant_id": assignment.tenant_id, "workspace_id": assignment.workspace_id, "role": assignment.role}
