from pydantic import BaseModel

class GoalRequest(BaseModel):
    text: str

class GoalPlan(BaseModel):
    objective: str
    tasks: list[str]
