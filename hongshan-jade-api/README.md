# 红山玉器鉴定 API

## 项目结构

```
hongshan-jade-api/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI 入口
│   ├── config.py            # 配置管理
│   ├── database.py          # 数据库连接
│   └── routers/
│       ├── __init__.py
│       ├── artifacts.py     # 器物 API
│       ├── identification.py # 鉴定 API
│       ├── experts.py       # 专家 API
│       └── search.py        # 搜索 API
├── models/
│   ├── __init__.py
│   ├── artifact.py          # 器物模型
│   ├── feature.py           # 特征模型
│   ├── image.py             # 图片模型
│   ├── case.py              # 案例模型
│   └── expert.py            # 专家模型
├── schemas/
│   ├── __init__.py
│   ├── artifact.py          # Pydantic 模型
│   ├── identification.py
│   └── common.py
├── services/
│   ├── __init__.py
│   ├── artifact_service.py
│   ├── identification_service.py
│   └── image_service.py
├── utils/
│   ├── __init__.py
git │   ├── embeddings.py      # 向量生成
│   └── image_processing.py  # 图片处理
├── tests/
├── scripts/
│   └── init_db.py           # 数据库初始化
├── data/
│   └── migrations/          # 数据库迁移
├── requirements.txt
├── docker-compose.yml
└── README.md
```

## 快速开始

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 启动数据库
```bash
docker-compose up -d postgres
```

### 3. 初始化数据库
```bash
python scripts/init_db.py
```

### 4. 启动服务
```bash
uvicorn app.main:app --reload
```

## API 文档

启动后访问：`http://localhost:8000/docs`
