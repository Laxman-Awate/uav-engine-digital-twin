import React from 'react'

export default function MissionRisk() {
  return (
    <div className="mission-risk">
      <h2>Mission Risk Assessment</h2>
      <div className="risk-display">
        <div className="risk-level">
          <h3>Overall Risk: Unknown</h3>
          <p className="risk-indicator">--%</p>
        </div>
        <div className="risk-factors">
          <h4>Risk Factors:</h4>
          <ul>
            <li>Health Risk: Unknown</li>
            <li>RUL Risk: Unknown</li>
            <li>Fault Risk: Unknown</li>
          </ul>
        </div>
      </div>
    </div>
  )
}
