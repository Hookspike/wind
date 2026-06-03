import { AlertTriangle, Bell, CheckCircle } from 'lucide-react'

function AlertPanel({ currentAlert }) {
  return (
    <div className="card">
      <h2 className="text-xl font-semibold mb-4 flex items-center gap-2">
        <Bell className="w-5 h-5 text-primary-500" />
        警报信息
      </h2>

      {currentAlert ? (
        <div className={`p-4 rounded-lg border-2 ${
          currentAlert.level === 'critical' ? 'bg-danger-900/50 border-danger-500' :
          currentAlert.level === 'danger' ? 'bg-danger-900/30 border-danger-400' :
          'bg-warning-900/30 border-warning-500'
        }`}>
          <div className="flex items-start gap-3">
            <AlertTriangle className={`w-6 h-6 mt-1 ${
              currentAlert.level === 'critical' ? 'text-danger-500' :
              currentAlert.level === 'danger' ? 'text-danger-400' :
              'text-warning-500'
            }`} />
            <div className="flex-1">
              <h3 className={`font-semibold text-lg ${
                currentAlert.level === 'critical' ? 'text-danger-400' :
                currentAlert.level === 'danger' ? 'text-danger-300' :
                'text-warning-400'
              }`}>
                {currentAlert.level === 'critical' ? '严重警报' : 
                 currentAlert.level === 'danger' ? '危险警报' : '警告'}
              </h3>
              <p className="text-gray-300 mt-1">{currentAlert.message}</p>
              <div className="mt-3 text-sm text-gray-400">
                <p>检测值: {currentAlert.value} μSv/h</p>
                <p>阈值: {currentAlert.threshold} μSv/h</p>
                <p>时间: {new Date(currentAlert.timestamp).toLocaleString('zh-CN')}</p>
              </div>
            </div>
          </div>
        </div>
      ) : (
        <div className="flex items-center gap-3 text-gray-400">
          <CheckCircle className="w-6 h-6 text-success-500" />
          <p>当前无活跃警报</p>
        </div>
      )}
    </div>
  )
}

export default AlertPanel
