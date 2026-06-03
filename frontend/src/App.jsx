import { useState, useEffect } from 'react'
import { io } from 'socket.io-client'
import { Activity, AlertTriangle, Shield, Settings } from 'lucide-react'
import RadiationCard from './components/RadiationCard'
import RadiationChart from './components/RadiationChart'
import AlertPanel from './components/AlertPanel'
import SettingsPanel from './components/SettingsPanel'
import WeChatPanel from './components/WeChatPanel'

function App() {
  const [currentReading, setCurrentReading] = useState(null)
  const [history, setHistory] = useState([])
  const [alert, setAlert] = useState(null)
  const [thresholds, setThresholds] = useState({ warning: 0.5, danger: 1.0, critical: 2.0 })
  const [showSettings, setShowSettings] = useState(false)
  const [showWeChat, setShowWeChat] = useState(false)
  const [connected, setConnected] = useState(false)

  useEffect(() => {
    // Initialize socket connection
    const socket = io('http://localhost:5000')
    
    socket.on('connect', () => {
      setConnected(true)
      console.log('Connected to server')
    })
    
    socket.on('disconnect', () => {
      setConnected(false)
      console.log('Disconnected from server')
    })
    
    socket.on('radiation_update', (data) => {
      setCurrentReading(data)
    })
    
    socket.on('alert', (data) => {
      setAlert(data)
    })
    
    // Fetch initial data
    fetchCurrentReading()
    fetchHistory()
    fetchThresholds()
    
    return () => {
      socket.disconnect()
    }
  }, [])

  const fetchCurrentReading = async () => {
    try {
      const response = await fetch('/api/radiation/current')
      const data = await response.json()
      setCurrentReading(data)
    } catch (error) {
      console.error('Error fetching current reading:', error)
    }
  }

  const fetchHistory = async () => {
    try {
      const response = await fetch('/api/radiation/history?hours=24')
      const data = await response.json()
      setHistory(data)
    } catch (error) {
      console.error('Error fetching history:', error)
    }
  }

  const fetchThresholds = async () => {
    try {
      const response = await fetch('/api/alerts/thresholds')
      const data = await response.json()
      setThresholds(data)
    } catch (error) {
      console.error('Error fetching thresholds:', error)
    }
  }

  const updateThresholds = async (newThresholds) => {
    try {
      const response = await fetch('/api/alerts/thresholds', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(newThresholds)
      })
      const data = await response.json()
      setThresholds(data.thresholds)
    } catch (error) {
      console.error('Error updating thresholds:', error)
    }
  }

  const getStatus = (value) => {
    if (value >= thresholds.critical) return { level: 'critical', color: 'danger' }
    if (value >= thresholds.danger) return { level: 'danger', color: 'danger' }
    if (value >= thresholds.warning) return { level: 'warning', color: 'warning' }
    return { level: 'normal', color: 'success' }
  }

  return (
    <div className="min-h-screen bg-gray-900 text-gray-100">
      {/* Header */}
      <header className="bg-gray-800 border-b border-gray-700 px-6 py-4">
        <div className="max-w-7xl mx-auto flex items-center justify-between">
          <div className="flex items-center gap-3">
            <Activity className="w-8 h-8 text-primary-500" />
            <h1 className="text-2xl font-bold">辐射预警系统</h1>
            <span className="text-sm text-gray-400">Radiation Warning System</span>
          </div>
          <div className="flex items-center gap-4">
            <div className={`flex items-center gap-2 ${connected ? 'text-success-500' : 'text-danger-500'}`}>
              <div className={`w-2 h-2 rounded-full ${connected ? 'bg-success-500' : 'bg-danger-500'}`} />
              <span className="text-sm">{connected ? '已连接' : '未连接'}</span>
            </div>
            <button
              onClick={() => setShowWeChat(true)}
              className="btn btn-primary flex items-center gap-2"
            >
              <Shield className="w-4 h-4" />
              微信设置
            </button>
            <button
              onClick={() => setShowSettings(true)}
              className="btn btn-primary flex items-center gap-2"
            >
              <Settings className="w-4 h-4" />
              阈值设置
            </button>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-6 py-8">
        {/* Alert Banner */}
        {alert && (
          <div className={`mb-6 p-4 rounded-lg border-2 ${
            alert.level === 'critical' ? 'bg-danger-900/50 border-danger-500' :
            alert.level === 'danger' ? 'bg-danger-900/30 border-danger-400' :
            'bg-warning-900/30 border-warning-500'
          }`}>
            <div className="flex items-center gap-3">
              <AlertTriangle className={`w-6 h-6 ${
                alert.level === 'critical' ? 'text-danger-500' :
                alert.level === 'danger' ? 'text-danger-400' :
                'text-warning-500'
              }`} />
              <div>
                <p className="font-semibold text-lg">{alert.message}</p>
                <p className="text-sm text-gray-400">时间: {new Date(alert.timestamp).toLocaleString('zh-CN')}</p>
              </div>
            </div>
          </div>
        )}

        {/* Current Reading Card */}
        {currentReading && (
          <RadiationCard
            reading={currentReading}
            status={getStatus(currentReading.value)}
            thresholds={thresholds}
          />
        )}

        {/* Chart */}
        <div className="mt-6">
          <RadiationChart data={history} thresholds={thresholds} />
        </div>

        {/* Recent Alerts */}
        <div className="mt-6">
          <AlertPanel currentAlert={alert} />
        </div>
      </main>

      {/* Settings Modal */}
      {showSettings && (
        <SettingsPanel
          thresholds={thresholds}
          onClose={() => setShowSettings(false)}
          onSave={updateThresholds}
        />
      )}

      {/* WeChat Modal */}
      {showWeChat && (
        <WeChatPanel onClose={() => setShowWeChat(false)} />
      )}
    </div>
  )
}

export default App
