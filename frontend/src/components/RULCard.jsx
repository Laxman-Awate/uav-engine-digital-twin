import React from 'react'

export default function RULCard() {
  return (
    <div className="rul-card">
      <h2>Remaining Useful Life</h2>
      <div className="rul-display">
        <p className="rul-value">-- Hours</p>
        <p className="rul-confidence">Confidence: --%</p>
        <p className="rul-status">Status: Unknown</p>
      </div>
    </div>
  )
}
