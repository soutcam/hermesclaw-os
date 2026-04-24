export function buildAppShell({ appName, platformLabel, activeRoute, navigation, manifest, hero, sections }) {
  const services = (manifest?.services || []).map((service) => ({
    ...service,
    tone: service.status === 'healthy' ? 'stable' : service.status === 'degraded' ? 'watch' : 'risk',
    meta: `${service.kind} · ${service.latencyMs ?? 0} ms`,
  }));

  const statusSummary = services.reduce((acc, service) => {
    acc[service.status] = (acc[service.status] || 0) + 1;
    return acc;
  }, {});

  return {
    appName,
    platformLabel,
    activeRoute,
    navigation: navigation.map((item) => ({ ...item, active: item.id === activeRoute })),
    hero,
    sections,
    services,
    statusSummary,
  };
}
