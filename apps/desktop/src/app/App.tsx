import { desktopShell } from './shellData';

export default function App() {
  return (
    <div style={{ fontFamily: 'Arial, sans-serif', padding: 24 }}>
      <h1>{desktopShell.hero.title}</h1>
      <p>{desktopShell.hero.subtitle}</p>

      <h2>Navigation</h2>
      <ul>
        {desktopShell.navigation.map((item) => (
          <li key={item.id}>
            {item.active ? '●' : '○'} {item.label}
          </li>
        ))}
      </ul>

      <h2>Service Status</h2>
      <ul>
        {desktopShell.services.map((service) => (
          <li key={service.id}>
            {service.name}: {service.status} — {service.summary}
          </li>
        ))}
      </ul>

      {desktopShell.sections.map((section) => (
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
