# 红山玉器鉴定系统 - 前端

## 快速开始

```bash
cd hongshan-jade-web

# 启动前端服务
python3 -m http.server 3000 --directory public

# 或
npm run start
```

访问: http://localhost:3000

## 功能

- 首页：系统介绍和使用流程
- 上传鉴定：拖拽上传图片，查看 AI 分析结果
- 器物库：浏览博物馆真品
- 关于：红山文化介绍

## 技术栈

- 原生 JavaScript (ES6+)
- 纯 CSS3
- 无需构建工具

## 与后端联调

确保后端服务已启动：
```bash
cd ../hongshan-jade-api
uvicorn app.main:app --reload --port 8000
```

前端默认连接 `http://localhost:8000/api/v1`
