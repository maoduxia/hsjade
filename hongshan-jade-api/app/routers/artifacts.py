from fastapi import APIRouter, Depends, HTTPException, Query, UploadFile, File
from sqlalchemy.orm import Session
from typing import List, Optional
from uuid import UUID

from app.database import get_db
from models import Artifact, Image, Feature, AuthenticityStatus, ArtifactCategory, MaterialType
from schemas import (
    ArtifactCreate, ArtifactUpdate, ArtifactResponse, ArtifactDetailResponse,
    ArtifactListResponse, ImageUploadResponse, FeatureCreate, FeatureResponse
)
from services.artifact_service import ArtifactService

router = APIRouter()


@router.get("", response_model=ArtifactListResponse)
async def list_artifacts(
    category: Optional[ArtifactCategory] = None,
    material_type: Optional[MaterialType] = None,
    status: Optional[AuthenticityStatus] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """获取器物列表"""
    service = ArtifactService(db)
    return service.get_artifacts(
        category=category,
        material_type=material_type,
        status=status,
        page=page,
        page_size=page_size
    )


@router.get("/{artifact_id}", response_model=ArtifactDetailResponse)
async def get_artifact(
    artifact_id: str,
    db: Session = Depends(get_db)
):
    """获取器物详情"""
    service = ArtifactService(db)
    artifact = service.get_artifact_by_id(artifact_id)
    if not artifact:
        raise HTTPException(status_code=404, detail="器物不存在")
    return artifact


@router.post("", response_model=ArtifactResponse, status_code=201)
async def create_artifact(
    data: ArtifactCreate,
    db: Session = Depends(get_db)
):
    """创建器物档案"""
    service = ArtifactService(db)
    return service.create_artifact(data)


@router.put("/{artifact_id}", response_model=ArtifactResponse)
async def update_artifact(
    artifact_id: str,
    data: ArtifactUpdate,
    db: Session = Depends(get_db)
):
    """更新器物信息"""
    service = ArtifactService(db)
    artifact = service.update_artifact(artifact_id, data)
    if not artifact:
        raise HTTPException(status_code=404, detail="器物不存在")
    return artifact


@router.delete("/{artifact_id}", status_code=204)
async def delete_artifact(
    artifact_id: str,
    db: Session = Depends(get_db)
):
    """删除器物"""
    service = ArtifactService(db)
    success = service.delete_artifact(artifact_id)
    if not success:
        raise HTTPException(status_code=404, detail="器物不存在")
    return None


@router.post("/{artifact_id}/images", response_model=ImageUploadResponse)
async def upload_image(
    artifact_id: str,
    file: UploadFile = File(...),
    image_type: str = "overall",
    db: Session = Depends(get_db)
):
    """上传器物图片"""
    service = ArtifactService(db)
    result = service.upload_image(artifact_id, file, image_type)
    if not result:
        raise HTTPException(status_code=404, detail="器物不存在")
    return result


@router.get("/{artifact_id}/images")
async def list_images(
    artifact_id: str,
    db: Session = Depends(get_db)
):
    """获取器物图片列表"""
    service = ArtifactService(db)
    return service.get_artifact_images(artifact_id)


@router.post("/{artifact_id}/features", response_model=FeatureResponse)
async def create_features(
    artifact_id: str,
    data: FeatureCreate,
    db: Session = Depends(get_db)
):
    """添加器物特征"""
    service = ArtifactService(db)
    feature = service.create_feature(artifact_id, data)
    if not feature:
        raise HTTPException(status_code=404, detail="器物不存在")
    return feature


@router.get("/{artifact_id}/features", response_model=FeatureResponse)
async def get_features(
    artifact_id: str,
    db: Session = Depends(get_db)
):
    """获取器物特征"""
    service = ArtifactService(db)
    feature = service.get_feature(artifact_id)
    if not feature:
        raise HTTPException(status_code=404, detail="特征不存在")
    return feature
