# HermesClaw OS Starter Repo Execution Plan

> **For Hermes:** Use subagent-driven-development skill to implement this plan task-by-task.

**Goal:** Create the initial HermesClaw OS monorepo and deliver a working Phase 1 foundation with desktop shell, web admin shell, API gateway skeleton, identity/tenant service, orchestrator skeleton, approvals foundation, and core documentation.

**Architecture:** Start with a monorepo that separates apps, backend services, shared packages, plugins, and infrastructure. Build the control plane first before advanced execution runtimes. Keep Phase 1 focused on structure, contracts, health, auth placeholders, tenants, goals/tasks, and approvals.

**Tech Stack:** TypeScript, React, Electron, Python, FastAPI, PostgreSQL, Redis, pnpm, Turbo, Docker Compose, GitHub Actions.

---

## Current context / assumptions
- This is a net-new repository.
- The product is desktop-first for Windows/macOS, with web admin and future mobile companion.
- OpenClaw integration exists as a future runtime adapter, not required for starter repo completion.
- Phase 1 should prioritize clean structure and buildability over advanced automation.

## Phase 1 scope
Included:
- Monorepo scaffold
- Root tooling/config
- Desktop app shell
- Web app shell
- API gateway skeleton
- Identity service skeleton
- Orchestrator service skeleton
- Shared types/package foundations
- Docs folder and core docs
- Docker Compose local dev stack
- GitHub Actions CI baseline

Not included yet:
- Full browser runtime
- Full deployer service
- Knowledge graph implementation
- Forecasting/simulation engine
- Mobile app implementation
- Investor/mentor ranking engine logic

## Proposed directory layout
```text
hermesclaw-os/
├─ README.md
├─ LICENSE
├─ .env.example
├─ .gitignore
├─ docker-compose.yml
├─ Makefile
├─ pnpm-workspace.yaml
├─ turbo.json
├─ pyproject.toml
├─ docs/
├─ apps/
│  ├─ desktop/
│  └─ web/
├─ services/
│  ├─ api-gateway/
│  ├─ identity/
│  ├─ orchestrator/
│  └─ approvals/
├─ packages/
│  ├─ ui/
│  ├─ types/
│  └─ sdk/
├─ infrastructure/
│  └─ github-actions/
└─ tests/
```

## Execution sequence

### Task 1: Initialize repository root
**Objective:** Create the root repo files and workspace tooling.

**Files:**
- Create: `README.md`
- Create: `LICENSE`
- Create: `.env.example`
- Create: `.gitignore`
- Create: `Makefile`
- Create: `pnpm-workspace.yaml`
- Create: `turbo.json`
- Create: `pyproject.toml`

**Steps:**
1. Create repo root files.
2. Add basic README with product summary and workspace commands.
3. Add workspace config for TypeScript and Python services.
4. Add root Makefile for bootstrap/test/dev tasks.
5. Verify file structure exists.

**Verification:**
- Root files present.
- Workspace commands resolve without syntax errors.

---

### Task 2: Create docs foundation
**Objective:** Add the minimum documentation structure.

**Files:**
- Create: `docs/product/prd.md`
- Create: `docs/architecture/system-overview.md`
- Create: `docs/architecture/tenant-model.md`
- Create: `docs/architecture/openclaw-integration.md`
- Create: `docs/roadmap/phase-1.md`

**Steps:**
1. Copy/adapt content from the planning documents already created.
2. Add concise index links in README.
3. Verify docs structure is easy to navigate.

**Verification:**
- Docs exist under stable paths.
- README links point to valid files.

---

### Task 3: Create desktop shell
**Objective:** Add Electron + React desktop shell with placeholder routes.

**Files:**
- Create: `apps/desktop/package.json`
- Create: `apps/desktop/electron/main.ts`
- Create: `apps/desktop/electron/preload.ts`
- Create: `apps/desktop/src/app/App.tsx`
- Create: `apps/desktop/src/pages/Dashboard.tsx`
- Create: `apps/desktop/src/pages/Approvals.tsx`
- Create: `apps/desktop/src/pages/Tasks.tsx`

**Steps:**
1. Initialize Electron shell.
2. Create basic React UI with navigation.
3. Add placeholder cards for goals, approvals, and company dashboard.
4. Wire local dev startup command.

**Verification:**
- Desktop app launches.
- User can switch between placeholder screens.

---

### Task 4: Create web admin shell
**Objective:** Add React web app for admin/workspace views.

**Files:**
- Create: `apps/web/package.json`
- Create: `apps/web/src/app/App.tsx`
- Create: `apps/web/src/pages/Home.tsx`
- Create: `apps/web/src/pages/Tenants.tsx`
- Create: `apps/web/src/pages/Policies.tsx`
- Create: `apps/web/src/pages/Agents.tsx`

**Steps:**
1. Initialize web app.
2. Add routes for tenants, policies, and agents.
3. Add placeholder data models and cards.

**Verification:**
- Web app runs locally.
- Routes render without runtime errors.

---

### Task 5: Create shared package foundations
**Objective:** Add shared design system and shared types package.

**Files:**
- Create: `packages/ui/package.json`
- Create: `packages/ui/src/index.ts`
- Create: `packages/types/package.json`
- Create: `packages/types/src/index.ts`
- Create: `packages/sdk/package.json`
- Create: `packages/sdk/src/index.ts`

**Steps:**
1. Define shared DTOs for tenant, workspace, task, approval, runtime.
2. Create base UI components (card, badge, layout shell).
3. Export simple SDK client placeholders.

**Verification:**
- Desktop and web apps import shared packages successfully.

---

### Task 6: Create API gateway skeleton
**Objective:** Stand up FastAPI gateway with health, auth placeholder, and versioned routes.

**Files:**
- Create: `services/api-gateway/app/main.py`
- Create: `services/api-gateway/app/routes/health.py`
- Create: `services/api-gateway/app/routes/tasks.py`
- Create: `services/api-gateway/app/routes/tenants.py`
- Create: `services/api-gateway/app/config.py`

**Steps:**
1. Create FastAPI app.
2. Add `/health` endpoint.
3. Add placeholder `/v1/tasks` and `/v1/tenants` endpoints.
4. Add config loading and CORS.

**Verification:**
- `GET /health` returns `{ "ok": true }`.
- Placeholder routes respond with mock payloads.

---

### Task 7: Create identity service skeleton
**Objective:** Define tenant/workspace/user/agent models and service boundaries.

**Files:**
- Create: `services/identity/app/main.py`
- Create: `services/identity/app/models.py`
- Create: `services/identity/app/routes/tenants.py`
- Create: `services/identity/app/routes/workspaces.py`
- Create: `services/identity/app/schemas.py`

**Steps:**
1. Add models for tenant, workspace, principal, role assignment.
2. Add mock CRUD endpoints.
3. Define contract with API gateway.

**Verification:**
- Mock tenant/workspace CRUD works.
- Schema can represent human, agent, and agency principals.

---

### Task 8: Create orchestrator skeleton
**Objective:** Establish goal intake and plan-generation boundaries.

**Files:**
- Create: `services/orchestrator/app/main.py`
- Create: `services/orchestrator/app/routes/goals.py`
- Create: `services/orchestrator/app/planner.py`
- Create: `services/orchestrator/app/schemas.py`

**Steps:**
1. Add goal intake endpoint.
2. Return a mock structured plan from goal text.
3. Define planner output schema.

**Verification:**
- Posting a goal returns structured objectives and tasks in mock form.

---

### Task 9: Create approvals service foundation
**Objective:** Establish approval records and risk gating placeholders.

**Files:**
- Create: `services/approvals/app/main.py`
- Create: `services/approvals/app/routes/approvals.py`
- Create: `services/approvals/app/schemas.py`

**Steps:**
1. Create approval request/approve/deny endpoints.
2. Add status model and audit fields.
3. Add sample response payloads.

**Verification:**
- Approval endpoints respond correctly with mock status transitions.

---

### Task 10: Create local development stack
**Objective:** Make the starter repo runnable.

**Files:**
- Create: `docker-compose.yml`
- Create: `services/api-gateway/Dockerfile`
- Create: `services/identity/Dockerfile`
- Create: `services/orchestrator/Dockerfile`
- Create: `services/approvals/Dockerfile`

**Steps:**
1. Add Postgres and Redis.
2. Add service containers.
3. Add local environment configuration.

**Verification:**
- `docker compose up` starts local stack.
- Health endpoints become reachable.

---

### Task 11: Create CI baseline
**Objective:** Add first-pass CI for lint/build/test.

**Files:**
- Create: `.github/workflows/ci.yml`

**Steps:**
1. Run frontend install/build.
2. Run Python checks/tests.
3. Validate workspace integrity.

**Verification:**
- CI runs on pull requests.

---

### Task 12: Create first tests
**Objective:** Add smoke tests proving structure works.

**Files:**
- Create: `tests/integration/test_health_endpoints.py`
- Create: `tests/integration/test_goal_intake_contract.py`
- Create: `tests/integration/test_approval_contract.py`

**Steps:**
1. Add tests for health, goal intake, and approvals.
2. Run against local services or test app instances.

**Verification:**
- Smoke tests pass.

---

## Validation checklist
- Desktop shell starts.
- Web shell starts.
- API gateway health route works.
- Identity service can represent companies/workspaces.
- Orchestrator can accept a goal and return structured mock plan.
- Approvals service can create and update approval status.
- Docker Compose runs locally.
- CI passes.

## Risks / tradeoffs
- Electron adds weight, but speeds cross-platform delivery.
- Monorepo increases up-front setup cost, but strongly helps long-term scale.
- Mock flows are necessary early to move quickly before full runtime integration.

## Open questions
1. Which company should be the first seeded tenant?
2. Should the desktop shell authenticate locally first or against cloud auth immediately?
3. Which cloud target should be the default in Phase 2 for deployer work?

## Recommended next document
After this starter repo plan, create GitHub issues and implementation tickets aligned 1:1 with the tasks above.
