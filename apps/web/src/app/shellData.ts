import { normalizeServiceStatusManifest } from '../../../../packages/sdk/src/status.js';
import { buildAppShell } from '../../../../packages/ui/src/shell.js';

const manifest = normalizeServiceStatusManifest({
  service_count: 4,
  environment: 'local',
  generated_at: new Date().toISOString(),
  shell: { web_default_route: 'overview', desktop_default_route: 'mission-control' },
  services: [
    { id: 'api-gateway', name: 'api-gateway', kind: 'control-plane', status: 'healthy', healthcheck_path: '/health', summary: 'Routing control-plane traffic and status manifests.', latency_ms: 18, updated_at: new Date().toISOString() },
    { id: 'identity', name: 'identity', kind: 'control-plane', status: 'healthy', healthcheck_path: 'http://localhost:8001/health', summary: 'Tenant and workspace metadata are reachable.', latency_ms: 24, updated_at: new Date().toISOString() },
    { id: 'orchestrator', name: 'orchestrator', kind: 'control-plane', status: 'degraded', healthcheck_path: 'http://localhost:8002/health', summary: 'Goal planning is responsive; execution telemetry is delayed.', latency_ms: 43, updated_at: new Date().toISOString() },
    { id: 'approvals', name: 'approvals', kind: 'control-plane', status: 'healthy', healthcheck_path: 'http://localhost:8003/health', summary: 'Human approval inbox is online for queued decisions.', latency_ms: 31, updated_at: new Date().toISOString() },
  ],
});

export const webShell = buildAppShell({
  appName: 'SystemVerse',
  platformLabel: 'web',
  activeRoute: 'overview',
  navigation: [
    { id: 'overview', label: 'Overview' },
    { id: 'tenants', label: 'Tenants' },
    { id: 'policies', label: 'Policies' },
    { id: 'agents', label: 'Agents' },
  ],
  manifest,
  hero: {
    title: 'SystemVerse Control Plane',
    subtitle: 'Executive command center for multi-company operations, agents, approvals, and execution.',
  },
  sections: [
    { title: 'Today', items: ['Review degraded services', 'Prioritize tenant onboarding', 'Check approvals queue'] },
    { title: 'Upcoming', items: ['Enable runtime broker adapter', 'Expand role assignments', 'Wire live API fetch'] },
  ],
});
