import { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import api from '../api';

type Availability = { id: number; provider_id: number; date: string; start_time: string; end_time: string };

export default function AvailabilityPage() {
  const { providerId } = useParams();
  const [items, setItems] = useState<Availability[]>([]);

  useEffect(() => {
    if (!providerId) return;
    api.get(`/availability/${providerId}`).then(({ data }) => setItems(data));
  }, [providerId]);

  return (
    <div>
      <h2>Availability for provider {providerId}</h2>
      <ul>
        {items.map(a => (
          <li key={a.id}>{a.date} {a.start_time}-{a.end_time}</li>
        ))}
      </ul>
    </div>
  );
}
