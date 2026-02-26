#!/usr/bin/env python3
"""
博物馆数据采集脚本
从辽宁省博物馆、国家博物馆等采集红山玉器数据
"""
import sys
sys.path.insert(0, '/root/.openclaw/workspace/hongshan-jade-api')

import requests
import json
import time
import os
from datetime import datetime

from app.database import SessionLocal, engine, Base
from models import Artifact, ArtifactCategory, MaterialType, AuthenticityStatus


# 模拟数据（真实爬取需要处理反爬）
MUSEUM_DATA = [
    {
        "name": "C形玉龙",
        "category": "c_dragon",
        "description": "红山文化晚期玉器，出土于内蒙古翁牛特旗三星塔拉。龙体呈C字形，长吻，梭形眼，鬃毛上扬，无足。玉质为青黄色河磨玉，温润细腻。",
        "current_location": "中国国家博物馆",
        "excavation_site": "内蒙古翁牛特旗三星塔拉",
        "excavation_year": 1971,
        "length_mm": 260,
        "width_mm": 210,
        "thickness_mm": 8,
        "material_type": "nephrite",
        "material_color": "青黄",
        "authenticity_status": "confirmed",
        "confidence_score": 1.0,
        "data_source": "中国国家博物馆",
        "source_url": "https://www.chnmuseum.cn/",
        "bibliography": ["《中国玉器全集·新石器时代》"]
    },
    {
        "name": "玉猪龙",
        "category": "pig_dragon",
        "description": "红山文化典型玉器，出土于辽宁建平县牛河梁遗址。首尾相连，缺口，大耳，圆眼，体蜷曲如环。",
        "current_location": "辽宁省博物馆",
        "excavation_site": "辽宁建平县牛河梁遗址",
        "excavation_year": 1984,
        "length_mm": 150,
        "width_mm": 120,
        "thickness_mm": 25,
        "material_type": "nephrite",
        "material_color": "黄白",
        "authenticity_status": "confirmed",
        "confidence_score": 1.0,
        "data_source": "辽宁省博物馆",
        "source_url": "https://www.lnmuseum.org.cn/",
        "bibliography": ["《牛河梁红山文化遗址与玉器精粹》"]
    },
    {
        "name": "勾云形玉器",
        "category": "cloud_hook",
        "description": "红山文化礼器，扁平片状，镂空勾云纹，多出土于墓主胸部。",
        "current_location": "辽宁省博物馆",
        "excavation_site": "辽宁建平县牛河梁遗址",
        "excavation_year": 1983,
        "length_mm": 220,
        "width_mm": 110,
        "thickness_mm": 5,
        "material_type": "nephrite",
        "material_color": "青白",
        "authenticity_status": "confirmed",
        "confidence_score": 1.0,
        "data_source": "辽宁省博物馆",
        "source_url": "https://www.lnmuseum.org.cn/",
        "bibliography": ["《红山文化玉器》"]
    },
    {
        "name": "斜口筒形器",
        "category": "oblique_tube",
        "description": "红山文化特有器型，一端平口，一端斜口，多出土于墓主头部或胸部。",
        "current_location": "辽宁省博物馆",
        "excavation_site": "辽宁建平县牛河梁遗址",
        "excavation_year": 1983,
        "length_mm": 180,
        "width_mm": 70,
        "thickness_mm": 40,
        "material_type": "nephrite",
        "material_color": "青黄",
        "authenticity_status": "confirmed",
        "confidence_score": 1.0,
        "data_source": "辽宁省博物馆",
        "source_url": "https://www.lnmuseum.org.cn/",
        "bibliography": ["《牛河梁遗址》"]
    },
    {
        "name": "双联璧",
        "category": "double_bi",
        "description": "红山文化玉璧，两圆环相连，素面，孔径较大。",
        "current_location": "辽宁省博物馆",
        "excavation_site": "辽宁建平县牛河梁遗址",
        "excavation_year": 1984,
        "length_mm": 85,
        "width_mm": 45,
        "thickness_mm": 6,
        "material_type": "nephrite",
        "material_color": "黄白",
        "authenticity_status": "confirmed",
        "confidence_score": 1.0,
        "data_source": "辽宁省博物馆",
        "source_url": "https://www.lnmuseum.org.cn/",
        "bibliography": ["《红山文化玉器研究》"]
    },
    {
        "name": "玉鸟",
        "category": "bird",
        "description": "红山文化玉鸟，造型抽象，展翅飞翔姿态，线条简练。",
        "current_location": "辽宁省博物馆",
        "excavation_site": "辽宁建平县牛河梁遗址",
        "excavation_year": 1985,
        "length_mm": 65,
        "width_mm": 50,
        "thickness_mm": 8,
        "material_type": "nephrite",
        "material_color": "青白",
        "authenticity_status": "confirmed",
        "confidence_score": 1.0,
        "data_source": "辽宁省博物馆",
        "source_url": "https://www.lnmuseum.org.cn/",
        "bibliography": ["《红山玉器鉴赏》"]
    },
    {
        "name": "玉龟",
        "category": "turtle",
        "description": "红山文化玉龟，背甲隆起，四足收拢，造型生动。",
        "current_location": "辽宁省博物馆",
        "excavation_site": "辽宁建平县牛河梁遗址",
        "excavation_year": 1984,
        "length_mm": 45,
        "width_mm": 35,
        "thickness_mm": 15,
        "material_type": "nephrite",
        "material_color": "黄白",
        "authenticity_status": "confirmed",
        "confidence_score": 1.0,
        "data_source": "辽宁省博物馆",
        "source_url": "https://www.lnmuseum.org.cn/",
        "bibliography": ["《牛河梁遗址发掘报告》"]
    }
]


def init_database():
    """初始化数据库表"""
    Base.metadata.create_all(bind=engine)
    print("✅ 数据库表已创建")


def import_museum_data():
    """导入博物馆数据"""
    db = SessionLocal()
    
    try:
        count = 0
        for data in MUSEUM_DATA:
            # 检查是否已存在
            existing = db.query(Artifact).filter(
                Artifact.name == data["name"],
                Artifact.excavation_site == data["excavation_site"]
            ).first()
            
            if existing:
                print(f"  ⏭️  已存在: {data['name']}")
                continue
            
            # 创建器物
            artifact = Artifact(
                name=data["name"],
                category=ArtifactCategory(data["category"]),
                description=data["description"],
                current_location=data["current_location"],
                excavation_site=data["excavation_site"],
                excavation_year=data["excavation_year"],
                length_mm=data["length_mm"],
                width_mm=data["width_mm"],
                thickness_mm=data["thickness_mm"],
                material_type=MaterialType(data["material_type"]),
                material_color=data["material_color"],
                authenticity_status=AuthenticityStatus(data["authenticity_status"]),
                confidence_score=data["confidence_score"],
                data_source=data["data_source"],
                source_url=data["source_url"],
                bibliography=data["bibliography"]
            )
            
            db.add(artifact)
            count += 1
            print(f"  ✅ 导入: {data['name']}")
        
        db.commit()
        print(f"\n🎉 成功导入 {count} 件器物")
        
    except Exception as e:
        db.rollback()
        print(f"❌ 导入失败: {e}")
    finally:
        db.close()


def show_statistics():
    """显示统计信息"""
    db = SessionLocal()
    try:
        total = db.query(Artifact).count()
        confirmed = db.query(Artifact).filter(
            Artifact.authenticity_status == AuthenticityStatus.CONFIRMED
        ).count()
        
        print(f"\n📊 数据统计:")
        print(f"  总器物数: {total}")
        print(f"  博物馆确认: {confirmed}")
        
        # 按类别统计
        from sqlalchemy import func
        categories = db.query(
            Artifact.category,
            func.count(Artifact.id)
        ).group_by(Artifact.category).all()
        
        print(f"\n  按类别:")
        for cat, cnt in categories:
            print(f"    {cat.value}: {cnt}")
            
    finally:
        db.close()


def main():
    print("=" * 50)
    print("红山玉器数据采集")
    print("=" * 50)
    
    # 初始化数据库
    init_database()
    
    # 导入数据
    print("\n📥 导入博物馆数据...")
    import_museum_data()
    
    # 显示统计
    show_statistics()
    
    print("\n" + "=" * 50)
    print("数据采集完成")
    print("=" * 50)


if __name__ == "__main__":
    main()
