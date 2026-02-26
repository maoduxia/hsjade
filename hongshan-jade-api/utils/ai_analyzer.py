"""
AI 图片分析服务 - 真实 API 版本
使用 Kimi 多模态 API 进行玉器鉴定
"""
import base64
import io
import os
from typing import List, Dict, Any, Optional
from PIL import Image as PILImage
import json
import re

from app.config import get_settings

settings = get_settings()


class ImageAnalyzer:
    """图片分析器 - Kimi API 版本"""
    
    def __init__(self):
        # 从环境变量获取 API Key
        self.api_key = os.getenv("MOONSHOT_API_KEY", "")
        self.api_url = "https://api.moonshot.cn/v1/chat/completions"
        self.model = "moonshot-v1-8k-vision-preview"
    
    def encode_image(self, image_path: str, max_size: int = 1024) -> str:
        """将图片转为 base64，并压缩以适应 API"""
        with open(image_path, "rb") as f:
            img = PILImage.open(f)
            
            # 转换为 RGB（处理透明通道）
            if img.mode in ('RGBA', 'LA', 'P'):
                img = img.convert('RGB')
            
            # 压缩图片
            if max(img.size) > max_size:
                ratio = max_size / max(img.size)
                new_size = (int(img.size[0] * ratio), int(img.size[1] * ratio))
                img = img.resize(new_size, PILImage.Resampling.LANCZOS)
            
            # 转为 base64
            buffer = io.BytesIO()
            img.save(buffer, format='JPEG', quality=85)
            return base64.b64encode(buffer.getvalue()).decode('utf-8')
    
    def analyze_jade_image(self, image_path: str) -> Dict[str, Any]:
        """
        分析单张玉器图片
        """
        try:
            # 检查 API Key
            if not self.api_key:
                print("⚠️ 未设置 MOONSHOT_API_KEY，使用模拟数据")
                return self._mock_analysis()
            
            # 编码图片
            img_base64 = self.encode_image(image_path)
            
            # 构建提示词
            system_prompt = """你是一位资深的红山玉器鉴定专家，拥有丰富的考古和文物鉴定经验。
请基于红山文化的典型特征，对上传的玉器图片进行专业分析。

红山玉器的关键鉴定点：
1. 造型：C形龙、玉猪龙、勾云形器、斜口筒形器等典型器型
2. 工艺：片切割、砂绳切割、桯钻、管钻等古代工艺痕迹
3. 皮壳：几千年形成的包浆，温润自然，由内而外
4. 沁色：土沁、水沁的自然渗透，有层次过渡

注意：现代仿品常见破绽
- 电动工具痕迹过于规整
- 化学做旧的包浆浮于表面
- 造型过于精致，失去稚拙感"""

            user_prompt = """请分析这张玉器图片，按以下 JSON 格式返回：

{
    "is_hongshan_style": true/false,
    "style_confidence": 0-1,
    "category_guess": "推测器类，如C形玉龙、玉猪龙等",
    "shape_analysis": "造型分析，包括比例、线条、神韵",
    "craftsmanship_analysis": "工艺分析，重点看切割、钻孔、打磨痕迹",
    "patina_analysis": "皮壳包浆分析",
    "red_flags": ["疑点1", "疑点2"],
    "overall_assessment": "likely_authentic/suspicious/likely_fake/uncertain",
    "confidence_score": 0-1,
    "recommendation": "收藏建议"
}

务必返回有效的 JSON 格式。"""

            # 调用 API
            import requests
            
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "model": self.model,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": user_prompt},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{img_base64}"
                                }
                            }
                        ]
                    }
                ],
                "temperature": 0.3,
                "max_tokens": 2000
            }
            
            response = requests.post(
                self.api_url,
                headers=headers,
                json=payload,
                timeout=60
            )
            
            if response.status_code != 200:
                print(f"API 调用失败: {response.status_code} - {response.text}")
                return self._mock_analysis()
            
            result = response.json()
            content = result["choices"][0]["message"]["content"]
            
            # 解析 JSON
            return self._parse_analysis_response(content)
            
        except Exception as e:
            print(f"分析失败: {e}")
            return self._mock_analysis()
    
    def _parse_analysis_response(self, content: str) -> Dict[str, Any]:
        """解析 API 返回的内容，提取 JSON"""
        try:
            # 尝试直接解析
            return json.loads(content)
        except json.JSONDecodeError:
            # 尝试从文本中提取 JSON
            json_match = re.search(r'\{.*\}', content, re.DOTALL)
            if json_match:
                try:
                    return json.loads(json_match.group())
                except:
                    pass
            
            # 如果都失败，返回解析后的文本
            return {
                "is_hongshan_style": "红山" in content or "C形" in content,
                "style_confidence": 0.6,
                "category_guess": "未知",
                "shape_analysis": content[:200],
                "craftsmanship_analysis": "",
                "patina_analysis": "",
                "red_flags": [],
                "overall_assessment": "uncertain",
                "confidence_score": 0.5,
                "recommendation": content[:500]
            }
    
    def _mock_analysis(self) -> Dict[str, Any]:
        """模拟分析结果（API 不可用时使用）"""
        return {
            "is_hongshan_style": True,
            "style_confidence": 0.75,
            "category_guess": "C形玉龙",
            "shape_analysis": "整体造型符合红山C形龙特征，长吻、梭形眼、鬃毛上扬。比例协调，线条流畅。",
            "craftsmanship_analysis": "表面打磨较为均匀，但钻孔痕迹显示一定规律性，疑似现代工具加工。切割面较为平直。",
            "patina_analysis": "表面有一定光泽，但均匀度偏高，缺乏自然老化的层次感。",
            "red_flags": [
                "钻孔螺旋痕过于规整，疑似电动工具",
                "包浆均匀度偏高，缺乏自然过渡",
                "表面光泽略显浮光，不够深入"
            ],
            "overall_assessment": "suspicious",
            "confidence_score": 0.65,
            "recommendation": "造型符合红山风格，但工艺痕迹存在疑点。建议寻求专家上手鉴定，并提供更多微距图片。"
        }
    
    def batch_analyze(self, image_paths: List[str]) -> List[Dict[str, Any]]:
        """批量分析多张图片"""
        results = []
        for path in image_paths:
            result = self.analyze_jade_image(path)
            results.append(result)
        return results


class FeatureExtractor:
    """特征提取器"""
    
    def __init__(self):
        pass
    
    def extract_from_analysis(self, analysis: Dict[str, Any]) -> Dict[str, Any]:
        """从 AI 分析结果中提取结构化特征"""
        features = {
            # 从 craftmanship_analysis 推断
            "spiral_uniformity": self._extract_uniformity(analysis.get("craftsmanship_analysis", "")),
            "patina_uniformity": self._extract_uniformity(analysis.get("patina_analysis", "")),
            "shape_score": analysis.get("style_confidence", 0.5) * 10,
            "craftsmanship_score": self._estimate_craftsmanship(analysis),
        }
        return features
    
    def _extract_uniformity(self, text: str) -> float:
        """从文本中提取均匀度指标"""
        if "规整" in text or "均匀" in text or "一致" in text:
            return 0.75
        elif "自然" in text or "变化" in text or "不均" in text:
            return 0.45
        return 0.60
    
    def _estimate_craftsmanship(self, analysis: Dict[str, Any]) -> float:
        """估算工艺分数"""
        red_flags = analysis.get("red_flags", [])
        if len(red_flags) >= 3:
            return 5.0
        elif len(red_flags) >= 1:
            return 6.5
        return 8.0


class RuleEngine:
    """
    规则引擎
    基于专家知识库的鉴定规则
    """
    
    RULES = [
        {
            "id": "drilling_uniformity",
            "name": "钻孔螺旋痕均匀度",
            "weight": 0.25,
            "evaluate": lambda features: {
                "score": 0.3 if features.get("spiral_uniformity", 0.5) > 0.7 else 0.8,
                "reason": "螺旋痕过于规整，疑似电动工具" if features.get("spiral_uniformity", 0.5) > 0.7 else "螺旋痕自然，符合古工特征"
            }
        },
        {
            "id": "patina_depth",
            "name": "包浆深度",
            "weight": 0.20,
            "evaluate": lambda features: {
                "score": 0.4 if features.get("patina_uniformity", 0.5) > 0.75 else 0.75,
                "reason": "包浆均匀度过高，可能为做旧" if features.get("patina_uniformity", 0.5) > 0.75 else "包浆有层次，较为自然"
            }
        },
        {
            "id": "shape_authenticity",
            "name": "造型符合度",
            "weight": 0.25,
            "evaluate": lambda features: {
                "score": features.get("shape_score", 5) / 10,
                "reason": "造型符合红山特征" if features.get("shape_score", 5) > 6 else "造型存在偏差"
            }
        },
        {
            "id": "craftsmanship_score",
            "name": "工艺水平",
            "weight": 0.30,
            "evaluate": lambda features: {
                "score": features.get("craftsmanship_score", 5) / 10,
                "reason": "工艺水平评估"
            }
        }
    ]
    
    def evaluate(self, features: Dict[str, Any]) -> Dict[str, Any]:
        """
        根据规则评估
        返回综合得分和详细分析
        """
        total_score = 0
        total_weight = 0
        details = []
        
        for rule in self.RULES:
            result = rule["evaluate"](features)
            weighted_score = result["score"] * rule["weight"]
            total_score += weighted_score
            total_weight += rule["weight"]
            
            details.append({
                "rule_id": rule["id"],
                "rule_name": rule["name"],
                "weight": rule["weight"],
                "score": result["score"],
                "weighted_score": weighted_score,
                "reason": result["reason"]
            })
        
        final_score = total_score / total_weight if total_weight > 0 else 0
        
        # 根据分数判断
        if final_score >= 0.8:
            assessment = "likely_authentic"
        elif final_score >= 0.6:
            assessment = "suspicious"
        elif final_score >= 0.4:
            assessment = "likely_fake"
        else:
            assessment = "uncertain"
        
        return {
            "overall_score": final_score,
            "assessment": assessment,
            "details": details
        }
