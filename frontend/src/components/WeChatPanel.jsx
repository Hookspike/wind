import { useState } from 'react'
import { X, Send, Trash2, Plus, MessageSquare } from 'lucide-react'

function WeChatPanel({ onClose }) {
  const [openid, setOpenid] = useState('')
  const [message, setMessage] = useState('')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)

  const handleBind = async () => {
    if (!openid) return
    
    setLoading(true)
    try {
      const response = await fetch('/api/wechat/bind', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ openid })
      })
      const data = await response.json()
      setResult(data)
      setOpenid('')
    } catch (error) {
      setResult({ status: 'error', message: '绑定失败' })
    }
    setLoading(false)
  }

  const handleUnbind = async () => {
    if (!openid) return
    
    setLoading(true)
    try {
      const response = await fetch('/api/wechat/unbind', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ openid })
      })
      const data = await response.json()
      setResult(data)
      setOpenid('')
    } catch (error) {
      setResult({ status: 'error', message: '解绑失败' })
    }
    setLoading(false)
  }

  const handleTest = async () => {
    if (!openid) return
    
    setLoading(true)
    try {
      const response = await fetch('/api/wechat/test', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ openid })
      })
      const data = await response.json()
      setResult(data)
    } catch (error) {
      setResult({ status: 'error', message: '发送失败' })
    }
    setLoading(false)
  }

  return (
    <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50">
      <div className="bg-gray-800 rounded-lg shadow-xl w-full max-w-md mx-4 border border-gray-700">
        <div className="flex items-center justify-between p-4 border-b border-gray-700">
          <h2 className="text-xl font-semibold">微信推送设置</h2>
          <button
            onClick={onClose}
            className="text-gray-400 hover:text-white transition-colors"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        <div className="p-4 space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-300 mb-2">
              微信 OpenID
            </label>
            <input
              type="text"
              value={openid}
              onChange={(e) => setOpenid(e.target.value)}
              placeholder="输入微信 OpenID"
              className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-primary-500"
            />
            <p className="text-xs text-gray-400 mt-1">
              通过微信公众号获取用户的 OpenID
            </p>
          </div>

          <div className="flex gap-2">
            <button
              onClick={handleBind}
              disabled={loading || !openid}
              className="flex-1 px-4 py-2 bg-success-600 hover:bg-success-700 disabled:bg-gray-600 text-white rounded-lg transition-colors flex items-center justify-center gap-2"
            >
              <Plus className="w-4 h-4" />
              绑定
            </button>
            <button
              onClick={handleUnbind}
              disabled={loading || !openid}
              className="flex-1 px-4 py-2 bg-danger-600 hover:bg-danger-700 disabled:bg-gray-600 text-white rounded-lg transition-colors flex items-center justify-center gap-2"
            >
              <Trash2 className="w-4 h-4" />
              解绑
            </button>
          </div>

          <button
            onClick={handleTest}
            disabled={loading || !openid}
            className="w-full px-4 py-2 bg-primary-600 hover:bg-primary-700 disabled:bg-gray-600 text-white rounded-lg transition-colors flex items-center justify-center gap-2"
          >
            <Send className="w-4 h-4" />
            发送测试消息
          </button>

          {result && (
            <div className={`p-3 rounded-lg ${
              result.status === 'success' ? 'bg-success-900/30 border border-success-500' :
              'bg-danger-900/30 border border-danger-500'
            }`}>
              <p className="text-sm">
                {result.status === 'success' ? '✓ ' : '✗ '}
                {result.message}
              </p>
            </div>
          )}

          <div className="bg-gray-700/50 rounded-lg p-3">
            <h3 className="text-sm font-medium text-gray-300 mb-2">配置说明</h3>
            <ul className="text-xs text-gray-400 space-y-1">
              <li>1. 在 .env 文件中配置微信 AppID 和 AppSecret</li>
              <li>2. 在微信公众平台配置模板消息</li>
              <li>3. 获取用户的 OpenID 进行绑定</li>
              <li>4. 绑定后将自动接收警报推送</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  )
}

export default WeChatPanel
