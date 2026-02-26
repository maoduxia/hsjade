#!/usr/bin/env python3
"""
数据库初始化脚本
"""
import sys
sys.path.insert(0, '/root/.openclaw/workspace/hongshan-jade-api')

from app.database import engine, Base, init_pgvector
from models import (
    Artifact, Image, Feature, Expert, Case,
    AuthenticityStatus, ArtifactCategory, MaterialType,
    ImageType, CuttingMethod, DrillingMethod, CaseStatus
)


def init_database():
    print("🔄 初始化数据库...")
    
    # 初始化 pgvector 扩展
    print("📦 安装 pgvector 扩展...")
    init_pgvector()
    
    # 创建所有表
    print("📋 创建数据表...")
    Base.metadata.create_all(bind=engine)
    
    print("✅ 数据库初始化完成！")
    print("\n已创建的表：")
    for table in Base.metadata.tables.keys():
        print(f"  - {table}")


if __name__ == "__main__":
    init_database()
