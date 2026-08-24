import axios from 'axios'

const API_BASE_URL = '/api'

export const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  }
})

export const telemetryAPI = {
  getCurrent: () => api.get('/telemetry/current'),
  getHistory: (minutes = 60) => api.get(`/telemetry/history?minutes=${minutes}`),
  recordTelemetry: (data) => api.post('/telemetry/record', data),
  getStats: (minutes = 60) => api.get(`/telemetry/stats?minutes=${minutes}`)
}

export const diagnosticsAPI = {
  getHealthStatus: () => api.get('/diagnostics/health-status'),
  getFaults: () => api.get('/diagnostics/faults'),
  getRUL: () => api.get('/diagnostics/rul'),
  runDiagnostic: () => api.post('/diagnostics/run-diagnostic')
}

export const simulationAPI = {
  startSimulation: (scenario) => api.post('/simulation/start', scenario),
  getStatus: () => api.get('/simulation/status'),
  stopSimulation: () => api.post('/simulation/stop'),
  injectFault: (faultType, severity) => api.post(`/simulation/inject-fault?fault_type=${faultType}&severity=${severity}`)
}

export const replayAPI = {
  listMissions: () => api.get('/replay/missions'),
  startReplay: (missionId, speed = 1.0) => api.post(`/replay/start/${missionId}?speed=${speed}`),
  getStatus: () => api.get('/replay/status'),
  pause: () => api.post('/replay/pause'),
  resume: () => api.post('/replay/resume')
}
