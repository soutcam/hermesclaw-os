from pydantic import BaseModel

class TenantSchema(BaseModel):
    id: str
    name: str

class WorkspaceSchema(BaseModel):
    id: str
    tenant_id: str
    name: str
