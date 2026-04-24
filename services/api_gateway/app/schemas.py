from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


RuntimeHealthStatus = Literal['healthy', 'degraded', 'unavailable', 'unauthorized', 'maintenance']
RuntimeLaunchStage = Literal['active', 'planned', 'disabled']
RuntimeSessionMode = Literal['stateless', 'managed', 'external-linked']
ServiceKind = Literal['control-plane', 'execution-plane']


class ServiceStatus(BaseModel):
    id: str
    name: str
    kind: ServiceKind
    status: RuntimeHealthStatus
    healthcheck_path: str
    summary: str
    latency_ms: int
    updated_at: datetime


class ShellDefaults(BaseModel):
    web_default_route: str
    desktop_default_route: str


class ServiceStatusManifest(BaseModel):
    service_count: int
    environment: str
    generated_at: datetime
    shell: ShellDefaults
    services: list[ServiceStatus]


class RuntimeHealth(BaseModel):
    status: RuntimeHealthStatus
    checked_at: datetime
    details: dict[str, str] = Field(default_factory=dict)


class RuntimeDescriptor(BaseModel):
    id: str
    provider: str
    display_name: str
    enabled: bool
    status: RuntimeLaunchStage
    launch_stage: RuntimeLaunchStage
    session_mode: RuntimeSessionMode
    capabilities: list[str]
    health: RuntimeHealth


class RuntimeRegistryManifest(BaseModel):
    runtime_count: int
    default_runtime_id: str
    runtimes: list[RuntimeDescriptor]
