from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.config import get_settings
from app.database import init_pgvector, engine, Base
from app.routers import artifacts, identification, search, experts


settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动时初始化
    init_pgvector()
    Base.metadata.create_all(bind=engine)
    print(f"🚀 {settings.APP_NAME} v{settings.APP_VERSION} 启动成功")
    yield
    # 关闭时清理
    print("👋 服务已关闭")


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="红山玉器 AI 辅助鉴定 API",
    lifespan=lifespan
)

# CORS 配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境需要限制
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(artifacts.router, prefix="/api/v1/artifacts", tags=["器物"])
app.include_router(identification.router, prefix="/api/v1/identification", tags=["鉴定"])
app.include_router(search.router, prefix="/api/v1/search", tags=["搜索"])
app.include_router(experts.router, prefix="/api/v1/experts", tags=["专家"])


@app.get("/")
async def root():
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
