# HermesClaw OS ↔ OpenClaw Integration Architecture

## Goal
Define how HermesClaw OS communicates with OpenClaw as an execution runtime while HermesClaw remains the control plane, governance layer, memory system, and strategic orchestrator.

## Short answer
Yes — I can do all three. I’m doing them together here:
1. integration architecture
2. API contract
3. architecture diagram

## Role split

### HermesClaw OS
Acts as the **control plane**:
- goal intake
- strategic planning
- workflow orchestration
- memory and knowledge graph
- policy and approvals
- forecasting and simulation
- agent/agency coordination
- executive dashboards

### OpenClaw
Acts as an **execution runtime**:
- browser automation
- local machine interaction
- tool execution
- desktop/browser profile control
- supervised UI automation

## Integration principle
HermesClaw should not be tightly coupled to one runtime.
Instead, OpenClaw should be one of several pluggable execution adapters.

That means HermesClaw talks to an abstract `Execution Runtime Interface`, and OpenClaw is one implementation of that interface.

## Core architecture

```text
Desktop / Web / Mobile
        |
        v
   HermesClaw API Gateway
        |
        v
   Orchestrator / Planner
        |
        +----> Policy Engine
        +----> Approval Engine
        +----> Memory / Graph
        +----> Workflow Engine
        |
        v
   Execution Runtime Broker
        |
        +----> OpenClaw Adapter
        +----> Browser Runtime Adapter
        +----> Cloud Build Adapter
        +----> API Connector Adapter
```

## Runtime broker model
HermesClaw should include an `Execution Runtime Broker` service that:
- registers available runtimes
- checks runtime health
- routes actions to the right runtime
- normalizes results into one schema
- handles retries and fallback
- records artifacts and audit trails

## Why this matters
This keeps the system flexible:
- use OpenClaw for browser-heavy tasks
- use native browser runtime for simpler tasks
- use cloud workers for builds/deployments
- use specialized runtimes later without rewriting the orchestrator

## OpenClaw adapter responsibilities
The OpenClaw adapter should:
- authenticate to the OpenClaw gateway
- check runtime health
- create or attach execution sessions
- request browser status
- issue actions like open/click/type/extract/screenshot
- retrieve structured results
- capture logs, screenshots, and errors
- translate OpenClaw-specific failures into platform-standard errors

## Session model
HermesClaw session and OpenClaw session should be linked, not merged.

### HermesClaw session
Contains:
- business goal context
- workflow/task state
- approval state
- policy context
- memory references
- tenant/workspace scope

### OpenClaw session
Contains:
- browser/runtime state
- local UI state
- cookies/profile state
- execution artifacts
- runtime-local logs

### Linkage
HermesClaw stores:
- `runtime_provider = openclaw`
- `runtime_session_id`
- `runtime_profile`
- `runtime_host`
- `last_health_status`

## Command flow

### Example: LinkedIn supervised browser action
1. User says: "Open LinkedIn and wait for manual login"
2. HermesClaw planner creates workflow step
3. Policy engine marks it as allowed-with-supervision
4. Runtime broker selects OpenClaw adapter
5. Adapter calls OpenClaw gateway
6. OpenClaw opens/controls browser runtime
7. OpenClaw returns status + screenshot/artifacts
8. HermesClaw logs action and waits for next approval/resume state

## Error handling model
Errors must be normalized.

### OpenClaw-specific examples
- gateway unavailable
- browser runtime timeout
- auth/token failure
- session not found
- browser blocked/manual intervention required

### HermesClaw normalized categories
- `runtime_unavailable`
- `runtime_timeout`
- `auth_failed`
- `manual_intervention_required`
- `policy_blocked`
- `retryable_execution_failure`
- `fatal_execution_failure`

## Health model
HermesClaw should poll or cache OpenClaw health via:
- gateway reachability
- browser status
- session availability
- version
- auth validity
- latency

Health states:
- healthy
- degraded
- unavailable
- unauthorized
- maintenance

## Security model
- OpenClaw should receive scoped tokens only
- tokens should be stored in HermesClaw secret storage
- tenant/workspace context must be passed in each request
- browser/runtime actions must be checked by policy before dispatch
- artifacts returned from OpenClaw must be tagged with tenant and workflow context

## Approval model
Before HermesClaw sends OpenClaw an action, it must decide whether approval is required.

Typical approval-required actions:
- sending external messages
- posting content
- changing account settings
- entering sensitive forms
- financial actions
- regulated workflow actions

## Artifact model
OpenClaw should return artifacts like:
- screenshot
- DOM snapshot
- extracted text
- log excerpt
- session metadata

HermesClaw stores those in its artifact store and links them to:
- task
- step
- company
- workspace
- agent
- runtime session

## Recommended deployment pattern

### Option A: local desktop-linked OpenClaw runtime
Good for:
- founder-controlled browser sessions
- manual login flows
- supervised local work

### Option B: managed workstation runtime
Good for:
- operator desks
- internal execution pods
- company-specific execution nodes

### Option C: hybrid
Best long term:
- local runtime for sensitive browser actions
- cloud runtimes for API/build/deploy actions

## Recommended implementation order
1. Build `Execution Runtime Broker`
2. Build `OpenClaw Adapter`
3. Add health checks
4. Add session linking
5. Add normalized error model
6. Add artifact ingestion
7. Add policy and approval gating
8. Add fallback runtime selection

## Key design rule
HermesClaw should **use OpenClaw**, but never become dependent on only OpenClaw.

That keeps HermesClaw larger than a single runtime product and lets it grow into the full company operating system you want.
