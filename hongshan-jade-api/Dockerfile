# 使用官方 Python 镜像
FROM python:3.12-slim

# 设置工作目录
WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# 复制后端代码
COPY hongshan-jade-api/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制后端代码
COPY hongshan-jade-api/ .

# 初始化数据库
RUN python3 scripts/init_db.py

# 暴露端口
EXPOSE 8000

# 启动命令
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
