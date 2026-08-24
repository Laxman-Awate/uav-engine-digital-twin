import React, { useState } from 'react'
import { replayAPI } from '../services/api'

export default function MissionReplay() {
  const [missions, setMissions] = useState([])
  const [selectedMission, setSelectedMission] = useState(null)
  const [isPlaying, setIsPlaying] = useState(false)

  const handlePlayMission = async (missionId) => {
    try {
      await replayAPI.startReplay(missionId)
      setSelectedMission(missionId)
      setIsPlaying(true)
    } catch (error) {
      console.error('Error starting replay:', error)
    }
  }

  const handlePause = async () => {
    try {
      await replayAPI.pause()
      setIsPlaying(false)
    } catch (error) {
      console.error('Error pausing replay:', error)
    }
  }

  const handleResume = async () => {
    try {
      await replayAPI.resume()
      setIsPlaying(true)
    } catch (error) {
      console.error('Error resuming replay:', error)
    }
  }

  return (
    <div className="mission-replay-page">
      <h1>Mission Replay</h1>
      
      <div className="replay-controls">
        <button 
          onClick={handlePause} 
          disabled={!isPlaying}
          className="btn btn-pause"
        >
          Pause
        </button>
        <button 
          onClick={handleResume} 
          disabled={isPlaying}
          className="btn btn-resume"
        >
          Resume
        </button>
      </div>

      <div className="missions-list">
        <h2>Available Missions</h2>
        {missions.length > 0 ? (
          <ul>
            {missions.map(mission => (
              <li key={mission.id}>
                <span>{mission.mission_name}</span>
                <button onClick={() => handlePlayMission(mission.id)}>Play</button>
              </li>
            ))}
          </ul>
        ) : (
          <p>No missions available</p>
        )}
      </div>

      <div className="replay-status">
        <h2>Replay Status</h2>
        <p>{isPlaying ? 'Playing...' : 'Stopped'}</p>
      </div>
    </div>
  )
}
