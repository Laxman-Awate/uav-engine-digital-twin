import React from 'react'
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom'
import Dashboard from './pages/Dashboard'
import Diagnostics from './pages/Diagnostics'
import MissionSimulation from './pages/MissionSimulation'
import MissionReplay from './pages/MissionReplay'
import './App.css'

function App() {
  return (
    <BrowserRouter>
      <div className="app">
        <nav className="navbar">
          <div className="navbar-brand">
            <h1>UAV Engine Digital Twin</h1>
          </div>
          <ul className="navbar-menu">
            <li><Link to="/">Dashboard</Link></li>
            <li><Link to="/diagnostics">Diagnostics</Link></li>
            <li><Link to="/simulation">Simulation</Link></li>
            <li><Link to="/replay">Replay</Link></li>
          </ul>
        </nav>

        <main className="main-content">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/diagnostics" element={<Diagnostics />} />
            <Route path="/simulation" element={<MissionSimulation />} />
            <Route path="/replay" element={<MissionReplay />} />
          </Routes>
        </main>

        <footer className="footer">
          <p>&copy; 2024 UAV Engine Digital Twin System</p>
        </footer>
      </div>
    </BrowserRouter>
  )
}

export default App
