from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_session
from ..models import ApprovalRecord
from ..schemas import CreateApprovalRequest

router = APIRouter()

@router.get('')
async def list_approvals(session: Session = Depends(get_session)):
    items = session.query(ApprovalRecord).order_by(ApprovalRecord.id.asc()).all()
    return {"items": [{"id": item.id, "status": item.status, "reason": item.reason} for item in items]}

@router.post('', status_code=status.HTTP_201_CREATED)
async def create_approval(payload: CreateApprovalRequest, session: Session = Depends(get_session)):
    approval = ApprovalRecord(reason=payload.reason, status='pending')
    session.add(approval)
    session.commit()
    session.refresh(approval)
    return {"id": approval.id, "status": approval.status, "reason": approval.reason}

@router.post('/{approval_id}/approve')
async def approve(approval_id: str, session: Session = Depends(get_session)):
    approval = session.get(ApprovalRecord, approval_id)
    if not approval:
        raise HTTPException(status_code=404, detail='approval_not_found')
    approval.status = 'approved'
    session.commit()
    return {"id": approval.id, "status": approval.status, "reason": approval.reason}

@router.post('/{approval_id}/deny')
async def deny(approval_id: str, session: Session = Depends(get_session)):
    approval = session.get(ApprovalRecord, approval_id)
    if not approval:
        raise HTTPException(status_code=404, detail='approval_not_found')
    approval.status = 'denied'
    session.commit()
    return {"id": approval.id, "status": approval.status, "reason": approval.reason}
