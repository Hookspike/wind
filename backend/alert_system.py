import os
from dotenv import load_dotenv

load_dotenv()

class AlertSystem:
    def __init__(self, wechat_service):
        self.wechat_service = wechat_service
        self.warning_threshold = float(os.getenv('WARNING_THRESHOLD', 0.5))
        self.danger_threshold = float(os.getenv('DANGER_THRESHOLD', 1.0))
        self.critical_threshold = float(os.getenv('CRITICAL_THRESHOLD', 2.0))
        self.last_alert_time = None
        self.alert_cooldown = 300  # 5 minutes cooldown between alerts
    
    def get_thresholds(self):
        """Get current alert thresholds"""
        return {
            'warning': self.warning_threshold,
            'danger': self.danger_threshold,
            'critical': self.critical_threshold
        }
    
    def update_thresholds(self, thresholds):
        """Update alert thresholds"""
        if 'warning' in thresholds:
            self.warning_threshold = float(thresholds['warning'])
        if 'danger' in thresholds:
            self.danger_threshold = float(thresholds['danger'])
        if 'critical' in thresholds:
            self.critical_threshold = float(thresholds['critical'])
    
    def check_alert(self, radiation_value):
        """Check if radiation level triggers an alert"""
        from datetime import datetime, timedelta
        
        # Check cooldown
        if self.last_alert_time:
            if datetime.now() - self.last_alert_time < timedelta(seconds=self.alert_cooldown):
                return None
        
        alert_status = None
        
        if radiation_value >= self.critical_threshold:
            alert_status = {
                'level': 'critical',
                'value': radiation_value,
                'threshold': self.critical_threshold,
                'message': f'Critical radiation level detected: {radiation_value} μSv/h',
                'timestamp': datetime.now().isoformat()
            }
            self._send_wechat_alert(alert_status)
            
        elif radiation_value >= self.danger_threshold:
            alert_status = {
                'level': 'danger',
                'value': radiation_value,
                'threshold': self.danger_threshold,
                'message': f'Dangerous radiation level detected: {radiation_value} μSv/h',
                'timestamp': datetime.now().isoformat()
            }
            self._send_wechat_alert(alert_status)
            
        elif radiation_value >= self.warning_threshold:
            alert_status = {
                'level': 'warning',
                'value': radiation_value,
                'threshold': self.warning_threshold,
                'message': f'Warning: Elevated radiation level: {radiation_value} μSv/h',
                'timestamp': datetime.now().isoformat()
            }
            self._send_wechat_alert(alert_status)
        
        if alert_status:
            self.last_alert_time = datetime.now()
        
        return alert_status
    
    def _send_wechat_alert(self, alert_status):
        """Send WeChat notification for alert"""
        if not self.wechat_service.is_configured():
            return
        
        level_titles = {
            'warning': '⚠️ 辐射预警',
            'danger': '🚨 辐射危险警报',
            'critical': '☢️ 辐射严重警报'
        }
        
        level_statuses = {
            'warning': '警告',
            'danger': '危险',
            'critical': '严重'
        }
        
        title = level_titles.get(alert_status['level'], '辐射警报')
        status = level_statuses.get(alert_status['level'], '警报')
        content = alert_status['message']
        radiation_level = f"{alert_status['value']} μSv/h"
        
        self.wechat_service.broadcast_alert(title, content, radiation_level, status)
