#!/usr/bin/env python3
"""
测试 API 服务
"""
import sys
sys.path.insert(0, '/root/.openclaw/workspace/hongshan-jade-api')

import requests
import json

BASE_URL = "http://localhost:8000"


def test_health():
    """测试健康检查"""
    print("\n🔍 测试健康检查...")
    try:
        resp = requests.get(f"{BASE_URL}/health", timeout=5)
        print(f"  状态: {resp.status_code}")
        print(f"  响应: {resp.json()}")
        return resp.status_code == 200
    except Exception as e:
        print(f"  ❌ 错误: {e}")
        return False


def test_create_artifact():
    """测试创建器物"""
    print("\n🏺 测试创建器物...")
    data = {
        "name": "C形玉龙",
        "category": "c_dragon",
        "description": "红山文化典型C形玉龙，出土于牛河梁遗址",
        "current_location": "辽宁省博物馆",
        "excavation_site": "牛河梁遗址",
        "excavation_year": 1984,
        "length_mm": 260,
        "width_mm": 210,
        "material_type": "nephrite",
        "material_color": "青黄",
        "authenticity_status": "confirmed",
        "confidence_score": 1.0,
        "data_source": "辽宁省博物馆藏品"
    }
    try:
        resp = requests.post(f"{BASE_URL}/api/v1/artifacts", json=data, timeout=10)
        print(f"  状态: {resp.status_code}")
        if resp.status_code == 201:
            result = resp.json()
            print(f"  创建成功，ID: {result.get('id')}")
            return result.get('id')
        else:
            print(f"  响应: {resp.text}")
            return None
    except Exception as e:
        print(f"  ❌ 错误: {e}")
        return None


def test_list_artifacts():
    """测试获取器物列表"""
    print("\n📋 测试获取器物列表...")
    try:
        resp = requests.get(f"{BASE_URL}/api/v1/artifacts", timeout=10)
        print(f"  状态: {resp.status_code}")
        if resp.status_code == 200:
            result = resp.json()
            print(f"  总数: {result.get('total')}")
            print(f"  当前页: {result.get('page')}")
            items = result.get('items', [])
            for item in items[:3]:
                print(f"    - {item.get('name')} ({item.get('category')})")
            return True
        else:
            print(f"  响应: {resp.text}")
            return False
    except Exception as e:
        print(f"  ❌ 错误: {e}")
        return False


def test_analyze():
    """测试鉴定分析"""
    print("\n🔬 测试鉴定分析...")
    # 先创建一个临时图片ID
    data = {
        "image_ids": ["mock-image-id-001"],
        "description": "C形玉龙，疑似红山文化",
        "user_notes": "家传藏品，来源不明"
    }
    try:
        resp = requests.post(f"{BASE_URL}/api/v1/identification/analyze", json=data, timeout=15)
        print(f"  状态: {resp.status_code}")
        if resp.status_code == 200:
            result = resp.json()
            analysis = result.get('result', {})
            print(f"  案例ID: {result.get('case_id')}")
            print(f"  是否为红山风格: {analysis.get('is_hongshan_style')}")
            print(f"  风格可信度: {analysis.get('style_confidence')}")
            print(f"  真伪评估: {analysis.get('authenticity_assessment')}")
            print(f"  综合可信度: {analysis.get('overall_confidence')}")
            print(f"  造型评分: {analysis.get('shape_score')}")
            print(f"  工艺评分: {analysis.get('craftsmanship_score')}")
            print(f"  皮壳评分: {analysis.get('patina_score')}")
            print(f"  疑点: {analysis.get('red_flags', [])}")
            print(f"  建议: {analysis.get('recommendation', '')[:100]}...")
            return True
        else:
            print(f"  响应: {resp.text}")
            return False
    except Exception as e:
        print(f"  ❌ 错误: {e}")
        return False


def main():
    print("=" * 50)
    print("红山玉器鉴定 API 测试")
    print("=" * 50)
    
    # 检查服务是否运行
    if not test_health():
        print("\n❌ 服务未运行，请先启动: uvicorn app.main:app --reload")
        return
    
    # 测试器物管理
    artifact_id = test_create_artifact()
    test_list_artifacts()
    
    # 测试鉴定分析
    test_analyze()
    
    print("\n" + "=" * 50)
    print("测试完成")
    print("=" * 50)


if __name__ == "__main__":
    main()
