from pydantic import BaseModel

class CreateApprovalRequest(BaseModel):
    reason: str

class Approval(BaseModel):
    id: str
    status: str
    reason: str
