from fastapi import APIRouter
from ..schemas import GoalRequest
from ..planner import plan_goal

router = APIRouter()

@router.post('')
async def create_goal(goal: GoalRequest):
    return plan_goal(goal.text)
