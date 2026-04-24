export function normalizeServiceStatusManifest(payload = {}) {
  const services = Array.isArray(payload.services) ? payload.services.map((service) => ({
    id: service.id,
    name: service.name,
    kind: service.kind,
    status: service.status,
    healthcheckPath: service.healthcheck_path ?? service.healthcheckPath,
    summary: service.summary,
    latencyMs: service.latency_ms ?? service.latencyMs ?? 0,
    updatedAt: service.updated_at ?? service.updatedAt ?? null,
  })) : [];

  return {
    serviceCount: payload.service_count ?? payload.serviceCount ?? services.length,
    environment: payload.environment ?? 'local',
    generatedAt: payload.generated_at ?? payload.generatedAt ?? null,
    shell: {
      webDefaultRoute: payload.shell?.web_default_route ?? payload.shell?.webDefaultRoute ?? 'overview',
      desktopDefaultRoute: payload.shell?.desktop_default_route ?? payload.shell?.desktopDefaultRoute ?? 'mission-control',
    },
    services,
  };
}

export function summarizeServiceStatusManifest(manifest) {
  const summary = { healthy: 0, degraded: 0, unavailable: 0, averageLatencyMs: 0 };
  if (!manifest?.services?.length) return summary;
  let latencyTotal = 0;
  for (const service of manifest.services) {
    if (service.status === 'healthy') summary.healthy += 1;
    if (service.status === 'degraded') summary.degraded += 1;
    if (service.status === 'unavailable') summary.unavailable += 1;
    latencyTotal += service.latencyMs || 0;
  }
  summary.averageLatencyMs = Math.round(latencyTotal / manifest.services.length);
  return summary;
}
