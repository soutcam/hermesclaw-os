import test from 'node:test';
import assert from 'node:assert/strict';
import { buildAppShell } from './shell.js';

test('buildAppShell marks active nav and decorates services', () => {
  const shell = buildAppShell({
    appName: 'SystemVerse',
    platformLabel: 'web',
    activeRoute: 'overview',
    navigation: [{ id: 'overview', label: 'Overview' }, { id: 'agents', label: 'Agents' }],
    manifest: { services: [{ name: 'api-gateway', kind: 'control-plane', status: 'healthy', latencyMs: 18 }] },
    hero: { title: 'SystemVerse', subtitle: 'Mission control' },
    sections: []
  });

  assert.equal(shell.navigation[0].active, true);
  assert.equal(shell.navigation[1].active, false);
  assert.equal(shell.services[0].tone, 'stable');
  assert.equal(shell.statusSummary.healthy, 1);
});
