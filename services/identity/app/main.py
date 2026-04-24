from fastapi import FastAPI
from .database import engine
from .models import Base
from .routes.principals import router as principals_router
from .routes.role_assignments import router as role_assignments_router
from .routes.tenants import router as tenants_router
from .routes.workspaces import router as workspaces_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="HermesClaw Identity Service")

@app.get('/health')
async def health():
    return {"ok": True, "service": "identity"}

app.include_router(tenants_router, prefix="/tenants", tags=["tenants"])
app.include_router(workspaces_router, prefix="/workspaces", tags=["workspaces"])
app.include_router(principals_router, prefix="/principals", tags=["principals"])
app.include_router(role_assignments_router, prefix="/role-assignments", tags=["role-assignments"])
