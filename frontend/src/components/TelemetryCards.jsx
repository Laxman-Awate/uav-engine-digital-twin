import React from 'react'

export default function TelemetryCards() {
  return (
    <div className="telemetry-cards">
      <h2>Telemetry Data</h2>
      <div className="card-container">
        <div className="card">
          <h3>RPM</h3>
          <p className="value">-</p>
        </div>
        <div className="card">
          <h3>Temperature</h3>
          <p className="value">-</p>
        </div>
        <div className="card">
          <h3>Oil Pressure</h3>
          <p className="value">-</p>
        </div>
        <div className="card">
          <h3>Fuel Flow</h3>
          <p className="value">-</p>
        </div>
      </div>
    </div>
  )
}
