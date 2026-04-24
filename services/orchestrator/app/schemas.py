from pydantic import BaseModel


class GoalRequest(BaseModel):
    text: str


class WorkflowSchema(BaseModel):
    id: str
    goal_id: str
    status: str
    tasks: list[str]


class GoalSchema(BaseModel):
    id: str
    text: str
    objective: str
    workflow: WorkflowSchema
