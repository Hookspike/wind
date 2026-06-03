import random
import sqlite3
from datetime import datetime, timedelta
import json
from threading import Lock

class RadiationSensor:
    def __init__(self, db_path='radiation_data.db'):
        self.db_path = db_path
        self.lock = Lock()
        self._init_database()
        
    def _init_database(self):
        """Initialize SQLite database for storing radiation data"""
        with self.lock:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS radiation_readings (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                    value REAL NOT NULL,
                    unit TEXT DEFAULT 'μSv/h',
                    location TEXT DEFAULT 'Monitor Station 1'
                )
            ''')
            conn.commit()
            conn.close()
    
    def get_current_reading(self):
        """Get current radiation reading (simulated)"""
        # Simulate radiation level with some randomness
        # Base level around 0.1-0.3 μSv/h (normal background)
        base_level = 0.15
        variation = random.uniform(-0.05, 0.15)
        value = max(0, base_level + variation)
        
        # Occasionally spike for testing
        if random.random() < 0.05:
            value += random.uniform(0.3, 0.8)
        
        reading = {
            'value': round(value, 3),
            'unit': 'μSv/h',
            'timestamp': datetime.now().isoformat(),
            'location': 'Monitor Station 1'
        }
        
        # Store in database
        self._store_reading(reading)
        
        return reading
    
    def _store_reading(self, reading):
        """Store reading in database"""
        with self.lock:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO radiation_readings (timestamp, value, unit, location)
                VALUES (?, ?, ?, ?)
            ''', (reading['timestamp'], reading['value'], reading['unit'], reading['location']))
            conn.commit()
            conn.close()
    
    def get_history(self, hours=24):
        """Get historical radiation data for specified hours"""
        with self.lock:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cutoff_time = datetime.now() - timedelta(hours=hours)
            cursor.execute('''
                SELECT timestamp, value, unit, location
                FROM radiation_readings
                WHERE timestamp >= ?
                ORDER BY timestamp DESC
            ''', (cutoff_time.isoformat(),))
            
            rows = cursor.fetchall()
            conn.close()
            
            return [{
                'timestamp': row[0],
                'value': row[1],
                'unit': row[2],
                'location': row[3]
            } for row in rows]
    
    def get_statistics(self, hours=24):
        """Get statistics for radiation readings"""
        history = self.get_history(hours)
        if not history:
            return None
        
        values = [reading['value'] for reading in history]
        return {
            'average': round(sum(values) / len(values), 3),
            'max': round(max(values), 3),
            'min': round(min(values), 3),
            'count': len(values)
        }
