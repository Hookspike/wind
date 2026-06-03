import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, ReferenceLine } from 'recharts'

function RadiationChart({ data, thresholds }) {
  // Reverse data to show chronological order
  const chartData = [...data].reverse().map(item => ({
    ...item,
    time: new Date(item.timestamp).toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
  }))

  return (
    <div className="card">
      <h2 className="text-xl font-semibold mb-4">24小时辐射趋势</h2>
      <div className="w-full h-80">
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={chartData}>
            <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
            <XAxis 
              dataKey="time" 
              stroke="#9CA3AF"
              tick={{ fill: '#9CA3AF' }}
            />
            <YAxis 
              stroke="#9CA3AF"
              tick={{ fill: '#9CA3AF' }}
              label={{ value: 'μSv/h', angle: -90, position: 'insideLeft', fill: '#9CA3AF' }}
            />
            <Tooltip 
              contentStyle={{ backgroundColor: '#1F2937', border: '1px solid #374151', borderRadius: '8px' }}
              itemStyle={{ color: '#E5E7EB' }}
              labelStyle={{ color: '#9CA3AF' }}
            />
            <Legend />
            <ReferenceLine y={thresholds.warning} stroke="#F59E0B" strokeDasharray="3 3" label="警告" />
            <ReferenceLine y={thresholds.danger} stroke="#EF4444" strokeDasharray="3 3" label="危险" />
            <ReferenceLine y={thresholds.critical} stroke="#DC2626" strokeDasharray="3 3" label="严重" />
            <Line 
              type="monotone" 
              dataKey="value" 
              stroke="#0EA5E9" 
              strokeWidth={2}
              dot={{ fill: '#0EA5E9', strokeWidth: 2, r: 3 }}
              activeDot={{ r: 5 }}
              name="辐射水平"
            />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  )
}

export default RadiationChart
