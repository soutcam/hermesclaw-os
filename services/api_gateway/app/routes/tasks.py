from fastapi import APIRouter
router = APIRouter()

@router.get('')
async def list_tasks():
    return {'items': [{'id': 'task_demo', 'title': 'Demo task', 'status': 'pending'}]}
