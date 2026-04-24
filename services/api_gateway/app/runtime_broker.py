from datetime import datetime, timezone

from .schemas import (
    RuntimeDescriptor,
    RuntimeHealth,
    RuntimeRegistryManifest,
    ServiceStatus,
    ServiceStatusManifest,
)


SERVICE_BLUEPRINTS = [
    {
        'id': 'api-gateway',
        'name': 'api-gateway',
        'kind': 'control-plane',
        'status': 'healthy',
        'healthcheck_path': '/health',
        'summary': 'Routing control-plane traffic and status manifests.',
        'latency_ms': 18,
    },
    {
        'id': 'identity',
        'name': 'identity',
        'kind': 'control-plane',
        'status': 'healthy',
        'healthcheck_path': 'http://localhost:8001/health',
        'summary': 'Tenant and workspace metadata are reachable.',
        'latency_ms': 24,
    },
    {
        'id': 'orchestrator',
        'name': 'orchestrator',
        'kind': 'control-plane',
        'status': 'degraded',
        'healthcheck_path': 'http://localhost:8002/health',
        'summary': 'Goal planning is responsive; execution telemetry is delayed.',
        'latency_ms': 43,
    },
    {
        'id': 'approvals',
        'name': 'approvals',
        'kind': 'control-plane',
        'status': 'healthy',
        'healthcheck_path': 'http://localhost:8003/health',
        'summary': 'Human approval inbox is online for queued decisions.',
        'latency_ms': 31,
    },
]


RUNTIME_BLUEPRINTS = [
    {
        'id': 'browser-runtime',
        'provider': 'systemverse',
        'display_name': 'Built-in Browser Runtime',
        'enabled': True,
        'status': 'active',
        'launch_stage': 'active',
        'session_mode': 'managed',
        'capabilities': ['browser-automation', 'artifact-capture'],
        'health': {
            'status': 'healthy',
            'details': {'source': 'static bootstrap manifest'},
        },
    },
    {
        'id': 'openclaw',
        'provider': 'openclaw',
        'display_name': 'OpenClaw Adapter',
        'enabled': False,
        'status': 'planned',
        'launch_stage': 'planned',
        'session_mode': 'external-linked',
        'capabilities': ['browser-automation', 'desktop-control', 'artifact-capture'],
        'health': {
            'status': 'unavailable',
            'details': {'reason': 'adapter not configured'},
        },
    },
]


DEFAULT_RUNTIME_ID = 'browser-runtime'


def _timestamp() -> datetime:
    return datetime.now(timezone.utc)


def _build_service_status(blueprint: dict, checked_at: datetime) -> ServiceStatus:
    return ServiceStatus(updated_at=checked_at, **blueprint)


def list_services() -> ServiceStatusManifest:
    generated_at = _timestamp()
    services = [_build_service_status(service, generated_at) for service in SERVICE_BLUEPRINTS]
    return ServiceStatusManifest(
        service_count=len(services),
        environment='local',
        generated_at=generated_at,
        shell={
            'web_default_route': 'overview',
            'desktop_default_route': 'mission-control',
        },
        services=services,
    )


def _build_runtime_descriptor(blueprint: dict) -> RuntimeDescriptor:
    return RuntimeDescriptor(
        **{
            **blueprint,
            'health': RuntimeHealth(checked_at=_timestamp(), **blueprint['health']),
        }
    )


def list_runtimes() -> RuntimeRegistryManifest:
    runtimes = [_build_runtime_descriptor(runtime) for runtime in RUNTIME_BLUEPRINTS]
    return RuntimeRegistryManifest(
        runtime_count=len(runtimes),
        default_runtime_id=DEFAULT_RUNTIME_ID,
        runtimes=runtimes,
    )


def get_runtime(runtime_id: str) -> RuntimeDescriptor | None:
    for runtime in RUNTIME_BLUEPRINTS:
        if runtime['id'] == runtime_id:
            return _build_runtime_descriptor(runtime)
    return None
