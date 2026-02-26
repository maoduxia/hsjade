from sqlalchemy.orm import Session
from typing import List, Optional
from uuid import UUID
import uuid

from models import Artifact, Image, Feature, AuthenticityStatus
from schemas import (
    ArtifactCreate, ArtifactUpdate, SearchRequest,
    ArtifactResponse, ArtifactListResponse, ArtifactDetailResponse,
    ImageUploadResponse, FeatureCreate
)


class ArtifactService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_artifacts(
        self,
        category=None,
        material_type=None,
        status=None,
        page=1,
        page_size=20
    ) -> ArtifactListResponse:
        query = self.db.query(Artifact)
        
        if category:
            query = query.filter(Artifact.category == category)
        if material_type:
            query = query.filter(Artifact.material_type == material_type)
        if status:
            query = query.filter(Artifact.authenticity_status == status)
        
        total = query.count()
        artifacts = query.offset((page - 1) * page_size).limit(page_size).all()
        
        # 添加图片数量
        result_items = []
        for a in artifacts:
            item = ArtifactResponse.model_validate(a)
            item.image_count = len(a.images)
            result_items.append(item)
        
        return ArtifactListResponse(
            total=total,
            page=page,
            page_size=page_size,
            pages=(total + page_size - 1) // page_size,
            items=result_items
        )
    
    def get_artifact_by_id(self, artifact_id: UUID) -> Optional[ArtifactDetailResponse]:
        artifact = self.db.query(Artifact).filter(Artifact.id == artifact_id).first()
        if not artifact:
            return None
        
        result = ArtifactDetailResponse.model_validate(artifact)
        result.image_count = len(artifact.images)
        return result
    
    def create_artifact(self, data: ArtifactCreate) -> Artifact:
        artifact = Artifact(
            id=uuid.uuid4(),
            **data.model_dump(exclude_unset=True)
        )
        self.db.add(artifact)
        self.db.commit()
        self.db.refresh(artifact)
        return artifact
    
    def update_artifact(self, artifact_id: UUID, data: ArtifactUpdate) -> Optional[Artifact]:
        artifact = self.db.query(Artifact).filter(Artifact.id == artifact_id).first()
        if not artifact:
            return None
        
        update_data = data.model_dump(exclude_unset=True, exclude_none=True)
        for key, value in update_data.items():
            setattr(artifact, key, value)
        
        self.db.commit()
        self.db.refresh(artifact)
        return artifact
    
    def delete_artifact(self, artifact_id: UUID) -> bool:
        artifact = self.db.query(Artifact).filter(Artifact.id == artifact_id).first()
        if not artifact:
            return False
        
        self.db.delete(artifact)
        self.db.commit()
        return True
    
    def upload_image(self, artifact_id: UUID, file, image_type: str) -> Optional[ImageUploadResponse]:
        artifact = self.db.query(Artifact).filter(Artifact.id == artifact_id).first()
        if not artifact:
            return None
        
        # TODO: 实际文件存储逻辑
        image = Image(
            id=uuid.uuid4(),
            artifact_id=artifact_id,
            image_type=image_type,
            file_name=file.filename,
            file_path=f"/uploads/{artifact_id}/{file.filename}",
            mime_type=file.content_type
        )
        self.db.add(image)
        self.db.commit()
        
        return ImageUploadResponse(
            success=True,
            image_id=image.id,
            file_path=image.file_path
        )
    
    def get_artifact_images(self, artifact_id: UUID) -> List[Image]:
        return self.db.query(Image).filter(Image.artifact_id == artifact_id).all()
    
    def create_feature(self, artifact_id: UUID, data: FeatureCreate) -> Optional[Feature]:
        artifact = self.db.query(Artifact).filter(Artifact.id == artifact_id).first()
        if not artifact:
            return None
        
        # 检查是否已存在特征
        existing = self.db.query(Feature).filter(Feature.artifact_id == artifact_id).first()
        if existing:
            # 更新现有特征
            update_data = data.model_dump(exclude_unset=True, exclude_none=True)
            for key, value in update_data.items():
                setattr(existing, key, value)
            self.db.commit()
            self.db.refresh(existing)
            return existing
        
        # 创建新特征
        feature = Feature(
            id=uuid.uuid4(),
            artifact_id=artifact_id,
            **data.model_dump(exclude_unset=True)
        )
        self.db.add(feature)
        self.db.commit()
        self.db.refresh(feature)
        return feature
    
    def get_feature(self, artifact_id: UUID) -> Optional[Feature]:
        return self.db.query(Feature).filter(Feature.artifact_id == artifact_id).first()
    
    def search_artifacts(self, request: SearchRequest) -> ArtifactListResponse:
        query = self.db.query(Artifact)
        
        if request.query:
            # 简单文本搜索
            search = f"%{request.query}%"
            query = query.filter(
                Artifact.name.ilike(search) |
                Artifact.description.ilike(search) |
                Artifact.excavation_site.ilike(search)
            )
        
        if request.category:
            query = query.filter(Artifact.category == request.category)
        if request.material_type:
            query = query.filter(Artifact.material_type == request.material_type)
        if request.authenticity_status:
            query = query.filter(Artifact.authenticity_status == request.authenticity_status)
        
        total = query.count()
        artifacts = query.offset((request.page - 1) * request.page_size).limit(request.page_size).all()
        
        result_items = []
        for a in artifacts:
            item = ArtifactResponse.model_validate(a)
            item.image_count = len(a.images)
            result_items.append(item)
        
        return ArtifactListResponse(
            total=total,
            page=request.page,
            page_size=request.page_size,
            pages=(total + request.page_size - 1) // request.page_size,
            items=result_items
        )
    
    def find_similar_images(self, image_id: UUID, limit: int = 10) -> List[dict]:
        # TODO: 实现向量相似度搜索
        # 目前返回空列表
        return []
