from fastapi import APIRouter
router = APIRouter()

@router.get('')
async def list_tenants():
    return {'items': [{'id': 'tenant_demo', 'name': 'Demo Company'}]}
