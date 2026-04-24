from fastapi import APIRouter
router = APIRouter()

@router.get('')
async def list_approvals():
    return {"items": [{"id": "approval_1", "status": "pending", "reason": "External action"}]}

@router.post('/{approval_id}/approve')
async def approve(approval_id: str):
    return {"id": approval_id, "status": "approved"}

@router.post('/{approval_id}/deny')
async def deny(approval_id: str):
    return {"id": approval_id, "status": "denied"}
