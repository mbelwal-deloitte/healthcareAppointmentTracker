import { useParams } from 'react-router-dom';
import { useState } from 'react';
import api from '../api';

export default function Book() {
  const { providerId } = useParams();
  const [startAt, setStartAt] = useState('');
  const [endAt, setEndAt] = useState('');
  const [message, setMessage] = useState('');

  const onSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setMessage('');
    try {
      const { data } = await api.post('/appointments', {
        provider_id: Number(providerId),
        start_at: new Date(startAt).toISOString(),
        end_at: new Date(endAt).toISOString(),
      });
      setMessage(`Booked appointment ${data.id}`);
    } catch (err: any) {
      setMessage(err?.response?.data?.detail || 'Failed to book');
    }
  };

  return (
    <div>
      <h2>Book with provider {providerId}</h2>
      <form onSubmit={onSubmit}>
        <input type="datetime-local" value={startAt} onChange={(e) => setStartAt(e.target.value)} />
        <input type="datetime-local" value={endAt} onChange={(e) => setEndAt(e.target.value)} />
        <button type="submit">Book</button>
      </form>
      <p>{message}</p>
    </div>
  );
}
