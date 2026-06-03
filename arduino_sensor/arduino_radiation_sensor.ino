/*
 * Arduino Radiation Sensor Interface
 * 用于连接Geiger-Muller管并通过串口发送数据
 * 
 * 硬件连接:
 * - Geiger管脉冲输出 -> Arduino D2 (中断引脚)
 * - 高压模块 -> Geiger管
 * - 串口 -> 计算机
 */

// Geiger管脉冲计数
volatile unsigned long pulseCount = 0;
unsigned long lastTime = 0;
unsigned long cpm = 0; // Counts Per Minute
float uSvPerHour = 0.0; // 微西弗/小时

// SBM-20管转换因子 (CPM -> μSv/h)
// 不同管子转换因子不同，需要校准
const float CONVERSION_FACTOR = 0.0081;

// 串口通信配置
const unsigned long BAUD_RATE = 9600;
const unsigned long SEND_INTERVAL = 5000; // 每5秒发送一次数据

void setup() {
  Serial.begin(BAUD_RATE);
  
  // 配置中断引脚 (D2 = INT0)
  pinMode(2, INPUT);
  attachInterrupt(digitalPinToInterrupt(2), onPulse, FALLING);
  
  Serial.println("Arduino Radiation Sensor Started");
  Serial.println("Format: CPM:xxx,uSv/h:xxx");
}

void loop() {
  unsigned long currentTime = millis();
  
  // 每秒计算CPM
  if (currentTime - lastTime >= 1000) {
    cpm = pulseCount * 60; // 转换为每分钟计数
    pulseCount = 0;
    lastTime = currentTime;
    
    // 转换为μSv/h
    uSvPerHour = cpm * CONVERSION_FACTOR;
  }
  
  // 定期发送数据
  static unsigned long lastSend = 0;
  if (currentTime - lastSend >= SEND_INTERVAL) {
    sendData();
    lastSend = currentTime;
  }
}

// 脉冲中断处理函数
void onPulse() {
  pulseCount++;
}

// 发送数据到串口
void sendData() {
  // 输出格式: CPM:45,uSv/h:0.15
  Serial.print("CPM:");
  Serial.print(cpm);
  Serial.print(",uSv/h:");
  Serial.println(uSvPerHour, 3);
}

// 可选: 添加LED指示
void setupLED() {
  pinMode(LED_BUILTIN, OUTPUT);
}

void pulseLED() {
  digitalWrite(LED_BUILTIN, HIGH);
  delay(10);
  digitalWrite(LED_BUILTIN, LOW);
}
