from pydantic import BaseModel

class CreateTenantRequest(BaseModel):
    name: str

class TenantSchema(BaseModel):
    id: str
    name: str

class CreateWorkspaceRequest(BaseModel):
    tenant_id: str
    name: str

class WorkspaceSchema(BaseModel):
    id: str
    tenant_id: str
    name: str
