from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    # 应用配置
    APP_NAME: str = "红山玉器鉴定 API"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = True
    
    # 数据库配置（默认 SQLite，生产环境改为 PostgreSQL）
    DATABASE_URL: str = "sqlite:///./hongshan_jade.db"
    # DATABASE_URL: str = "postgresql+psycopg2://hongshan:hongshan123@localhost:5432/hongshan_jade"
    
    # Redis 配置
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # MinIO 配置
    MINIO_ENDPOINT: str = "localhost:9000"
    MINIO_ACCESS_KEY: str = "hongshan"
    MINIO_SECRET_KEY: str = "hongshan12345"
    MINIO_BUCKET_NAME: str = "jade-images"
    MINIO_SECURE: bool = False
    
    # 向量模型配置
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    IMAGE_MODEL: str = "openai/clip-vit-base-patch32"
    
    # 文件上传配置
    MAX_UPLOAD_SIZE: int = 50 * 1024 * 1024  # 50MB
    ALLOWED_IMAGE_TYPES: set = {"image/jpeg", "image/png", "image/webp", "image/tiff"}
    
    # JWT 配置
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 24小时
    
    class Config:
        env_file = ".env"


@lru_cache()
def get_settings() -> Settings:
    return Settings()
