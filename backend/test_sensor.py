"""
传感器测试脚本
用于测试真实辐射传感器连接和数据读取
"""
import os
from dotenv import load_dotenv
import sys

load_dotenv()

def test_sensor():
    """测试传感器连接和数据读取"""
    sensor_type = os.getenv('SENSOR_TYPE', 'simulated')
    
    print(f"传感器类型: {sensor_type}")
    print("-" * 50)
    
    if sensor_type == 'simulated':
        print("使用模拟传感器模式")
        print("如需使用真实传感器，请在.env中设置SENSOR_TYPE")
        return
    
    try:
        from radiation_sensor_real import RealRadiationSensor
        
        print("初始化传感器...")
        sensor = RealRadiationSensor()
        
        print("读取传感器数据...")
        for i in range(5):
            reading = sensor.get_current_reading()
            print(f"读取 {i+1}: {reading['value']} {reading['unit']} "
                  f"(传感器: {reading['sensor_type']})")
            
            if reading['sensor_type'] == 'simulated':
                print("警告: 传感器读取失败，使用模拟数据")
                print("请检查传感器连接和配置")
                break
        
        sensor.close()
        print("\n测试完成")
        
    except ImportError as e:
        print(f"导入错误: {e}")
        print("请确保已安装所需依赖:")
        print("  pip install pyserial")
        if sensor_type == 'gpio':
            print("  pip install RPi.GPIO")
    except Exception as e:
        print(f"测试失败: {e}")
        print("请检查:")
        print("  1. 传感器连接")
        print("  2. 环境变量配置")
        print("  3. 依赖包安装")

if __name__ == '__main__':
    test_sensor()
