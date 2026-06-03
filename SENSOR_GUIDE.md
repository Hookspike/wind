# 真实辐射传感器集成指南

本指南说明如何将真实辐射传感器集成到系统中。

## 支持的传感器类型

### 1. 串口盖革计数器 (Serial Geiger Counter)
适用于通过串口通信的盖革计数器设备。

**配置:**
```env
SENSOR_TYPE=serial_geiger
SENSOR_SERIAL_PORT=COM3  # Windows
# 或
SENSOR_SERIAL_PORT=/dev/ttyUSB0  # Linux
SENSOR_BAUDRATE=9600
```

**常见设备:**
- DIY Geiger计数器
- Arduino + Geiger管
- 其他串口输出设备

**数据格式:**
传感器需要输出以下格式之一：
- `CPM: 45, uSv/h: 0.15`
- `0.15` (直接数值)
- 自定义格式（需修改代码）

### 2. USB盖革计数器 (USB Geiger Counter)
适用于USB接口的商业盖革计数器。

**配置:**
```env
SENSOR_TYPE=usb_geiger
SENSOR_SERIAL_PORT=COM3
SENSOR_BAUDRATE=9600
```

**常见设备:**
- Gamma-Scout
- Radex
- 其他USB盖革计数器

### 3. 网络传感器 (Network Sensor)
适用于提供HTTP API的网络辐射监测设备。

**配置:**
```env
SENSOR_TYPE=network
SENSOR_API_URL=http://192.168.1.100/api/radiation
```

**API响应格式:**
```json
{
  "radiation": 0.15,
  "unit": "μSv/h"
}
```

或
```json
{
  "value": 0.15,
  "uSv_h": 0.15
}
```

### 4. GPIO传感器 (GPIO Sensor)
适用于树莓派等单板计算机，通过GPIO读取盖革管脉冲。

**配置:**
```env
SENSOR_TYPE=gpio
SENSOR_GPIO_PIN=17
```

**硬件连接:**
- 盖革管输出连接到GPIO引脚
- 需要适当的信号调理电路
- 可能需要上拉/下拉电阻

## 安装依赖

### 串口/USB传感器
```bash
pip install pyserial
```

### GPIO传感器 (树莓派)
```bash
pip install RPi.GPIO
```

## 配置步骤

1. **安装依赖**
```bash
cd backend
pip install pyserial
# 如果使用GPIO传感器
pip install RPi.GPIO
```

2. **配置环境变量**
```bash
cp ../.env.example ../.env
# 编辑.env文件，设置SENSOR_TYPE和相关参数
```

3. **测试传感器连接**
```bash
python test_sensor.py
```

4. **重启后端服务**
```bash
python app.py
```

## 自定义传感器集成

如果您的传感器不支持的格式，可以修改 `radiation_sensor_real.py` 中的读取方法：

### 示例：自定义串口解析

```python
def _read_serial_sensor(self):
    """自定义串口传感器读取"""
    if not self.serial_connection or not self.serial_connection.is_open:
        raise Exception("Serial connection not available")
    
    try:
        line = self.serial_connection.readline().decode('utf-8').strip()
        
        # 自定义解析逻辑
        # 例如: "RAD:0.15"
        if line.startswith('RAD:'):
            value = float(line.split(':')[1])
            return value
        
        return None
    except Exception as e:
        print(f"Error reading from serial: {e}")
        return None
```

### 示例：自定义网络API

```python
def _read_network_sensor(self):
    """自定义网络传感器读取"""
    try:
        import requests
        
        sensor_url = os.getenv('SENSOR_API_URL')
        response = requests.get(sensor_url, timeout=5)
        data = response.json()
        
        # 自定义解析
        if 'custom_field' in data:
            return float(data['custom_field'])
        
        return None
    except Exception as e:
        print(f"Error reading from network sensor: {e}")
        return None
```

## 传感器校准

辐射传感器需要定期校准以确保准确性：

1. **背景辐射测试**: 在无辐射源环境下测量背景值
2. **已知源测试**: 使用已知辐射源进行对比
3. **调整转换因子**: 根据测试结果调整CPM到μSv/h的转换因子

## 故障排除

### 串口连接失败
- 检查串口号是否正确
- 确认波特率设置
- 检查USB驱动是否安装
- Windows: 设备管理器查看COM端口
- Linux: `ls /dev/tty*` 查看可用端口

### 数据读取异常
- 检查传感器输出格式
- 使用串口调试工具查看原始数据
- 添加调试输出查看解析过程

### GPIO无响应
- 确认GPIO引脚编号正确
- 检查硬件连接
- 验证树莓派GPIO权限

## 性能优化

- **读取频率**: 默认每5秒读取一次，可根据需要调整
- **数据缓存**: 考虑添加数据缓存减少传感器访问
- **错误处理**: 实现重试机制处理临时故障

## 安全注意事项

1. **辐射安全**: 使用真实辐射源时遵守安全规范
2. **电气安全**: 确保电路连接正确，避免短路
3. **数据验证**: 对传感器数据进行合理性检查
4. **故障保护**: 实现传感器故障时的备用方案

## 常见辐射传感器推荐

### 入门级
- **MightyOhm Geiger Counter**: DIY套件，串口输出
- **Arduino + Geiger Tube**: 低成本方案

### 中级
- **Gamma-Scout**: USB接口，商业产品
- **Radex RD1503**: 专业级盖革计数器

### 高级
- **Ludlum Measurements**: 专业辐射监测设备
- **Thermo Fisher**: 工业级辐射传感器

## 技术支持

如有问题，请检查：
1. 传感器文档
2. 串口/网络连接
3. 环境变量配置
4. Python依赖安装
