import { BrowserRouter, Routes, Route, Link } from 'react-router-dom';
import Login from './pages/Login';
import Register from './pages/Register';
import Providers from './pages/Providers';
import Availability from './pages/Availability';
import Book from './pages/Book';
import MyAppointments from './pages/MyAppointments';
import './App.css';

export default function App() {
  const isAuthed = !!localStorage.getItem('token');
  return (
    <BrowserRouter>
      <nav style={{ display: 'flex', gap: 12 }}>
        <Link to="/">Providers</Link>
        <Link to="/me/appointments">My Appointments</Link>
        {!isAuthed && <Link to="/login">Login</Link>}
        {!isAuthed && <Link to="/register">Register</Link>}
        {isAuthed && <button onClick={() => { localStorage.removeItem('token'); window.location.reload(); }}>Logout</button>}
      </nav>
      <Routes>
        <Route path="/" element={<Providers />} />
        <Route path="/login" element={<Login />} />
        <Route path="/register" element={<Register />} />
        <Route path="/availability/:providerId" element={<Availability />} />
        <Route path="/book/:providerId" element={<Book />} />
        <Route path="/me/appointments" element={<MyAppointments />} />
      </Routes>
    </BrowserRouter>
  );
}
