import React from 'react'
import EngineHealth from '../components/EngineHealth'
import TelemetryCards from '../components/TelemetryCards'
import TelemetryCharts from '../components/TelemetryCharts'
import FaultAlerts from '../components/FaultAlerts'
import RULCard from '../components/RULCard'
import HealthGauge from '../components/HealthGauge'
import MissionRisk from '../components/MissionRisk'
import MaintenanceAdvisory from '../components/MaintenanceAdvisory'

export default function Dashboard() {
  return (
    <div className="dashboard">
      <h1>UAV Engine Digital Twin Dashboard</h1>
      
      <div className="dashboard-grid">
        <section className="section">
          <EngineHealth />
        </section>
        
        <section className="section">
          <HealthGauge />
        </section>
        
        <section className="section full-width">
          <TelemetryCards />
        </section>
        
        <section className="section full-width">
          <TelemetryCharts />
        </section>
        
        <section className="section">
          <RULCard />
        </section>
        
        <section className="section">
          <FaultAlerts />
        </section>
        
        <section className="section full-width">
          <MissionRisk />
        </section>
        
        <section className="section full-width">
          <MaintenanceAdvisory />
        </section>
      </div>
    </div>
  )
}
