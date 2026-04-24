const services = [
  { name: 'api-gateway', status: 'healthy' },
  { name: 'identity', status: 'healthy' },
  { name: 'orchestrator', status: 'healthy' },
  { name: 'approvals', status: 'healthy' },
];

export default function Dashboard(){
  return (
    <div>
      <h2>HermesClaw Desktop Dashboard</h2>
      <ul>
        {services.map((service) => (
          <li key={service.name}>{service.name}: {service.status}</li>
        ))}
      </ul>
    </div>
  );
}
