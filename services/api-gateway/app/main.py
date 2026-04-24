from fastapi import FastAPI
from .routes.health import router as health_router
from .routes.tasks import router as tasks_router
from .routes.tenants import router as tenants_router
from .routes.status import router as status_router

app = FastAPI(title='HermesClaw API Gateway')
app.include_router(health_router)
app.include_router(tasks_router, prefix='/v1/tasks', tags=['tasks'])
app.include_router(tenants_router, prefix='/v1/tenants', tags=['tenants'])
app.include_router(status_router, prefix='/v1/status', tags=['status'])
