from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field


RuntimeHealthStatus = Literal['healthy', 'degraded', 'unavailable', 'unauthorized', 'maintenance']
RuntimeLaunchStage = Literal['active', 'planned', 'disabled']
RuntimeSessionMode = Literal['stateless', 'managed', 'external-linked']
ServiceKind = Literal['control-plane', 'execution-plane']


class ServiceStatus(BaseModel):
    id: str
    name: str
    kind: ServiceKind
    status: RuntimeHealthStatus
    healthcheck_path: str
    summary: str
    latency_ms: int
    updated_at: datetime


class ShellDefaults(BaseModel):
    web_default_route: str
    desktop_default_route: str


class ServiceStatusManifest(BaseModel):
    service_count: int
    environment: str
    generated_at: datetime
    shell: ShellDefaults
    services: list[ServiceStatus]


class RuntimeHealth(BaseModel):
    status: RuntimeHealthStatus
    checked_at: datetime
    details: dict[str, str] = Field(default_factory=dict)


class RuntimeDescriptor(BaseModel):
    id: str
    provider: str
    display_name: str
    enabled: bool
    status: RuntimeLaunchStage
    launch_stage: RuntimeLaunchStage
    session_mode: RuntimeSessionMode
    summary: str
    updated_at: datetime
    capabilities: list[str]
    health: RuntimeHealth


class RuntimeRegistryManifest(BaseModel):
    runtime_count: int
    default_runtime_id: str
    runtimes: list[RuntimeDescriptor]


class CreateTenantRequest(BaseModel):
    name: str


class TenantResponse(BaseModel):
    id: str
    name: str


class TenantListResponse(BaseModel):
    items: list[TenantResponse]


class CreateWorkspaceRequest(BaseModel):
    tenant_id: str
    name: str


class WorkspaceResponse(BaseModel):
    id: str
    tenant_id: str
    name: str


class WorkspaceListResponse(BaseModel):
    items: list[WorkspaceResponse]


class GoalRequest(BaseModel):
    tenant_id: str = 'unassigned'
    workspace_id: str = 'unassigned'
    text: str


class WorkflowResponse(BaseModel):
    id: str
    goal_id: str
    status: str
    tasks: list[str]


class GoalTaskResponse(BaseModel):
    id: str
    goal_id: str
    tenant_id: str
    workspace_id: str
    title: str
    description: str
    phase_name: str
    status: str
    owner: str
    due_at: str | None = None
    requires_approval: bool
    approval_id: str | None = None
    sort_order: int
    source: str = 'goal-workflow'
    metadata: dict[str, Any] = Field(default_factory=dict)


class GoalResponse(BaseModel):
    id: str
    tenant_id: str
    workspace_id: str
    text: str
    objective: str
    status: str
    status_history: list[str]
    next_step: str
    workflow: WorkflowResponse
    execution_tasks: list[GoalTaskResponse]


class GoalListResponse(BaseModel):
    items: list[GoalResponse]


class BlueprintPhase(BaseModel):
    name: str
    outcome: str
    tasks: list[str]


class GoalBlueprintResponse(BaseModel):
    goal_id: str
    tenant_id: str
    workspace_id: str
    objective: str
    current_status: str
    next_step: str
    briefing: str
    focus_area: str
    phases: list[BlueprintPhase]
    success_metrics: list[str]
    risks: list[str]
    execution_checklist: list[str]


class CreateApprovalRequest(BaseModel):
    reason: str
    requested_by: str = 'unknown'
    tenant_id: str | None = None
    workspace_id: str | None = None
    goal_id: str | None = None
    task_id: str | None = None
    approval_type: str = 'general'
    metadata: dict[str, Any] = Field(default_factory=dict)


class ApprovalDecisionRequest(BaseModel):
    actor: str = 'operator'
    comment: str | None = None


class ApprovalResponse(BaseModel):
    id: str
    tenant_id: str | None = None
    workspace_id: str | None = None
    goal_id: str | None = None
    task_id: str | None = None
    approval_type: str
    status: str
    reason: str
    requested_by: str
    created_at: str
    decision: str | None = None
    decided_by: str | None = None
    decided_at: str | None = None
    comment: str | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)


class ApprovalListResponse(BaseModel):
    items: list[ApprovalResponse]


class DashboardSummaryResponse(BaseModel):
    tenant_count: int
    workspace_count: int
    goal_count: int
    approval_count: int
    pending_approval_count: int
    service_summary: dict[str, int]
    runtime_summary: dict[str, int]
    default_runtime_id: str
    database_errors: dict[str, str]
    generated_at: datetime


class TaskRecord(BaseModel):
    id: str
    goal_id: str
    tenant_id: str
    workspace_id: str
    title: str
    description: str
    phase_name: str
    status: str
    owner: str
    due_at: str | None = None
    requires_approval: bool
    approval_id: str | None = None
    sort_order: int
    source: str = 'goal-workflow'
    metadata: dict[str, Any] = Field(default_factory=dict)


class TaskListResponse(BaseModel):
    items: list[TaskRecord]


class ExecutionArtifactResponse(BaseModel):
    artifact_id: str
    artifact_type: str
    uri: str
    status: str
    download_path: str | None = None


class ExecutionArtifactDetailResponse(BaseModel):
    artifact: ExecutionArtifactResponse
    content: Any


class ExecutionWorkerStatusResponse(BaseModel):
    worker_id: str
    mode: str
    status: str
    poll_interval_seconds: float
    heartbeat_at: str
    last_run_at: str | None = None
    processed_jobs: int = 0
    last_result_summary: str | None = None


class ArtifactStorageResponse(BaseModel):
    kind: str
    base_path: str
    retention_policy: str


class ExecutionJobResponse(BaseModel):
    execution_job_id: str
    company_id: str
    tenant_id: str
    workspace_id: str
    workflow_run_id: str | None = None
    goal_id: str | None = None
    task_id: str | None = None
    approval_id: str | None = None
    runtime_id: str
    action_type: str
    status: str
    adapter_id: str
    payload: dict[str, Any] = Field(default_factory=dict)
    artifact_storage: ArtifactStorageResponse
    artifacts: list[ExecutionArtifactResponse] = Field(default_factory=list)
    attempt_count: int = 0
    result_summary: str | None = None
    last_error: str | None = None
    created_at: str
    updated_at: str
    started_at: str | None = None
    completed_at: str | None = None


class ExecutionJobListResponse(BaseModel):
    items: list[ExecutionJobResponse]
    summary: str


class TaskStatusRequest(BaseModel):
    actor: str = 'operator'
    comment: str | None = None


class OnboardingStep(BaseModel):
    id: str
    label: str
    done: bool
    helper: str


class OnboardingSummaryResponse(BaseModel):
    headline: str
    plan_tier: str
    completion_ratio: float
    recommended_tenant_id: str | None = None
    recommended_workspace_id: str | None = None
    steps: list[OnboardingStep]
    launch_notes: list[str]


class GovernanceModelProviderResponse(BaseModel):
    id: str
    provider: str
    display_name: str
    model_family: str
    requires_api_key: bool
    configured: bool
    enabled: bool
    available: bool
    direct_attach_ready: bool
    governance_ready: bool
    learning_role: str
    summary: str
    capabilities: list[str]
    selected_model: str | None = None
    live_routing_ready: bool = False
    routing_status: str


class GovernanceModelManifestResponse(BaseModel):
    default_provider_id: str
    supports_self_learning_roadmap: bool
    providers: list[GovernanceModelProviderResponse]


class GovernanceActionRequest(BaseModel):
    action_type: str
    description: str
    requires_external_execution: bool = False
    touches_customer_data: bool = False
    financial_impact: bool = False
    legal_or_compliance_risk: bool = False
    irreversible_action: bool = False


class GovernanceActionScoreResponse(BaseModel):
    action_type: str
    description: str
    governance_score: int
    risk_level: str
    approval_required: bool
    approval_chain: list[str]
    reasons: list[str]


class GovernanceEnterpriseReadinessResponse(BaseModel):
    already_implemented: list[str]
    partially_implemented: list[str]
    not_yet_implemented: list[str]


class GovernanceRiskSummaryResponse(BaseModel):
    compliance_risks: list[str]
    security_risks: list[str]
    production_gaps: list[str]


class GovernanceReviewSectionsResponse(BaseModel):
    Problem: str
    Why_Now: str = Field(alias='Why Now')
    Solution: str
    Governance_Model: str = Field(alias='Governance Model')
    Safety_Advantage: str = Field(alias='Safety Advantage')
    Technical_Architecture: str = Field(alias='Technical Architecture')
    Business_Value: str = Field(alias='Business Value')
    Market_Opportunity: str = Field(alias='Market Opportunity')
    Enterprise_Readiness: GovernanceEnterpriseReadinessResponse = Field(alias='Enterprise Readiness')
    Risks: GovernanceRiskSummaryResponse
    Next_Improvements: list[str] = Field(alias='Next Improvements')
    Investor_Ready_Summary: str = Field(alias='Investor-Ready Summary')

    model_config = {'populate_by_name': True}


class GovernanceReviewRequest(BaseModel):
    provider_id: str = 'builtin-strategy'
    preferred_provider_id: str | None = None
    workflow_label: str = 'general'
    regulated_workflow: bool = False
    platform_summary: str
    current_capabilities: list[str] = Field(default_factory=list)
    known_gaps: list[str] = Field(default_factory=list)
    actions: list[GovernanceActionRequest] = Field(default_factory=list)


class GovernanceRoutingPolicyRequest(BaseModel):
    preferred_provider_id: str | None = None
    workflow_label: str = 'general'
    regulated_workflow: bool = False
    actions: list[GovernanceActionRequest] = Field(default_factory=list)


class GovernanceRoutingPolicyResponse(BaseModel):
    selected_provider_id: str
    routing_mode: str
    risk_level: str
    highest_governance_score: int
    workflow_label: str
    regulated_workflow: bool
    reasons: list[str]
    action_reviews: list[GovernanceActionScoreResponse]


class GovernanceModelStrategyResponse(BaseModel):
    attached_provider_ids: list[str]
    active_provider_id: str
    routing_mode: str | None = None
    routing_reasons: list[str] = Field(default_factory=list)
    self_learning_status: str
    self_learning_summary: str
    next_steps: list[str]


class GovernanceReviewResponse(BaseModel):
    selected_provider: GovernanceModelProviderResponse
    review_mode: str
    sections: GovernanceReviewSectionsResponse
    action_reviews: list[GovernanceActionScoreResponse]
    provider_response: str | None = None
    live_provider_error: str | None = None
    model_strategy: GovernanceModelStrategyResponse
