import { Activity, MapPin, Clock } from 'lucide-react'

function RadiationCard({ reading, status, thresholds }) {
  const getStatusColor = (level) => {
    switch (level) {
      case 'critical': return 'danger'
      case 'danger': return 'danger'
      case 'warning': return 'warning'
      default: return 'success'
    }
  }

  const color = getStatusColor(status.level)
  const percentage = Math.min((reading.value / thresholds.critical) * 100, 100)

  return (
    <div className="card">
      <div className="flex items-center justify-between mb-4">
        <h2 className="text-xl font-semibold flex items-center gap-2">
          <Activity className="w-5 h-5 text-primary-500" />
          当前辐射水平
        </h2>
        <span className={`px-3 py-1 rounded-full text-sm font-medium bg-${color}-500/20 text-${color}-400`}>
          {status.level === 'normal' ? '正常' : status.level === 'warning' ? '警告' : status.level === 'danger' ? '危险' : '严重'}
        </span>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {/* Main Value */}
        <div className="md:col-span-2">
          <div className="flex items-baseline gap-2 mb-2">
            <span className="text-5xl font-bold text-white">{reading.value}</span>
            <span className="text-xl text-gray-400">{reading.unit}</span>
          </div>
          
          {/* Progress Bar */}
          <div className="w-full bg-gray-700 rounded-full h-3 mb-4">
            <div
              className={`h-3 rounded-full transition-all duration-500 ${
                status.level === 'critical' ? 'bg-danger-500' :
                status.level === 'danger' ? 'bg-danger-500' :
                status.level === 'warning' ? 'bg-warning-500' :
                'bg-success-500'
              }`}
              style={{ width: `${percentage}%` }}
            />
          </div>

          {/* Threshold Indicators */}
          <div className="flex gap-4 text-sm">
            <div className="flex items-center gap-1">
              <div className="w-3 h-3 rounded-full bg-success-500" />
              <span className="text-gray-400">正常: &lt;{thresholds.warning}</span>
            </div>
            <div className="flex items-center gap-1">
              <div className="w-3 h-3 rounded-full bg-warning-500" />
              <span className="text-gray-400">警告: {thresholds.warning}-{thresholds.danger}</span>
            </div>
            <div className="flex items-center gap-1">
              <div className="w-3 h-3 rounded-full bg-danger-500" />
              <span className="text-gray-400">危险: &gt;{thresholds.danger}</span>
            </div>
          </div>
        </div>

        {/* Info */}
        <div className="space-y-3">
          <div className="flex items-center gap-2 text-gray-400">
            <MapPin className="w-4 h-4" />
            <span>{reading.location}</span>
          </div>
          <div className="flex items-center gap-2 text-gray-400">
            <Clock className="w-4 h-4" />
            <span>{new Date(reading.timestamp).toLocaleString('zh-CN')}</span>
          </div>
        </div>
      </div>
    </div>
  )
}

export default RadiationCard
