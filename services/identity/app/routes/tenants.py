from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from ..database import get_session
from ..models import Tenant
from ..schemas import CreateTenantRequest

router = APIRouter()

@router.get('')
async def list_tenants(session: Session = Depends(get_session)):
    items = session.query(Tenant).order_by(Tenant.name.asc()).all()
    return {"items": [{"id": item.id, "name": item.name} for item in items]}

@router.post('', status_code=status.HTTP_201_CREATED)
async def create_tenant(payload: CreateTenantRequest, session: Session = Depends(get_session)):
    tenant = Tenant(name=payload.name)
    session.add(tenant)
    session.commit()
    session.refresh(tenant)
    return {"id": tenant.id, "name": tenant.name}
