from datetime import datetime
from sqlalchemy.orm import Session
from typing import Dict, Any, List
from uuid import uuid4
import uuid
import os

from models import Case, CaseStatus, Image
from schemas import IdentificationRequest, IdentificationResult, SimilarImageResult
from utils.ai_analyzer import ImageAnalyzer, FeatureExtractor, RuleEngine


class IdentificationService:
    def __init__(self, db: Session):
        self.db = db
        self.analyzer = ImageAnalyzer()
        self.extractor = FeatureExtractor()
        self.rule_engine = RuleEngine()
    
    def analyze(self, request: IdentificationRequest) -> Dict[str, Any]:
        """
        分析上传的玉器图片
        """
        # 获取图片路径
        image_paths = []
        for img_id in request.image_ids:
            img = self.db.query(Image).filter(Image.id == str(img_id)).first()
            if img and os.path.exists(img.file_path):
                image_paths.append(img.file_path)
        
        # 如果没有找到图片，使用模拟路径
        if not image_paths:
            image_paths = ["/tmp/mock_jade.jpg"]
        
        # 创建案例 - 修复：使用字符串ID
        case_id = str(uuid.uuid4())
        case = Case(
            id=case_id,
            status=CaseStatus.IN_REVIEW,
            image_ids=[str(img_id) for img_id in request.image_ids],
            submitter_notes=request.user_notes
        )
        self.db.add(case)
        self.db.commit()
        
        # 1. AI 分析图片（取第一张）
        ai_analysis = self.analyzer.analyze_jade_image(image_paths[0])
        
        # 2. 提取特征
        features = self.extractor.extract_from_analysis(ai_analysis)
        
        # 3. 规则引擎评估
        rule_result = self.rule_engine.evaluate(features)
        
        # 4. 整合结果
        analysis = IdentificationResult(
            is_hongshan_style=ai_analysis.get("is_hongshan_style", False),
            style_confidence=ai_analysis.get("style_confidence", 0.5),
            authenticity_assessment=rule_result["assessment"],
            overall_confidence=rule_result["overall_score"],
            shape_score=features["shape_score"],
            craftsmanship_score=features["craftsmanship_score"],
            patina_score=(1 - features["patina_uniformity"]) * 10,
            key_findings=[
                ai_analysis.get("shape_analysis", ""),
                ai_analysis.get("craftsmanship_analysis", "")
            ],
            red_flags=ai_analysis.get("red_flags", []),
            similar_artifacts=[],  # TODO: 向量检索
            recommendation=ai_analysis.get("recommendation", "建议寻求专家进一步鉴定")
        )
        
        # 更新案例结果
        case.status = CaseStatus.COMPLETED
        case.consensus_result = analysis.authenticity_assessment
        case.consensus_confidence = analysis.overall_confidence
        case.key_features = {
            "shape_score": analysis.shape_score,
            "craftsmanship_score": analysis.craftsmanship_score,
            "patina_score": analysis.patina_score,
            "rule_details": rule_result["details"],
            "ai_analysis": ai_analysis
        }
        case.red_flags = analysis.red_flags
        case.completed_at = datetime.utcnow()
        self.db.commit()
        
        return {
            "case_id": case_id,
            "analysis": analysis
        }
    
    def get_case(self, case_id: str) -> Case:
        return self.db.query(Case).filter(Case.id == case_id).first()
