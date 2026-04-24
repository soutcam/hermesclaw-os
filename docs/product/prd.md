# HermesClaw OS Product Requirements Document

## 1. Product name
HermesClaw OS

## 2. Product vision
HermesClaw OS is a cross-platform, AI-native company-building operating system that helps founders speak their company goals, turn them into strategies, workflows, software, deployments, introductions, and measurable outcomes, and run multiple companies from one executive control plane.

## 3. Mission
Help one founder or leadership team operate multiple companies with clarity, leverage, governance, and speed by combining reasoning, execution, memory, policy, forecasting, simulation, and relationship intelligence.

## 4. Problem statement
Founders running multiple companies face a fragmented stack:
- notes and voice ideas in one place
- CRM and lead tools in another
- project management elsewhere
- automation tools disconnected from strategy
- investors, mentors, and agencies tracked manually
- software builds and deployments disconnected from business goals
- no unified AI system that can understand, plan, act, govern, and learn across all companies

Existing tools solve only pieces of the problem:
- chat assistants reason but do not run the business
- browser agents execute but lack durable governance
- workflow tools automate but do not think strategically
- CRM tools track relationships but do not deeply advise
- enterprise knowledge tools retrieve context but do not build or deploy

## 5. Product goals
### Primary goals
1. Convert spoken or typed company goals into structured objectives, initiatives, and workflows.
2. Manage multiple companies from one unified executive control plane.
3. Coordinate many specialized agents and agencies with scoped permissions.
4. Support software building, deployment, and operational execution.
5. Match the founder with the right mentors, operators, partners, and investors.
6. Learn from outcomes and improve over time.
7. Run on Windows and macOS first, with a future mobile companion app.

### Secondary goals
1. Provide auditability and compliance controls.
2. Support human approvals for high-risk actions.
3. Offer company-level isolation with cross-company insight.
4. Build a durable platform larger than any one category competitor.

## 6. Non-goals for MVP
1. Full autonomous financial transfers.
2. Fully automated public posting on restricted platforms without human approval.
3. Full mobile parity with desktop.
4. Perfect end-to-end simulation across every business function.
5. Massive marketplace ecosystem at launch.

## 7. Target users
### Primary users
- founder/owner managing multiple companies
- chief of staff or executive operator
- business-unit leader

### Secondary users
- internal teams
- specialized internal agents
- external agencies
- investors/mentors/partners as relationship objects in the system

## 8. User archetypes
### A. Founder-operator
Needs executive visibility, prioritization, delegation, and leverage.

### B. Business-unit lead
Needs company-specific workflows, dashboards, approvals, and task execution.

### C. Builder/operator
Needs product planning, code generation, deployment, and monitoring.

### D. Relationship strategist
Needs investor, mentor, operator, and agency matching with CRM-like tracking.

## 9. Core use cases
1. User speaks a company goal; system turns it into objectives, KPIs, projects, and workflows.
2. User asks the platform to build a software tool; system scaffolds, tests, and deploys it with approvals.
3. User wants lead-gen and follow-up agents across companies with separate policies.
4. User wants to compare company performance from one dashboard.
5. User wants investor/mentor suggestions for a healthcare or insurance initiative.
6. User wants agents and agencies assigned to specialized functions with limited permissions.
7. User wants alerts, approvals, and summaries on desktop and later on mobile.

## 10. Product pillars
1. Voice-to-goal intelligence
2. Multi-company operating system
3. Multi-agent and multi-agency orchestration
4. Governed execution
5. Build-and-deploy automation
6. Executive decision intelligence
7. Relationship intelligence
8. Outcome learning flywheel

## 11. Functional requirements

### 11.1 Identity, accounts, and tenants
The system must:
- support a holding/group owner account
- support multiple company tenants
- support workspace separation by function
- support roles for humans, agents, and agencies
- support scoped access by company, workspace, and action type

### 11.2 Goal intake
The system must:
- accept voice and text goals
- transcribe voice to text
- parse goals into structured plans
- extract objectives, KPIs, dependencies, and timelines
- store goal history and revisions

### 11.3 Task and workflow orchestration
The system must:
- convert goals into initiatives, tasks, and workflows
- schedule and track steps
- route steps to agents, humans, or agencies
- support retries, waits, branching, and escalation
- maintain event logs and state transitions

### 11.4 Agent orchestration
The system must:
- support specialized agents with roles
- support delegation trees
- support bounded permissions and budgets
- support agent scorecards
- support human-in-the-loop approvals

### 11.5 Agency orchestration
The system must:
- represent agencies as external principals
- restrict access to approved workspaces and tools
- track agency deliverables, SLAs, and performance
- isolate company data from unauthorized agencies

### 11.6 Execution layer
The system must support:
- browser automation
- HTTP/API actions
- file operations
- messaging and calendar actions
- CRM and spreadsheet actions
- code and repository actions
- build and deployment actions

### 11.7 Policy and approvals
The system must:
- evaluate policies on sensitive actions
- require approvals for configurable high-risk actions
- log who approved what and why
- support spend limits and action thresholds
- support kill switches and emergency halts

### 11.8 Memory and knowledge graph
The system must:
- maintain company, workspace, and session memory
- represent important entities and relationships in a knowledge graph
- support permission-aware retrieval
- track provenance and source references

### 11.9 Forecasting and simulation
The system should:
- forecast leads, revenue, capacity, and risks
- support basic what-if scenarios
- compare forecast vs plan
- show confidence ranges where possible

### 11.10 Build and deploy
The system must:
- scaffold repos and services
- integrate with Git hosting
- manage environment variables and deployment configs
- deploy to selected cloud providers
- monitor deployment health
- support rollback with approvals

### 11.11 Relationship intelligence
The system must:
- store profiles for mentors, investors, operators, partners, and agencies
- rank matches to goals and companies
- explain the match rationale
- generate outreach drafts and next-step suggestions
- track outreach and relationship status

### 11.12 Executive dashboard
The system must:
- show portfolio-wide KPIs
- drill down by company, workspace, workflow, and agent
- surface risks, bottlenecks, and priorities
- show approvals pending
- show forecasts and experiment outcomes

### 11.13 Desktop application
The system must:
- run as a downloadable app on Windows and macOS
- support secure local authentication and token storage
- offer voice capture
- offer dashboard, task, and approval views
- support hybrid local/cloud execution models

### 11.14 Mobile companion application
The future mobile app should:
- show alerts and KPI summaries
- support approvals and denials
- allow voice note goal capture
- allow quick review of investor/mentor suggestions

## 12. Non-functional requirements
### Security
- encrypted secrets storage
- audit logs
- least-privilege access
- secure session handling
- policy enforcement before execution

### Reliability
- idempotent workflow steps where possible
- retry handling
- queue durability
- service health visibility
- failure alerts

### Performance
- sub-second dashboard load for recent summaries where possible
- task creation within seconds
- background execution for long-running jobs

### Scalability
- support multiple companies, workspaces, and many concurrent agents
- support modular service growth

### Observability
- trace IDs for workflows
- step-level logs
- cost tracking
- success/failure metrics
- policy decision logs

### Cross-platform
- Windows and macOS desktop builds from same codebase
- future mobile support from shared product model

## 13. MVP scope
### Included in MVP
- desktop shell
- web admin console
- multi-company tenants
- goals to tasks pipeline
- approval engine
- browser and API execution alpha
- memory service
- basic knowledge graph entities
- build/deploy alpha
- executive dashboard alpha
- mentor/investor matching alpha

### Excluded from MVP
- full autonomous investing decisions
- advanced digital twin across all domains
- full marketplace of external experts
- fully featured mobile app

## 14. Success metrics
### Product metrics
- number of active companies onboarded
- number of active workflows
- number of approved vs denied actions
- average time from goal to first execution
- average time from idea to deployed prototype

### Business metrics
- lead conversion improvements
- time saved per company
- deployment frequency
- revenue influenced by workflows
- successful investor/mentor introductions

### Quality metrics
- workflow success rate
- human override rate
- failed action rate
- policy violation rate
- forecast accuracy over time

## 15. Risks
1. Over-building before proving core value.
2. Weak governance causing trust failures.
3. Overly broad MVP delaying launch.
4. Cross-company data leakage if isolation is weak.
5. Poor investor/mentor data quality hurting recommendations.
6. Browser automation fragility.

## 16. Mitigations
1. Start desktop-first with focused MVP.
2. Build policy and approval system early.
3. Pilot in one or two companies first.
4. Use strong tenant boundaries from day one.
5. Track provenance and confidence for relationship matching.
6. Keep browser automation isolated and supervised.

## 17. Release phases
### Phase 1
- core control plane
- tenants, goals, tasks, approvals
- desktop alpha

### Phase 2
- execution engines
- memory
- connectors
- build/deploy alpha

### Phase 3
- knowledge graph
- executive dashboards
- relationship intelligence
- forecasts and simulations

## 18. Open questions
1. Which of the 5 companies should be first pilot tenant?
2. Which cloud provider should be first-class for deployment?
3. Which relationship sources will seed investor and mentor data?
4. Which regulated workflows require special compliance review from day one?
5. Should desktop run mostly cloud-backed or support substantial offline/local mode?

## 19. North-star statement
Speak your company goals. HermesClaw OS turns them into plans, teams, systems, deployments, introductions, and measurable business outcomes.
