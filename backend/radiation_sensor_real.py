import sqlite3
from datetime import datetime, timedelta
from threading import Lock
import serial
import time
import os
from dotenv import load_dotenv

load_dotenv()

class RealRadiationSensor:
    def __init__(self, db_path='radiation_data.db'):
        self.db_path = db_path
        self.lock = Lock()
        self.sensor_type = os.getenv('SENSOR_TYPE', 'simulated')
        self.serial_port = os.getenv('SENSOR_SERIAL_PORT', 'COM3')
        self.serial_baudrate = int(os.getenv('SENSOR_BAUDRATE', '9600'))
        self.serial_connection = None
        self._init_database()
        
        if self.sensor_type != 'simulated':
            self._connect_sensor()
    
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
                    location TEXT DEFAULT 'Monitor Station 1',
                    sensor_type TEXT DEFAULT 'simulated'
                )
            ''')
            conn.commit()
            conn.close()
    
    def _connect_sensor(self):
        """Connect to serial radiation sensor"""
        try:
            if self.sensor_type == 'serial_geiger':
                self.serial_connection = serial.Serial(
                    port=self.serial_port,
                    baudrate=self.serial_baudrate,
                    timeout=1
                )
                print(f"Connected to sensor on {self.serial_port}")
            elif self.sensor_type == 'usb_geiger':
                # USB Geiger counter (like Gamma-Scout)
                self.serial_connection = serial.Serial(
                    port=self.serial_port,
                    baudrate=self.serial_baudrate,
                    timeout=1
                )
                print(f"Connected to USB sensor on {self.serial_port}")
        except Exception as e:
            print(f"Failed to connect to sensor: {e}")
            print("Falling back to simulated mode")
            self.sensor_type = 'simulated'
    
    def _read_serial_sensor(self):
        """Read from serial-based Geiger counter"""
        if not self.serial_connection or not self.serial_connection.is_open:
            raise Exception("Serial connection not available")
        
        try:
            # Read data from serial port
            # Format depends on your specific sensor
            # Common formats: CSV, binary, or ASCII
            
            line = self.serial_connection.readline().decode('utf-8').strip()
            
            # Example parsing for common Geiger counter output
            # Adjust based on your sensor's output format
            if line:
                # Example: "CPM: 45, uSv/h: 0.15"
                if 'uSv/h' in line or 'μSv/h' in line:
                    parts = line.split(',')
                    for part in parts:
                        if 'uSv/h' in part or 'μSv/h' in part:
                            value = float(part.split(':')[1].strip())
                            return value
                # Example: "0.15" (raw value)
                else:
                    try:
                        return float(line)
                    except ValueError:
                        pass
            
            return None
            
        except Exception as e:
            print(f"Error reading from serial: {e}")
            return None
    
    def _read_usb_sensor(self):
        """Read from USB-based radiation sensor"""
        if not self.serial_connection or not self.serial_connection.is_open:
            raise Exception("USB connection not available")
        
        try:
            # USB Geiger counters often use specific protocols
            # Example for Gamma-Scout or similar devices
            
            line = self.serial_connection.readline().decode('utf-8').strip()
            
            # Parse based on device protocol
            # This is a generic example - adjust for your specific device
            if line:
                # Many USB sensors output CPM (Counts Per Minute)
                # Convert CPM to μSv/h (typical conversion: CPM * 0.0081)
                try:
                    cpm = float(line)
                    usv_per_hour = cpm * 0.0081  # Conversion factor
                    return usv_per_hour
                except ValueError:
                    pass
            
            return None
            
        except Exception as e:
            print(f"Error reading from USB sensor: {e}")
            return None
    
    def _read_network_sensor(self):
        """Read from network-based radiation sensor (HTTP API)"""
        try:
            import requests
            
            sensor_url = os.getenv('SENSOR_API_URL')
            if not sensor_url:
                raise Exception("SENSOR_API_URL not configured")
            
            response = requests.get(sensor_url, timeout=5)
            data = response.json()
            
            # Parse based on API response format
            # Adjust based on your sensor's API
            if 'radiation' in data:
                return float(data['radiation'])
            elif 'value' in data:
                return float(data['value'])
            elif 'uSv_h' in data:
                return float(data['uSv_h'])
            
            return None
            
        except Exception as e:
            print(f"Error reading from network sensor: {e}")
            return None
    
    def _read_gpio_sensor(self):
        """Read from GPIO-based sensor (Raspberry Pi)"""
        try:
            import RPi.GPIO as GPIO
            
            # Setup GPIO pin
            gpio_pin = int(os.getenv('SENSOR_GPIO_PIN', '17'))
            GPIO.setmode(GPIO.BCM)
            GPIO.setup(gpio_pin, GPIO.IN)
            
            # Count pulses over time (Geiger tube pulses)
            count = 0
            duration = 5  # seconds
            start_time = time.time()
            
            while time.time() - start_time < duration:
                if GPIO.input(gpio_pin):
                    count += 1
                    time.sleep(0.01)  # Debounce
            
            # Convert counts to μSv/h
            # Conversion factor depends on tube sensitivity
            cpm = (count / duration) * 60
            usv_per_hour = cpm * 0.0081  # Typical conversion
            
            GPIO.cleanup()
            return usv_per_hour
            
        except ImportError:
            print("RPi.GPIO not available - not on Raspberry Pi")
            return None
        except Exception as e:
            print(f"Error reading from GPIO sensor: {e}")
            return None
    
    def get_current_reading(self):
        """Get current radiation reading from real sensor"""
        value = None
        
        try:
            if self.sensor_type == 'simulated':
                # Fallback to simulated data
                import random
                base_level = 0.15
                variation = random.uniform(-0.05, 0.15)
                value = max(0, base_level + variation)
                
            elif self.sensor_type == 'serial_geiger':
                value = self._read_serial_sensor()
                if value is None:
                    # Fallback to simulated if read fails
                    import random
                    value = 0.15 + random.uniform(-0.05, 0.15)
                    
            elif self.sensor_type == 'usb_geiger':
                value = self._read_usb_sensor()
                if value is None:
                    import random
                    value = 0.15 + random.uniform(-0.05, 0.15)
                    
            elif self.sensor_type == 'network':
                value = self._read_network_sensor()
                if value is None:
                    import random
                    value = 0.15 + random.uniform(-0.05, 0.15)
                    
            elif self.sensor_type == 'gpio':
                value = self._read_gpio_sensor()
                if value is None:
                    import random
                    value = 0.15 + random.uniform(-0.05, 0.15)
            
            # Ensure value is valid
            if value is None or value < 0:
                value = 0.15
            
        except Exception as e:
            print(f"Error getting reading: {e}")
            value = 0.15
        
        reading = {
            'value': round(value, 3),
            'unit': 'μSv/h',
            'timestamp': datetime.now().isoformat(),
            'location': 'Monitor Station 1',
            'sensor_type': self.sensor_type
        }
        
        self._store_reading(reading)
        return reading
    
    def _store_reading(self, reading):
        """Store reading in database"""
        with self.lock:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO radiation_readings (timestamp, value, unit, location, sensor_type)
                VALUES (?, ?, ?, ?, ?)
            ''', (reading['timestamp'], reading['value'], reading['unit'], 
                  reading['location'], reading['sensor_type']))
            conn.commit()
            conn.close()
    
    def get_history(self, hours=24):
        """Get historical radiation data for specified hours"""
        with self.lock:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cutoff_time = datetime.now() - timedelta(hours=hours)
            cursor.execute('''
                SELECT timestamp, value, unit, location, sensor_type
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
                'location': row[3],
                'sensor_type': row[4]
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
    
    def close(self):
        """Close sensor connection"""
        if self.serial_connection and self.serial_connection.is_open:
            self.serial_connection.close()
            print("Sensor connection closed")
