# HermesClaw OS

HermesClaw OS is a cross-platform, AI-native company-building operating system for founders managing multiple companies, agents, and workflows.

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

## Current status
This is a Phase 1 scaffold, not a full production implementation.
