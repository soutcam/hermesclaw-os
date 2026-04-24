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

export const desktopShell = buildAppShell({
  appName: 'SystemVerse',
  platformLabel: 'desktop',
  activeRoute: 'mission-control',
  navigation: [
    { id: 'mission-control', label: 'Mission Control' },
    { id: 'tasks', label: 'Tasks' },
    { id: 'approvals', label: 'Approvals' },
    { id: 'runtimes', label: 'Runtimes' },
  ],
  manifest,
  hero: {
    title: 'SystemVerse Desktop',
    subtitle: 'Local command surface for operators, founders, and supervised runtime workflows.',
  },
  sections: [
    { title: 'Focus', items: ['Watch orchestrator health', 'Review pending approvals', 'Prep OpenClaw adapter'] },
    { title: 'Runtime posture', items: ['Built-in browser runtime active', 'OpenClaw adapter planned', 'Artifacts/audit trail ready'] },
  ],
});
