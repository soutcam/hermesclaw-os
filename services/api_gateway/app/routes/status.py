from fastapi import APIRouter, HTTPException

from ..runtime_broker import get_runtime, list_runtimes, list_services
from ..schemas import RuntimeDescriptor, RuntimeRegistryManifest, ServiceStatusManifest

router = APIRouter()


@router.get('/services', response_model=ServiceStatusManifest)
async def service_status_manifest() -> ServiceStatusManifest:
    return list_services()


@router.get('/runtimes', response_model=RuntimeRegistryManifest)
async def runtime_registry_manifest() -> RuntimeRegistryManifest:
    return list_runtimes()


@router.get('/runtimes/{runtime_id}', response_model=RuntimeDescriptor)
async def runtime_detail(runtime_id: str) -> RuntimeDescriptor:
    runtime = get_runtime(runtime_id)
    if runtime is None:
        raise HTTPException(status_code=404, detail='Runtime not found')
    return runtime
