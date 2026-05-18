from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routes.approvals import router as approvals_router
from .routes.dashboard import router as dashboard_router
from .routes.executions import router as executions_router
from .routes.governance import router as governance_router
from .routes.goals import router as goals_router
from .routes.health import router as health_router
from .routes.onboarding import router as onboarding_router
from .routes.status import router as status_router
from .routes.tasks import router as tasks_router
from .routes.tenants import router as tenants_router
from .routes.workspaces import router as workspaces_router

app = FastAPI(title='HermesClaw API Gateway')
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=False,
    allow_methods=['*'],
    allow_headers=['*'],
)
app.include_router(health_router)
app.include_router(status_router, prefix='/v1/status', tags=['status'])
app.include_router(onboarding_router, prefix='/v1/onboarding', tags=['onboarding'])
app.include_router(dashboard_router, prefix='/v1/dashboard', tags=['dashboard'])
app.include_router(tenants_router, prefix='/v1/tenants', tags=['tenants'])
app.include_router(workspaces_router, prefix='/v1/workspaces', tags=['workspaces'])
app.include_router(goals_router, prefix='/v1/goals', tags=['goals'])
app.include_router(approvals_router, prefix='/v1/approvals', tags=['approvals'])
app.include_router(tasks_router, prefix='/v1/tasks', tags=['tasks'])
app.include_router(executions_router, prefix='/v1/executions', tags=['executions'])
app.include_router(governance_router, prefix='/v1/governance', tags=['governance'])
