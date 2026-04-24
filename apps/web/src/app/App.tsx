import { webShell } from './shellData';

export default function App() {
  return (
    <div style={{ fontFamily: 'Arial, sans-serif', padding: 24 }}>
      <h1>{webShell.hero.title}</h1>
      <p>{webShell.hero.subtitle}</p>

      <h2>Navigation</h2>
      <ul>
        {webShell.navigation.map((item) => (
          <li key={item.id}>
            {item.active ? '●' : '○'} {item.label}
          </li>
        ))}
      </ul>

      <h2>Service Status</h2>
      <ul>
        {webShell.services.map((service) => (
          <li key={service.id}>
            {service.name}: {service.status} — {service.summary}
          </li>
        ))}
      </ul>

      {webShell.sections.map((section) => (
        <div key={section.title}>
          <h3>{section.title}</h3>
          <ul>
            {section.items.map((item) => <li key={item}>{item}</li>)}
          </ul>
        </div>
      ))}
    </div>
  );
}
