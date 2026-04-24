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

class CreatePrincipalRequest(BaseModel):
    type: str
    display_name: str

class PrincipalSchema(BaseModel):
    id: str
    type: str
    display_name: str

class CreateRoleAssignmentRequest(BaseModel):
    principal_id: str
    tenant_id: str
    workspace_id: str
    role: str

class RoleAssignmentSchema(BaseModel):
    id: str
    principal_id: str
    tenant_id: str
    workspace_id: str
    role: str
