# HermesClaw OS

HermesClaw OS is a cross-platform, AI-native company-building operating system for founders managing multiple companies, agents, and workflows.

## The global problem
Organizations are rapidly deploying AI agents across operations, finance, customer support, cybersecurity, healthcare, logistics, and automation workflows. Most AI systems still optimize capability faster than governance, creating serious risk around unauthorized external actions, compliance failures, insecure automation, hallucinated execution, and untraceable AI decisions.

HermesClaw exists to solve that problem by enforcing governed execution rather than unrestricted autonomy.

## What makes HermesClaw different
HermesClaw is not just a chatbot or workflow engine. It is a **governed AI operating system** designed to separate:
- reasoning
- approval
- execution
- governance

Core doctrine:
- AI may reason, recommend, draft, prepare, queue, and explain work.
- External execution requires **explicit human approval**.

This architecture gives HermesClaw a safer enterprise posture for healthcare, finance, insurance, cybersecurity, government, and other regulated environments.

## Multi-model architecture direction
HermesClaw now includes a governance model layer in the API gateway so multiple large language model providers can be attached behind one governed surface.

Current model-layer architecture includes:
- built-in deterministic governance strategist
- OpenAI attachment slot
- Anthropic/Claude attachment slot
- OpenRouter/open-weight attachment slot
- HermesClaw learning-core roadmap slot

This means HermesClaw is being structured to:
- use external frontier models directly under governance
- route future model decisions through one approval-aware layer
- accumulate memory and distillation readiness for a future HermesClaw-native model stack

## Phase 1 scaffold
This starter repository includes:
- Electron desktop shell
- React web admin shell
- FastAPI API gateway
- Identity service skeleton
- Orchestrator service skeleton
- Approvals service skeleton
- Shared UI/types packages
- Docker Compose local stack
- CI baseline

## Workspace layout
- `apps/desktop` — Windows/macOS desktop shell
- `apps/web` — web admin console
- `services/*` — backend services
- `packages/*` — shared packages
- `docs/*` — product and architecture docs

## Quick start
```bash
pnpm install
python -m venv .venv
source .venv/bin/activate
pip install -e .
docker compose up -d postgres redis
```

## Run the functional local MVP
```bash
# optional: point the web UI at a different gateway
export VITE_API_BASE_URL=http://127.0.0.1:8011

# foreground (all services + web app)
npm run dev:mvp

# or background launcher
./scripts/dev/start_local_stack.sh
```

Local URLs:
- Web app: `http://127.0.0.1:4173`
- API gateway: `http://127.0.0.1:8011`
- Identity service: `http://127.0.0.1:8001/health`
- Orchestrator: `http://127.0.0.1:8002/health`
- Approvals: `http://127.0.0.1:8003/health`
- Execution: `http://127.0.0.1:8004/health`

Notes:
- Copy `.env.example` to `.env` if you want explicit local configuration overrides.
- The web UI now supports `VITE_API_BASE_URL` and will keep rendering partial dashboard data if some backend endpoints fail.
- Hermes/OpenClaw execution must remain permission-gated; external actions require explicit approval before dispatch.
- Approved external-action jobs now persist execution metadata, dispatch through the local supervised worker, support retry recovery, and write artifacts under `artifacts/executions/`.
- Web and desktop operators can inspect execution artifacts through the built-in artifact viewer and download the JSON payloads for audit/debugging.
- `scripts/dev/start_local_stack.sh` now starts a lightweight polling execution worker alongside the API services.
- Governance/model-layer endpoints are now available under `/v1/governance/*` for provider manifests, risk scoring, and strategic review output.
- Provider manifests now expose live-routing readiness, selected model wiring, and deterministic fallback behavior for OpenAI, Claude, and OpenRouter attachment paths.
- Live provider adapters now build real vendor-specific request payloads and normalize responses from OpenAI Responses API, Anthropic Messages API, and OpenRouter chat-completions format into one governance schema.
- Governance routing policy can now auto-select between builtin and live providers based on workflow risk, regulated context, and provider readiness via `/v1/governance/routing-policy/evaluate`.

To stop the background stack:
```bash
./scripts/dev/stop_local_stack.sh
```

## Planning and execution docs
- [MVP scope freeze](docs/product/mvp-scope-freeze.md)
- [Product requirements](docs/product/prd.md)
- [90-day implementation roadmap](docs/roadmap/90-day-implementation-roadmap.md)
- [First 20 engineering tickets](docs/backlog/first-20-engineering-tickets.md)
- [System overview](docs/architecture/system-overview.md)
- [OpenClaw integration](docs/architecture/openclaw-integration.md)

## Current status
This is a Phase 1 scaffold, not a full production implementation.

Recent additions:
- MVP scope freeze completed
- first 20 engineering tickets documented
- mobile companion placeholder package added
- execution persistence and supervised local dispatch added
- approval-to-execution auto handoff with artifact capture added
- browser runtime placeholder boundary added

## Current milestone
**Current milestone:** first 20-ticket foundation backlog complete; use this repo state to launch the next implementation wave around real runtime integration, governance hardening, and production readiness.

## Progress checklist
- [x] HC-001
- [x] HC-002
- [x] HC-003
- [x] HC-004
- [x] HC-005
- [x] HC-006
- [x] HC-007
- [x] HC-008
- [x] HC-009
- [x] HC-010
- [x] HC-011
- [x] HC-012
- [x] HC-013
- [x] HC-014
- [x] HC-015
- [x] HC-016
- [x] HC-017
- [x] HC-018
- [x] HC-019
- [x] HC-020

## Label guidance
Use these labels when creating GitHub issues from the backlog:
- priority: `p0`, `p1`, `p2`
- area: `backend`, `frontend`, `runtime`, `security`, `docs`, `infra`, `testing`
