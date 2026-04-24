from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_session
from ..models import Tenant, Workspace
from ..schemas import CreateWorkspaceRequest

router = APIRouter()

@router.get('')
async def list_workspaces(session: Session = Depends(get_session)):
    items = session.query(Workspace).order_by(Workspace.name.asc()).all()
    return {"items": [{"id": item.id, "tenant_id": item.tenant_id, "name": item.name} for item in items]}

@router.post('', status_code=status.HTTP_201_CREATED)
async def create_workspace(payload: CreateWorkspaceRequest, session: Session = Depends(get_session)):
    tenant = session.get(Tenant, payload.tenant_id)
    if not tenant:
        raise HTTPException(status_code=404, detail="tenant_not_found")
    workspace = Workspace(tenant_id=payload.tenant_id, name=payload.name)
    session.add(workspace)
    session.commit()
    session.refresh(workspace)
    return {"id": workspace.id, "tenant_id": workspace.tenant_id, "name": workspace.name}
