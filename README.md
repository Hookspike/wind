# 辐射预警系统 - Radiation Warning System

一个实时辐射监测和预警系统，支持微信推送通知。

A real-time radiation monitoring and warning system with WeChat push notification support.

## 功能特性 / Features

- **实时监测**: 每5秒更新一次辐射数据
- **多级警报**: 支持警告、危险、严重三级阈值
- **微信推送**: 通过微信公众号模板消息推送警报
- **数据可视化**: 24小时历史数据图表展示
- **Web仪表板**: 现代化的React前端界面
- **实时通信**: WebSocket实时数据推送

## 技术栈 / Tech Stack

### Backend
- Flask (Python)
- Flask-SocketIO (WebSocket)
- SQLite (数据存储)
- APScheduler (定时任务)
- WeChat Official Account API

### Frontend
- React 18
- Vite
- TailwindCSS
- Recharts (图表)
- Socket.io Client
- Lucide React (图标)

## 安装步骤 / Installation

### 1. 后端设置 / Backend Setup

```bash
# 进入后端目录
cd backend

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 安装依赖
pip install -r ../requirements.txt

# 配置环境变量
cp ../.env.example ../.env
# 编辑 .env 文件，填入你的配置
```

### 2. 微信公众号配置 / WeChat Configuration

1. 注册微信公众号（需认证的服务号）
2. 获取 AppID 和 AppSecret
3. 在微信公众平台配置模板消息
4. 在 `.env` 文件中填入配置：

```env
WECHAT_APP_ID=your-app-id
WECHAT_APP_SECRET=your-app-secret
WECHAT_TEMPLATE_ID=your-template-id
```

### 3. 前端设置 / Frontend Setup

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

### 4. 启动系统 / Start System

```bash
# 终端1: 启动后端
cd backend
python app.py

# 终端2: 启动前端
cd frontend
npm run dev
```

访问 http://localhost:3000 查看仪表板

## API 接口 / API Endpoints

### 辐射数据 / Radiation Data

- `GET /api/health` - 健康检查
- `GET /api/radiation/current` - 获取当前辐射值
- `GET /api/radiation/history?hours=24` - 获取历史数据

### 警报设置 / Alert Settings

- `GET /api/alerts/thresholds` - 获取警报阈值
- `POST /api/alerts/thresholds` - 更新警报阈值

### 微信集成 / WeChat Integration

- `POST /api/wechat/bind` - 绑定微信用户
- `POST /api/wechat/unbind` - 解绑微信用户
- `POST /api/wechat/test` - 发送测试消息

## 微信模板消息格式 / WeChat Template Message Format

模板消息需要包含以下字段：

```
{{first.DATA}}
辐射水平: {{keyword1.DATA}}
状态: {{keyword2.DATA}}
时间: {{keyword3.DATA}}
{{remark.DATA}}
```

## 警报阈值说明 / Alert Thresholds

- **警告 (Warning)**: 默认 0.5 μSv/h
- **危险 (Danger)**: 默认 1.0 μSv/h
- **严重 (Critical)**: 默认 2.0 μSv/h

可在 `.env` 文件或通过Web界面修改阈值。

## 数据存储 / Data Storage

系统使用 SQLite 数据库存储辐射读数，数据库文件为 `radiation_data.db`。

微信用户列表存储在 `wechat_users.json` 文件中。

## 开发说明 / Development Notes

### 模拟传感器 / Simulated Sensor

当前使用模拟传感器生成辐射数据。如需连接真实传感器，修改 `backend/radiation_sensor.py` 中的 `get_current_reading()` 方法。

### 微信 OpenID 获取

用户需要通过微信公众号网页授权获取 OpenID。示例代码：

```python
# 用户关注公众号后，通过用户消息或网页授权获取 OpenID
# 然后使用 /api/wechat/bind 接口绑定
```

## 部署建议 / Deployment Recommendations

### 生产环境

1. 使用 Gunicorn 或 uWSGI 部署 Flask
2. 配置 Nginx 作为反向代理
3. 使用 Redis 作为 WebSocket 消息队列
4. 配置 HTTPS
5. 设置环境变量保护敏感信息

### Docker 部署

可以创建 Dockerfile 进行容器化部署。

## 许可证 / License

MIT License

## 联系方式 / Contact

如有问题或建议，请提交 Issue。
