import { useEffect, useState } from 'react'

const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000/api/v1'

export function App() {
  const [status, setStatus] = useState('Loading...')

  useEffect(() => {
    fetch(`${API_BASE}/providers/`)
      .then((r) => r.json())
      .then(() => setStatus('Frontend is up. Connect auth to view data.'))
      .catch(() => setStatus('Waiting for API...'))
  }, [])

  return (
    <div style={{ fontFamily: 'sans-serif', padding: 24 }}>
      <h1>Healthcare Appointment Tracker</h1>
      <p>{status}</p>
    </div>
  )
}
