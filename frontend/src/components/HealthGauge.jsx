import React from 'react'

export default function HealthGauge() {
  return (
    <div className="health-gauge">
      <h3>Health Gauge</h3>
      <div className="gauge-display">
        <svg width="200" height="120" viewBox="0 0 200 120">
          <path d="M 20 100 A 80 80 0 0 1 180 100" fill="none" stroke="#ddd" strokeWidth="20"/>
          <path d="M 20 100 A 80 80 0 0 1 100 100" fill="none" stroke="#4CAF50" strokeWidth="20"/>
          <text x="100" y="110" textAnchor="middle" fontSize="20">--</text>
        </svg>
      </div>
    </div>
  )
}
