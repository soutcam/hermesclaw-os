from fastapi import FastAPI

from .database import engine
from .models import Base
from .routes.goals import goals_router, workflows_router

Base.metadata.create_all(bind=engine)


app = FastAPI(title="HermesClaw Orchestrator")


@app.get('/health')
async def health():
    return {'ok': True, 'service': 'orchestrator'}


app.include_router(goals_router, prefix='/goals', tags=['goals'])
app.include_router(workflows_router, prefix='/workflows', tags=['workflows'])
