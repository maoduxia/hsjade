from datetime import datetime
from typing import Optional, List
from enum import Enum
from uuid import UUID

from pydantic import BaseModel, Field


# ==================== 通用模型 ====================

class ResponseBase(BaseModel):
    success: bool = True
    message: Optional[str] = None


class PaginatedResponse(BaseModel):
    total: int
    page: int
    page_size: int
    pages: int


# ==================== 枚举类型 ====================

class AuthenticityStatus(str, Enum):
    CONFIRMED = "confirmed"
    AUTHENTIC = "authentic"
    SUSPECTED = "suspected"
    FAKE = "fake"
    UNKNOWN = "unknown"


class ArtifactCategory(str, Enum):
    DRAGON_C = "c_dragon"
    DRAGON_PIG = "pig_dragon"
    CLOUD_HOOK = "cloud_hook"
    TUBE_OBLIQUE = "oblique_tube"
    BI_DISC = "bi_disc"
    DOUBLE_BI = "double_bi"
    TRIPLE_BI = "triple_bi"
    BIRD = "bird"
    TURTLE = "turtle"
    CICADA = "cicada"
    ORNAMENT = "ornament"
    TOOL = "tool"
    OTHER = "other"


class MaterialType(str, Enum):
    NEPHRITE = "nephrite"
    SERPENTINE = "serpentine"
    AGATE = "agate"
    CHALCEDONY = "chalcedony"
    OTHER = "other"


class ImageType(str, Enum):
    OVERALL = "overall"
    FRONT = "front"
    BACK = "back"
    SIDE = "side"
    TOP = "top"
    BOTTOM = "bottom"
    MACRO = "macro"
    HOLE = "hole"
    SECTION = "section"
    DETAIL = "detail"


# ==================== 器物模型 ====================

class ArtifactBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    category: ArtifactCategory
    description: Optional[str] = None
    
    current_location: Optional[str] = None
    excavation_site: Optional[str] = None
    excavation_year: Optional[int] = None
    
    length_mm: Optional[int] = Field(None, ge=0)
    width_mm: Optional[int] = Field(None, ge=0)
    thickness_mm: Optional[int] = Field(None, ge=0)
    weight_g: Optional[int] = Field(None, ge=0)
    
    material_type: Optional[MaterialType] = None
    material_color: Optional[str] = None
    has_stone_skin: Optional[bool] = None
    stone_skin_color: Optional[str] = None
    
    authenticity_status: AuthenticityStatus = AuthenticityStatus.UNKNOWN
    confidence_score: Optional[float] = Field(None, ge=0, le=1)
    
    data_source: Optional[str] = None
    source_url: Optional[str] = None
    bibliography: Optional[List[str]] = None


class ArtifactCreate(ArtifactBase):
    pass


class ArtifactUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    category: Optional[ArtifactCategory] = None
    description: Optional[str] = None
    current_location: Optional[str] = None
    excavation_site: Optional[str] = None
    excavation_year: Optional[int] = None
    length_mm: Optional[int] = Field(None, ge=0)
    width_mm: Optional[int] = Field(None, ge=0)
    thickness_mm: Optional[int] = Field(None, ge=0)
    weight_g: Optional[int] = Field(None, ge=0)
    material_type: Optional[MaterialType] = None
    material_color: Optional[str] = None
    has_stone_skin: Optional[bool] = None
    stone_skin_color: Optional[str] = None
    authenticity_status: Optional[AuthenticityStatus] = None
    confidence_score: Optional[float] = Field(None, ge=0, le=1)
    data_source: Optional[str] = None
    source_url: Optional[str] = None
    bibliography: Optional[List[str]] = None


class ArtifactResponse(ArtifactBase):
    id: str
    created_at: datetime
    updated_at: datetime
    image_count: Optional[int] = 0
    
    class Config:
        from_attributes = True


class ArtifactListResponse(PaginatedResponse):
    items: List[ArtifactResponse]


class ArtifactDetailResponse(ArtifactResponse):
    features: Optional['FeatureResponse'] = None
    images: List['ImageResponse'] = []


# ==================== 图片模型 ====================

class ImageResponse(BaseModel):
    id: str
    image_type: ImageType
    angle: Optional[str] = None
    lighting: Optional[str] = None
    magnification: Optional[float] = None
    file_path: str
    mime_type: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True


class ImageUploadResponse(ResponseBase):
    image_id: str
    file_path: str


# ==================== 特征模型 ====================

class CuttingMethod(str, Enum):
    SLICE_CUT = "slice_cut"
    SAND_ROPE = "sand_rope"
    UNKNOWN = "unknown"


class DrillingMethod(str, Enum):
    SOLID_DRILL = "solid_drill"
    TUBE_DRILL = "tube_drill"
    UNKNOWN = "unknown"


class ColorPenetration(BaseModel):
    location: str
    color: str
    depth: str
    description: Optional[str] = None


class FeatureBase(BaseModel):
    cutting_method: Optional[CuttingMethod] = None
    cutting_marks_description: Optional[str] = None
    drilling_method: Optional[DrillingMethod] = None
    drilling_marks_description: Optional[str] = None
    spiral_uniformity: Optional[float] = Field(None, ge=0, le=1)
    spiral_depth_variation: Optional[float] = Field(None, ge=0, le=1)
    has_core_mark: Optional[bool] = None
    polishing_quality: Optional[str] = None
    polishing_marks: Optional[str] = None
    hollowing_marks: Optional[str] = None
    patina_description: Optional[str] = None
    patina_depth: Optional[str] = None
    patina_uniformity: Optional[float] = Field(None, ge=0, le=1)
    color_penetration: Optional[List[ColorPenetration]] = None
    has_earth_penetration: Optional[bool] = None
    has_water_penetration: Optional[bool] = None
    has_calcification: Optional[bool] = None
    calcification_description: Optional[str] = None
    shape_score: Optional[int] = Field(None, ge=1, le=10)
    craftsmanship_score: Optional[int] = Field(None, ge=1, le=10)
    aesthetic_score: Optional[int] = Field(None, ge=1, le=10)
    expert_notes: Optional[str] = None


class FeatureCreate(FeatureBase):
    pass


class FeatureResponse(FeatureBase):
    id: str
    expert_id: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ==================== 搜索模型 ====================

class SearchRequest(BaseModel):
    query: Optional[str] = None
    category: Optional[ArtifactCategory] = None
    material_type: Optional[MaterialType] = None
    authenticity_status: Optional[AuthenticityStatus] = None
    has_images: Optional[bool] = None
    page: int = Field(1, ge=1)
    page_size: int = Field(20, ge=1, le=100)


class SimilarImageRequest(BaseModel):
    image_id: str
    limit: int = Field(10, ge=1, le=50)


class SimilarImageResult(BaseModel):
    artifact_id: str
    image_id: str
    similarity_score: float
    image_type: ImageType
    file_path: str


# ==================== 鉴定模型 ====================

class IdentificationRequest(BaseModel):
    image_ids: List[str] = Field(..., min_length=1, max_length=10)
    description: Optional[str] = None
    user_notes: Optional[str] = None


class IdentificationResult(BaseModel):
    is_hongshan_style: bool
    style_confidence: float
    authenticity_assessment: str
    overall_confidence: float
    
    shape_score: Optional[float] = None
    craftsmanship_score: Optional[float] = None
    patina_score: Optional[float] = None
    
    key_findings: List[str]
    red_flags: List[str]
    
    similar_artifacts: List[SimilarImageResult]
    
    recommendation: str


class IdentificationResponse(ResponseBase):
    case_id: str
    result: IdentificationResult
