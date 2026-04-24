from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from ..database import get_session
from ..models import Principal
from ..schemas import CreatePrincipalRequest

router = APIRouter()

@router.get('')
async def list_principals(session: Session = Depends(get_session)):
    items = session.query(Principal).order_by(Principal.display_name.asc()).all()
    return {"items": [{"id": item.id, "type": item.type, "display_name": item.display_name} for item in items]}

@router.post('', status_code=status.HTTP_201_CREATED)
async def create_principal(payload: CreatePrincipalRequest, session: Session = Depends(get_session)):
    principal = Principal(type=payload.type, display_name=payload.display_name)
    session.add(principal)
    session.commit()
    session.refresh(principal)
    return {"id": principal.id, "type": principal.type, "display_name": principal.display_name}
