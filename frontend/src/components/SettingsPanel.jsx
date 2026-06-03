import { useState } from 'react'
import { X, Save } from 'lucide-react'

function SettingsPanel({ thresholds, onClose, onSave }) {
  const [localThresholds, setLocalThresholds] = useState({
    warning: thresholds.warning,
    danger: thresholds.danger,
    critical: thresholds.critical
  })

  const handleSubmit = (e) => {
    e.preventDefault()
    onSave(localThresholds)
    onClose()
  }

  return (
    <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50">
      <div className="bg-gray-800 rounded-lg shadow-xl w-full max-w-md mx-4 border border-gray-700">
        <div className="flex items-center justify-between p-4 border-b border-gray-700">
          <h2 className="text-xl font-semibold">阈值设置</h2>
          <button
            onClick={onClose}
            className="text-gray-400 hover:text-white transition-colors"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        <form onSubmit={handleSubmit} className="p-4 space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-300 mb-2">
              警告阈值 (μSv/h)
            </label>
            <input
              type="number"
              step="0.1"
              min="0"
              value={localThresholds.warning}
              onChange={(e) => setLocalThresholds({ ...localThresholds, warning: parseFloat(e.target.value) })}
              className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-primary-500"
            />
            <p className="text-xs text-gray-400 mt-1">超过此值将触发警告</p>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-300 mb-2">
              危险阈值 (μSv/h)
            </label>
            <input
              type="number"
              step="0.1"
              min="0"
              value={localThresholds.danger}
              onChange={(e) => setLocalThresholds({ ...localThresholds, danger: parseFloat(e.target.value) })}
              className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-danger-500"
            />
            <p className="text-xs text-gray-400 mt-1">超过此值将触发危险警报</p>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-300 mb-2">
              严重阈值 (μSv/h)
            </label>
            <input
              type="number"
              step="0.1"
              min="0"
              value={localThresholds.critical}
              onChange={(e) => setLocalThresholds({ ...localThresholds, critical: parseFloat(e.target.value) })}
              className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-danger-500"
            />
            <p className="text-xs text-gray-400 mt-1">超过此值将触发严重警报</p>
          </div>

          <div className="flex gap-3 pt-4">
            <button
              type="button"
              onClick={onClose}
              className="flex-1 px-4 py-2 bg-gray-700 hover:bg-gray-600 text-white rounded-lg transition-colors"
            >
              取消
            </button>
            <button
              type="submit"
              className="flex-1 px-4 py-2 bg-primary-600 hover:bg-primary-700 text-white rounded-lg transition-colors flex items-center justify-center gap-2"
            >
              <Save className="w-4 h-4" />
              保存
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}

export default SettingsPanel
