# 红山玉器识别系统

基于 FastAPI + 纯前端 HTML/JS 的红山文化玉器 AI 识别与管理系统。

## 功能特点

- 🔍 **AI 智能识别** — 上传玉器图片，AI 分析材质、器型、纹饰特征
- 📚 **器物库管理** — 浏览、搜索红山玉器文物数据库
- 👨‍🔬 **专家系统** — 专家审核 AI 鉴定结果，提供专业意见
- 🔐 **权限管理** — 管理员、专家、普通用户多级权限
- 📱 **响应式设计** — 支持桌面和移动设备访问

## 技术栈

- **后端**: Python 3.10+, FastAPI, SQLite
- **前端**: 纯 HTML/CSS/JavaScript (无框架依赖)
- **AI**: 支持 OpenAI GPT-4V / 百度文心 / 阿里通义等

## 快速开始

### 方式一：Docker 部署（推荐）

```bash
# 1. 克隆项目
git clone https://github.com/Kimi/hsjade.git
cd hsjade

# 2. 启动服务
docker-compose up -d

# 3. 访问 http://localhost:3000
```

### 方式二：手动部署

```bash
# 后端
cd hongshan-jade-api
pip install -r requirements.txt
python scripts/init_db.py
python scripts/import_museum_data.py
uvicorn app.main:app --host 0.0.0.0 --port 8000

# 前端
cd hongshan-jade-web
python -m http.server 3000
```

## 目录结构

```
hsjade/
├── hongshan-jade-api/          # 后端 (FastAPI)
│   ├── app/                     # 主应用
│   │   ├── main.py              # 入口
│   │   ├── config.py            # 配置
│   │   ├── database.py          # 数据库
│   │   └── routers/             # API 路由
│   │       ├── identification.py # AI识别
│   │       ├── artifacts.py      # 文物管理
│   │       ├── experts.py        # 专家系统
│   │       └── search.py         # 搜索
│   ├── services/                # 业务逻辑
│   ├── utils/                   # 工具函数
│   ├── models/                  # 数据模型
│   ├── schemas/                 # API 模型
│   ├── scripts/                 # 脚本工具
│   ├── requirements.txt         # Python依赖
│   └── hongshan_jade.db         # SQLite数据库
│
├── hongshan-jade-web/          # 前端 (HTML/JS)
│   └── public/
│       ├── index.html           # 主页面
│       ├── app.js               # 前端逻辑
│       └── styles.css           # 样式
│
├── docker-compose.yml          # Docker配置
├── DEPLOY.md                   # Docker部署文档
└── MANUAL_DEPLOY.md            # 手动部署文档
```

## 默认账号

| 角色 | 用户名 | 密码 |
|------|--------|------|
| 管理员 | admin | admin123 |
| 专家 | expert1 | expert123 |

## API 文档

启动后端后访问：http://localhost:8000/docs

## 环境变量

| 变量 | 说明 | 默认值 |
|------|------|--------|
| `DATABASE_URL` | 数据库地址 | `sqlite:///hongshan_jade.db` |
| `SECRET_KEY` | JWT 密钥 | `your-secret-key-change-in-production` |
| `OPENAI_API_KEY` | OpenAI API Key | - |
| `OPENAI_BASE_URL` | OpenAI 代理地址 | `https://api.openai.com/v1` |

## 截图

![系统预览](preview.png)

## 许可证

MIT

## 致谢

- 红山文化玉器数据来源于公开博物馆资料
- AI 分析基于大语言模型视觉能力
