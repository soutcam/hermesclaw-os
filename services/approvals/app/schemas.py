from pydantic import BaseModel

class Approval(BaseModel):
    id: str
    status: str
    reason: str
