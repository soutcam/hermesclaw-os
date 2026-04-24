import test from 'node:test';
import assert from 'node:assert/strict';
import { normalizeServiceStatusManifest, summarizeServiceStatusManifest } from './status.js';

test('normalizeServiceStatusManifest converts snake case payload', () => {
  const manifest = normalizeServiceStatusManifest({
    service_count: 1,
    environment: 'local',
    generated_at: '2026-01-01T00:00:00Z',
    shell: { web_default_route: 'overview', desktop_default_route: 'mission-control' },
    services: [{
      id: 'api-gateway',
      name: 'api-gateway',
      kind: 'control-plane',
      status: 'healthy',
      healthcheck_path: '/health',
      summary: 'ok',
      latency_ms: 18,
      updated_at: '2026-01-01T00:00:00Z'
    }]
  });

  assert.equal(manifest.serviceCount, 1);
  assert.equal(manifest.shell.webDefaultRoute, 'overview');
  assert.equal(manifest.services[0].healthcheckPath, '/health');
  assert.equal(manifest.services[0].latencyMs, 18);
});

test('summarizeServiceStatusManifest computes counts and average latency', () => {
  const summary = summarizeServiceStatusManifest({
    services: [
      { status: 'healthy', latencyMs: 20 },
      { status: 'degraded', latencyMs: 40 },
      { status: 'unavailable', latencyMs: 0 }
    ]
  });

  assert.deepEqual(summary, {
    healthy: 1,
    degraded: 1,
    unavailable: 1,
    averageLatencyMs: 20,
  });
});
