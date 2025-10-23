import { useEffect, useState } from 'react';
import api from '../api';

type Appt = { id: number; start_at: string; end_at: string; status: string; provider_id: number };

export default function MyAppointments() {
  const [items, setItems] = useState<Appt[]>([]);

  const load = () => api.get('/appointments').then(({ data }) => setItems(data));

  useEffect(() => { load(); }, []);

  const cancel = async (id: number) => {
    await api.patch(`/appointments/${id}`, { status: 'cancelled' });
    load();
  };

  return (
    <div>
      <h2>My Appointments</h2>
      <ul>
        {items.map(a => (
          <li key={a.id}>
            {new Date(a.start_at).toLocaleString()} – {new Date(a.end_at).toLocaleString()} ({a.status}) with provider {a.provider_id}
            {a.status === 'scheduled' && <button onClick={() => cancel(a.id)}>Cancel</button>}
          </li>
        ))}
      </ul>
    </div>
  );
}
