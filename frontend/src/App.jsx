import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import RegistrationPage from './pages/RegistrationPage';
import './index.css';

function App() {
  return (
    <Router>
      <div className="App">
        <Routes>
          <Route path="/register" element={<RegistrationPage />} />
          <Route path="/dashboard" element={<div className="p-8"><h1 className="text-2xl">Dashboard - Coming Soon!</h1></div>} />
          <Route path="/login" element={<div className="p-8"><h1 className="text-2xl">Login - Coming Soon!</h1></div>} />
          <Route path="/" element={<Navigate to="/register" replace />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;