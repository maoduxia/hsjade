from datetime import datetime
from enum import Enum as PyEnum
from typing import Optional, List
import uuid

from sqlalchemy import (
    Column, String, Integer, Float, Boolean, Text, DateTime, 
    ForeignKey, JSON, ARRAY, Enum, Index
)
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from sqlalchemy.orm import relationship

from app.database import Base


# SQLite 兼容：如果不用 PostgreSQL，使用普通字符串存储 UUID
def get_uuid_column():
    from app.config import get_settings
    settings = get_settings()
    if settings.DATABASE_URL.startswith("sqlite"):
        return Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    else:
        return Column(PGUUID(as_uuid=True), primary_key=True, default=uuid.uuid4)


def get_foreign_key(column_ref):
    from app.config import get_settings
    settings = get_settings()
    if settings.DATABASE_URL.startswith("sqlite"):
        return Column(String(36), ForeignKey(column_ref, ondelete="CASCADE"), nullable=False)
    else:
        return Column(PGUUID(as_uuid=True), ForeignKey(column_ref, ondelete="CASCADE"), nullable=False)


class AuthenticityStatus(str, PyEnum):
    CONFIRMED = "confirmed"      # 博物馆/考古确认的真品
    AUTHENTIC = "authentic"      # 专家鉴定为真
    SUSPECTED = "suspected"      # 存疑
    FAKE = "fake"                # 仿品
    UNKNOWN = "unknown"          # 未知


class ArtifactCategory(str, PyEnum):
    DRAGON_C = "c_dragon"                    # C形龙
    DRAGON_PIG = "pig_dragon"                # 玉猪龙
    CLOUD_HOOK = "cloud_hook"                # 勾云形器
    TUBE_OBLIQUE = "oblique_tube"            # 斜口筒形器
    BI_DISC = "bi_disc"                      # 玉璧
    DOUBLE_BI = "double_bi"                  # 双联璧
    TRIPLE_BI = "triple_bi"                  # 三联璧
    BIRD = "bird"                            # 玉鸟
    TURTLE = "turtle"                        # 玉龟
    CICADA = "cicada"                        # 玉蝉
    ORNAMENT = "ornament"                    # 饰件
    TOOL = "tool"                            # 工具
    OTHER = "other"                          # 其他


class MaterialType(str, PyEnum):
    NEPHRITE = "nephrite"                    # 透闪石软玉（河磨玉）
    SERPENTINE = "serpentine"                # 蛇纹石
    AGATE = "agate"                          # 玛瑙
    CHALCEDONY = "chalcedony"                # 玉髓
    OTHER = "other"                          # 其他


class Artifact(Base):
    __tablename__ = "artifacts"
    
    id = get_uuid_column()
    
    # 基础信息
    name = Column(String(200), nullable=False, comment="器物名称")
    category = Column(Enum(ArtifactCategory), nullable=False, comment="器类")
    description = Column(Text, comment="详细描述")
    
    # 来源信息
    current_location = Column(String(300), comment="现藏地")
    excavation_site = Column(String(300), comment="出土地点")
    excavation_year = Column(Integer, comment="出土年份")
    
    # 尺寸规格
    length_mm = Column(Integer, comment="长度(mm)")
    width_mm = Column(Integer, comment="宽度(mm)")
    thickness_mm = Column(Integer, comment="厚度(mm)")
    weight_g = Column(Integer, comment="重量(g)")
    
    # 材质信息
    material_type = Column(Enum(MaterialType), comment="材质类型")
    material_color = Column(String(50), comment="玉色")
    has_stone_skin = Column(Boolean, comment="是否有石皮")
    stone_skin_color = Column(String(50), comment="石皮颜色")
    
    # 鉴定状态
    authenticity_status = Column(Enum(AuthenticityStatus), default=AuthenticityStatus.UNKNOWN, comment="鉴定状态")
    confidence_score = Column(Float, comment="可信度 0-1")
    
    # 元数据
    data_source = Column(String(200), comment="数据来源")
    source_url = Column(String(500), comment="来源链接")
    bibliography = Column(JSON, comment="参考文献")
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 关系
    images = relationship("Image", back_populates="artifact", cascade="all, delete-orphan")
    features = relationship("Feature", back_populates="artifact", uselist=False, cascade="all, delete-orphan")


class ImageType(str, PyEnum):
    OVERALL = "overall"              # 整体
    FRONT = "front"                  # 正面
    BACK = "back"                    # 背面
    SIDE = "side"                    # 侧面
    TOP = "top"                      # 顶部
    BOTTOM = "bottom"                # 底部
    MACRO = "macro"                  # 微距
    HOLE = "hole"                    # 孔道
    SECTION = "section"              # 截面
    DETAIL = "detail"                # 细节


class Image(Base):
    __tablename__ = "images"
    
    id = get_uuid_column()
    artifact_id = get_foreign_key("artifacts.id")
    
    # 图片类型
    image_type = Column(Enum(ImageType), nullable=False, comment="图片类型")
    angle = Column(String(50), comment="拍摄角度")
    lighting = Column(String(100), comment="光源类型")
    magnification = Column(Float, comment="放大倍数")
    
    # 文件信息
    file_name = Column(String(300), nullable=False)
    file_path = Column(String(500), nullable=False)
    file_size = Column(Integer, comment="文件大小(bytes)")
    mime_type = Column(String(50))
    
    # 向量嵌入（SQLite 用 JSON 存储，PostgreSQL 用 VECTOR）
    embedding = Column(JSON, comment="图片向量")
    
    # 标注信息
    annotations = Column(JSON, comment="标注信息")
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # 关系
    artifact = relationship("Artifact", back_populates="images")


class CuttingMethod(str, PyEnum):
    SLICE_CUT = "slice_cut"          # 片切割
    SAND_ROPE = "sand_rope"          # 砂绳切割
    UNKNOWN = "unknown"


class DrillingMethod(str, PyEnum):
    SOLID_DRILL = "solid_drill"      # 桯钻
    TUBE_DRILL = "tube_drill"        # 管钻
    UNKNOWN = "unknown"


class Feature(Base):
    """器物特征表（核心鉴定点）"""
    __tablename__ = "features"
    
    id = get_uuid_column()
    artifact_id = Column(String(36), ForeignKey("artifacts.id", ondelete="CASCADE"), nullable=False, unique=True)
    
    # 工艺痕迹
    cutting_method = Column(Enum(CuttingMethod), comment="切割方式")
    cutting_marks_description = Column(Text, comment="切割痕迹描述")
    
    drilling_method = Column(Enum(DrillingMethod), comment="钻孔方式")
    drilling_marks_description = Column(Text, comment="钻孔痕迹描述")
    spiral_uniformity = Column(Float, comment="螺旋痕均匀度 0-1")
    spiral_depth_variation = Column(Float, comment="螺旋痕深浅变化 0-1")
    has_core_mark = Column(Boolean, comment="是否有芯痕")
    
    polishing_quality = Column(String(100), comment="打磨质量")
    polishing_marks = Column(Text, comment="打磨痕迹描述")
    
    hollowing_marks = Column(Text, comment="镂空痕迹描述")
    
    # 皮壳包浆
    patina_description = Column(Text, comment="包浆描述")
    patina_depth = Column(String(50), comment="包浆深度：表面浮光/浅层/深入玉质")
    patina_uniformity = Column(Float, comment="包浆均匀度 0-1")
    
    # 沁色
    color_penetration = Column(JSON, comment="沁色分布：位置、颜色、深度")
    has_earth_penetration = Column(Boolean, comment="是否有土沁")
    has_water_penetration = Column(Boolean, comment="是否有水沁")
    has_calcification = Column(Boolean, comment="是否钙化")
    calcification_description = Column(Text, comment="钙化描述")
    
    # 造型评价
    shape_score = Column(Integer, comment="造型准确度 1-10")
    craftsmanship_score = Column(Integer, comment="工艺水平 1-10")
    aesthetic_score = Column(Integer, comment="美学价值 1-10")
    
    # 专家评语
    expert_notes = Column(Text, comment="专家评语")
    expert_id = Column(String(36), ForeignKey("experts.id"), comment="评价专家")
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 关系
    artifact = relationship("Artifact", back_populates="features")
    expert = relationship("Expert")


class Expert(Base):
    __tablename__ = "experts"
    
    id = get_uuid_column()
    
    # 基本信息
    name = Column(String(100), nullable=False)
    title = Column(String(200), comment="职称/头衔")
    institution = Column(String(200), comment="所属机构")
    specialty = Column(String(300), comment="专长领域")
    bio = Column(Text, comment="简介")
    
    # 信誉体系
    total_reviews = Column(Integer, default=0, comment="总鉴定数")
    accuracy_rate = Column(Float, comment="准确率")
    reputation_score = Column(Float, default=0.5, comment="信誉分 0-1")
    
    # 状态
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False, comment="是否认证专家")
    joined_at = Column(DateTime, default=datetime.utcnow)
    
    # 认证信息
    email = Column(String(200))
    phone = Column(String(50))


class CaseStatus(str, PyEnum):
    PENDING = "pending"              # 待鉴定
    IN_REVIEW = "in_review"          # 鉴定中
    COMPLETED = "completed"          # 已完成
    CLOSED = "closed"                # 已关闭


class Case(Base):
    """鉴定案例表"""
    __tablename__ = "cases"
    
    id = get_uuid_column()
    
    # 案例类型
    case_type = Column(String(50), comment="案例类型：真品/高仿/低仿/存疑")
    status = Column(Enum(CaseStatus), default=CaseStatus.PENDING)
    
    # 提交信息
    submitter_id = Column(String(100), comment="提交者ID")
    submitter_notes = Column(Text, comment="提交者描述")
    
    # 图片（JSON 数组存储图片ID）
    image_ids = Column(JSON)
    
    # 专家鉴定
    expert_reviews = Column(JSON, comment="专家评分详情")
    consensus_result = Column(String(50), comment="共识结果")
    consensus_confidence = Column(Float, comment="共识可信度")
    
    # 关键鉴定点
    key_features = Column(JSON, comment="关键特征分析")
    red_flags = Column(JSON, comment="疑点列表")
    
    # 学习价值
    teaching_value = Column(Integer, comment="教学价值 1-10")
    is_public = Column(Boolean, default=False)
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime)
