from fastapi import FastAPI
from .database import engine
from .models import Base
from .routes.approvals import router as approvals_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="HermesClaw Approvals")

@app.get('/health')
async def health():
    return {"ok": True, "service": "approvals"}

app.include_router(approvals_router, prefix="/approvals", tags=["approvals"])
