from fastapi import APIRouter
router = APIRouter()

@router.get('')
async def list_workspaces():
    return {"items": [{"id": "workspace_growth", "tenant_id": "tenant_demo", "name": "Growth"}]}
