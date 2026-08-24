import React, { useState } from 'react'
import { simulationAPI } from '../services/api'

export default function MissionSimulation() {
  const [isRunning, setIsRunning] = useState(false)
  const [scenario, setScenario] = useState('takeoff')

  const handleStartSimulation = async () => {
    try {
      await simulationAPI.startSimulation({ scenario })
      setIsRunning(true)
    } catch (error) {
      console.error('Error starting simulation:', error)
    }
  }

  const handleStopSimulation = async () => {
    try {
      await simulationAPI.stopSimulation()
      setIsRunning(false)
    } catch (error) {
      console.error('Error stopping simulation:', error)
    }
  }

  return (
    <div className="mission-simulation-page">
      <h1>Mission Simulation</h1>
      
      <div className="simulation-controls">
        <div className="control-group">
          <label>Scenario:</label>
          <select value={scenario} onChange={(e) => setScenario(e.target.value)}>
            <option value="takeoff">Takeoff</option>
            <option value="cruise">Cruise</option>
            <option value="landing">Landing</option>
          </select>
        </div>

        <div className="button-group">
          <button 
            onClick={handleStartSimulation} 
            disabled={isRunning}
            className="btn btn-start"
          >
            Start Simulation
          </button>
          <button 
            onClick={handleStopSimulation} 
            disabled={!isRunning}
            className="btn btn-stop"
          >
            Stop Simulation
          </button>
        </div>
      </div>

      <div className="simulation-status">
        <h2>Simulation Status</h2>
        <p>{isRunning ? 'Running...' : 'Stopped'}</p>
      </div>

      <div className="simulation-data">
        <h2>Real-time Data</h2>
        <p>No data available</p>
      </div>
    </div>
  )
}
