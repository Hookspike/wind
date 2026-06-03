# Arduino辐射传感器制作指南

## 材料清单

### 必需组件
- Arduino Uno 或 Nano (30-50元)
- Geiger-Muller管 SBM-20 (50-100元)
- 高压模块 400V+ (20-30元)
- 杜邦线若干 (10元)
- 面包板 (10元)
- USB数据线 (已有)

### 可选组件
- LED指示灯 (1元)
- 电阻 1kΩ (0.5元)
- 电容 10nF (0.5元)

## 硬件连接

### Geiger管连接
```
Arduino D2 (INT0) -> Geiger管阳极
Arduino GND -> Geiger管阴极
高压模块 +400V -> Geiger管阳极
高压模块 GND -> Geiger管阴极
```

### 高压模块连接
```
Arduino 5V -> 高压模块 VIN
Arduino GND -> 高压模块 GND
高压模块 VOUT -> Geiger管阳极
```

### 串口连接
```
Arduino USB -> 计算机 USB
```

## 软件设置

### 1. 安装Arduino IDE
下载并安装 Arduino IDE: https://www.arduino.cc/en/software

### 2. 上传代码
1. 打开 `arduino_radiation_sensor.ino`
2. 选择正确的开发板 (Tools -> Board -> Arduino Uno)
3. 选择正确的串口 (Tools -> Port)
4. 点击上传按钮

### 3. 测试串口输出
打开串口监视器 (Tools -> Serial Monitor)
- 波特率设置为 9600
- 应该看到类似输出: `CPM:45,uSv/h:0.15`

## 系统配置

### 1. 安装Python依赖
```bash
cd backend
pip install pyserial
```

### 2. 配置环境变量
在 `.env` 文件中添加:
```env
SENSOR_TYPE=serial_geiger
SENSOR_SERIAL_PORT=COM3  # Windows
# 或
SENSOR_SERIAL_PORT=/dev/ttyUSB0  # Linux
SENSOR_BAUDRATE=9600
```

### 3. 查找串口号
**Windows:**
- 打开设备管理器
- 查看"端口(COM和LPT)"
- 找到Arduino的COM端口

**Linux:**
```bash
ls /dev/tty*
# 查找类似 /dev/ttyUSB0 或 /dev/ttyACM0
```

**Mac:**
```bash
ls /dev/tty.usb*
```

### 4. 测试传感器
```bash
cd backend
python test_sensor.py
```

## 校准

### 背景辐射测试
1. 在无辐射源环境下运行传感器
2. 记录1小时的平均CPM值
3. 这就是背景辐射水平

### 转换因子调整
不同Geiger管的转换因子不同:
- SBM-20: 0.0081
- STS-5: 0.0067
- LND 712: 0.0057

如需校准，修改代码中的 `CONVERSION_FACTOR` 常量。

## 故障排除

### 无串口输出
- 检查USB连接
- 确认Arduino驱动已安装
- 检查串口号是否正确

### 无脉冲计数
- 检查Geiger管连接
- 确认高压模块工作正常
- 检查中断引脚配置

### 读数异常
- 检查转换因子
- 确认Geiger管型号
- 重新校准

## 成本参考

| 组件 | 价格范围 | 购买渠道 |
|------|---------|---------|
| Arduino Uno | 30-50元 | 淘宝/京东 |
| Arduino Nano | 20-40元 | 淘宝/京东 |
| SBM-20管 | 50-100元 | 淘宝/电子市场 |
| 高压模块 | 20-30元 | 淘宝 |
| 杜邦线 | 5-10元 | 淘宝 |
| 面包板 | 10元 | 淘宝 |
| **总计** | **135-240元** | - |

## 替代方案

### 更便宜的方案
使用二手Arduino和Geiger管，成本可降至100元以下。

### 更简单的方案
购买现成的Arduino Geiger计数器套件，约150-200元。

## 安全注意事项

1. **高压安全**: 高压模块输出400V+，小心触电
2. **辐射安全**: 
   - 不要直接接触Geiger管
   - 避免使用强辐射源测试
   - 遵守当地辐射安全法规
3. **电气安全**: 
   - 确保接线正确
   - 避免短路
   - 使用适当电源

## 性能指标

- 测量范围: 0.01-100 μSv/h
- 精度: ±20% (需校准)
- 响应时间: 1-5秒
- 数据更新: 5秒

## 扩展功能

可以添加的功能:
- LCD显示屏
- 蜂鸣器警报
- 数据记录到SD卡
- WiFi模块实现无线传输
- 电池供电实现便携式

## 参考资料

- Arduino官方文档: https://www.arduino.cc/
- Geiger计数器原理: 搜索相关资料
- 高压模块使用说明: 查看模块文档
