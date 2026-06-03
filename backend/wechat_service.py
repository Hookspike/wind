import requests
import json
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

class WeChatService:
    def __init__(self):
        self.app_id = os.getenv('WECHAT_APP_ID')
        self.app_secret = os.getenv('WECHAT_APP_SECRET')
        self.template_id = os.getenv('WECHAT_TEMPLATE_ID')
        self.access_token = None
        self.token_expires = None
        self.users_file = 'wechat_users.json'
        self._load_users()
    
    def is_configured(self):
        """Check if WeChat credentials are configured"""
        return bool(self.app_id and self.app_secret)
    
    def _load_users(self):
        """Load subscribed users from file"""
        try:
            with open(self.users_file, 'r') as f:
                self.users = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            self.users = []
    
    def _save_users(self):
        """Save subscribed users to file"""
        with open(self.users_file, 'w') as f:
            json.dump(self.users, f)
    
    def add_user(self, openid):
        """Add a user to receive alerts"""
        if openid not in self.users:
            self.users.append(openid)
            self._save_users()
            return True
        return False
    
    def remove_user(self, openid):
        """Remove a user from alerts"""
        if openid in self.users:
            self.users.remove(openid)
            self._save_users()
            return True
        return False
    
    def get_access_token(self):
        """Get WeChat access token"""
        if not self.is_configured():
            return None
        
        # Check if token is still valid
        if self.access_token and self.token_expires:
            if datetime.now() < self.token_expires:
                return self.access_token
        
        # Request new token
        url = f'https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid={self.app_id}&secret={self.app_secret}'
        try:
            response = requests.get(url, timeout=10)
            data = response.json()
            
            if 'access_token' in data:
                self.access_token = data['access_token']
                # Token expires in 7200 seconds, set expiry 100 seconds earlier
                self.token_expires = datetime.fromtimestamp(datetime.now().timestamp() + 7100)
                return self.access_token
            else:
                print(f"Error getting access token: {data}")
                return None
        except Exception as e:
            print(f"Exception getting access token: {e}")
            return None
    
    def send_alert(self, openid, title, content, radiation_level, status):
        """Send template message to WeChat user"""
        if not self.is_configured():
            return {'status': 'error', 'message': 'WeChat not configured'}
        
        access_token = self.get_access_token()
        if not access_token:
            return {'status': 'error', 'message': 'Failed to get access token'}
        
        url = f'https://api.weixin.qq.com/cgi-bin/message/template/send?access_token={access_token}'
        
        data = {
            'touser': openid,
            'template_id': self.template_id,
            'data': {
                'first': {'value': title},
                'keyword1': {'value': radiation_level},
                'keyword2': {'value': status},
                'keyword3': {'value': datetime.now().strftime('%Y-%m-%d %H:%M:%S')},
                'remark': {'value': content}
            }
        }
        
        try:
            response = requests.post(url, json=data, timeout=10)
            result = response.json()
            
            if result.get('errcode') == 0:
                return {'status': 'success', 'message': 'Message sent'}
            else:
                return {'status': 'error', 'message': result.get('errmsg', 'Unknown error')}
        except Exception as e:
            return {'status': 'error', 'message': str(e)}
    
    def broadcast_alert(self, title, content, radiation_level, status):
        """Send alert to all subscribed users"""
        results = []
        for openid in self.users:
            result = self.send_alert(openid, title, content, radiation_level, status)
            results.append({'openid': openid, 'result': result})
        return results
