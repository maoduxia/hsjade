# 红山玉器鉴定 API 使用说明

## 快速开始

### 1. 启动服务

```bash
cd /root/.openclaw/workspace/hongshan-jade-api

# 前台启动
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 后台启动
nohup uvicorn app.main:app --host 0.0.0.0 --port 8000 &
```

### 2. 访问 API 文档

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### 3. 配置 AI API Key（可选）

```bash
export MOONSHOT_API_KEY="your-api-key"
```

未配置时使用模拟数据。

---

## API 端点

### 器物管理

#### 获取器物列表
```bash
curl http://localhost:8000/api/v1/artifacts
```

#### 按类别筛选
```bash
curl "http://localhost:8000/api/v1/artifacts?category=c_dragon"
```

#### 创建器物
```bash
curl -X POST http://localhost:8000/api/v1/artifacts \
  -H "Content-Type: application/json" \
  -d '{
    "name": "测试玉龙",
    "category": "c_dragon",
    "description": "测试数据",
    "authenticity_status": "unknown"
  }'
```

### 鉴定分析

#### 提交鉴定
```bash
curl -X POST http://localhost:8000/api/v1/identification/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "image_ids": ["mock-image-id"],
    "description": "C形玉龙",
    "user_notes": "家传藏品"
  }'
```

返回示例：
```json
{
  "success": true,
  "case_id": "xxx",
  "result": {
    "is_hongshan_style": true,
    "style_confidence": 0.75,
    "authenticity_assessment": "suspicious",
    "overall_confidence": 0.65,
    "shape_score": 7.5,
    "craftsmanship_score": 6.0,
    "patina_score": 5.5,
    "key_findings": [...],
    "red_flags": [...],
    "recommendation": "..."
  }
}
```

### 搜索

#### 文本搜索
```bash
curl "http://localhost:8000/api/v1/search/text?query=玉龙"
```

---

## 数据结构

### 器物 (Artifact)
- `id`: UUID
- `name`: 名称
- `category`: 类别 (c_dragon/pig_dragon/cloud_hook/...)
- `authenticity_status`: 鉴定状态 (confirmed/authentic/suspected/fake/unknown)
- `confidence_score`: 可信度 0-1

### 鉴定结果 (IdentificationResult)
- `is_hongshan_style`: 是否为红山风格
- `authenticity_assessment`: 真伪评估
  - `likely_authentic`: 可能真品
  - `suspicious`: 存疑
  - `likely_fake`: 可能仿品
  - `uncertain`: 不确定
- `red_flags`: 疑点列表
- `recommendation`: 建议

---

## 当前数据

已导入 7 件博物馆真品：
- C形玉龙（中国国家博物馆）
- 玉猪龙（辽宁省博物馆）
- 勾云形玉器（辽宁省博物馆）
- 斜口筒形器（辽宁省博物馆）
- 双联璧（辽宁省博物馆）
- 玉鸟（辽宁省博物馆）
- 玉龟（辽宁省博物馆）

---

## 下一步开发

1. **前端界面** - 图片上传、结果展示
2. **向量检索** - 以图搜相似器物
3. **专家系统** - 专家后台审核
4. **图片存储** - 接入 MinIO/S3
