import React, { useEffect, useState } from 'react'
import { telemetryAPI, diagnosticsAPI } from '../services/api'

export default function EngineHealth() {
  const [health, setHealth] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchHealth = async () => {
      try {
        const response = await diagnosticsAPI.getHealthStatus()
        setHealth(response.data)
      } catch (error) {
        console.error('Error fetching health:', error)
      } finally {
        setLoading(false)
      }
    }

    fetchHealth()
    const interval = setInterval(fetchHealth, 5000)
    return () => clearInterval(interval)
  }, [])

  if (loading) return <div>Loading...</div>

  return (
    <div className="health-component">
      <h2>Engine Health</h2>
      {health && (
        <>
          <div className="health-score">
            <h3>Health Score: {health.health_score?.toFixed(1) || 'N/A'}/100</h3>
            <div className="health-bar">
              <div 
                className="health-bar-fill" 
                style={{ width: `${health.health_score || 0}%` }}
              ></div>
            </div>
          </div>
          <p>Status: {health.status}</p>
          <p>Last Update: {new Date(health.timestamp).toLocaleString()}</p>
        </>
      )}
    </div>
  )
}
