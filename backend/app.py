from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_socketio import SocketIO
from dotenv import load_dotenv
import os
from datetime import datetime
import json

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('FLASK_SECRET_KEY', 'dev-secret-key')
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*")

# Import modules
# Use real sensor if configured, otherwise use simulated
import os
if os.getenv('SENSOR_TYPE', 'simulated') != 'simulated':
    from radiation_sensor_real import RealRadiationSensor as RadiationSensor
else:
    from radiation_sensor import RadiationSensor

from wechat_service import WeChatService
from alert_system import AlertSystem

# Initialize services
sensor = RadiationSensor()
wechat_service = WeChatService()
alert_system = AlertSystem(wechat_service)

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/radiation/current', methods=['GET'])
def get_current_radiation():
    """Get current radiation level"""
    data = sensor.get_current_reading()
    return jsonify(data)

@app.route('/api/radiation/history', methods=['GET'])
def get_radiation_history():
    """Get historical radiation data"""
    hours = request.args.get('hours', 24, type=int)
    data = sensor.get_history(hours)
    return jsonify(data)

@app.route('/api/alerts/thresholds', methods=['GET'])
def get_thresholds():
    """Get current alert thresholds"""
    return jsonify(alert_system.get_thresholds())

@app.route('/api/alerts/thresholds', methods=['POST'])
def update_thresholds():
    """Update alert thresholds"""
    data = request.json
    alert_system.update_thresholds(data)
    return jsonify({'status': 'success', 'thresholds': alert_system.get_thresholds()})

@app.route('/api/wechat/bind', methods=['POST'])
def bind_wechat():
    """Bind WeChat user to receive alerts"""
    data = request.json
    openid = data.get('openid')
    if openid:
        wechat_service.add_user(openid)
        return jsonify({'status': 'success'})
    return jsonify({'status': 'error', 'message': 'openid required'}), 400

@app.route('/api/wechat/unbind', methods=['POST'])
def unbind_wechat():
    """Unbind WeChat user"""
    data = request.json
    openid = data.get('openid')
    if openid:
        wechat_service.remove_user(openid)
        return jsonify({'status': 'success'})
    return jsonify({'status': 'error', 'message': 'openid required'}), 400

@app.route('/api/wechat/test', methods=['POST'])
def test_wechat():
    """Send test notification"""
    data = request.json
    openid = data.get('openid')
    if openid:
        result = wechat_service.send_alert(
            openid,
            '测试通知',
            '这是一条测试消息',
            '0.5 μSv/h',
            '正常'
        )
        return jsonify(result)
    return jsonify({'status': 'error', 'message': 'openid required'}), 400

@socketio.on('connect')
def handle_connect():
    print(f'Client connected: {request.sid}')
    socketio.emit('connected', {'status': 'connected'})

@socketio.on('disconnect')
def handle_disconnect():
    print(f'Client disconnected: {request.sid}')

def broadcast_radiation_update():
    """Broadcast radiation update to all connected clients"""
    data = sensor.get_current_reading()
    socketio.emit('radiation_update', data)
    
    # Check for alerts
    alert_status = alert_system.check_alert(data['value'])
    if alert_status:
        socketio.emit('alert', alert_status)

if __name__ == '__main__':
    # Start background task for radiation monitoring
    from apscheduler.schedulers.background import BackgroundScheduler
    
    scheduler = BackgroundScheduler()
    scheduler.add_job(
        func=broadcast_radiation_update,
        trigger='interval',
        seconds=5,
        id='radiation_monitor'
    )
    scheduler.start()
    
    print('Starting Radiation Warning System...')
    print(f'WeChat Service: {"Enabled" if wechat_service.is_configured() else "Not Configured"}')
    
    socketio.run(app, host=os.getenv('HOST', '0.0.0.0'), port=int(os.getenv('PORT', 5000)), debug=True)
