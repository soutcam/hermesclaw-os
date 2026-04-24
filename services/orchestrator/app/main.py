from fastapi import FastAPI
from .routes.goals import router as goals_router

app = FastAPI(title="HermesClaw Orchestrator")

@app.get('/health')
async def health():
    return {"ok": True, "service": "orchestrator"}

app.include_router(goals_router, prefix="/goals", tags=["goals"])
