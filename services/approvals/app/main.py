from fastapi import FastAPI
from .routes.approvals import router as approvals_router

app = FastAPI(title="HermesClaw Approvals")

@app.get('/health')
async def health():
    return {"ok": True, "service": "approvals"}

app.include_router(approvals_router, prefix="/approvals", tags=["approvals"])
