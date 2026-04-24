from dataclasses import dataclass

@dataclass
class Tenant:
    id: str
    name: str

@dataclass
class Workspace:
    id: str
    tenant_id: str
    name: str
