from fastapi import APIRouter

router = APIRouter()

@router.get('/services')
async def service_status_manifest():
    return {
        'services': [
            {'name': 'api-gateway', 'status': 'healthy', 'path': '/health'},
            {'name': 'identity', 'status': 'healthy', 'path': 'http://localhost:8001/health'},
            {'name': 'orchestrator', 'status': 'healthy', 'path': 'http://localhost:8002/health'},
            {'name': 'approvals', 'status': 'healthy', 'path': 'http://localhost:8003/health'},
        ]
    }
