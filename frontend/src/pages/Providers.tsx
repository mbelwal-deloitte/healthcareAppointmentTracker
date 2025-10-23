import { useEffect, useState } from 'react';
import api from '../api';

type Provider = { id: number; user_id: number; specialty?: string; bio?: string };

export default function Providers() {
  const [providers, setProviders] = useState<Provider[]>([]);

  useEffect(() => {
    api.get('/providers').then(({ data }) => setProviders(data));
  }, []);

  return (
    <div>
      <h2>Providers</h2>
      <ul>
        {providers.map(p => (
          <li key={p.id}>{p.id} – {p.specialty || 'General'} <a href={`/availability/${p.id}`}>availability</a> <a href={`/book/${p.id}`}>book</a></li>
        ))}
      </ul>
    </div>
  );
}
