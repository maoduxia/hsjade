from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional, List

from app.database import get_db
from schemas import (
    SearchRequest, ArtifactListResponse,
    SimilarImageRequest, SimilarImageResult
)
from services.artifact_service import ArtifactService

router = APIRouter()


@router.post("/text", response_model=ArtifactListResponse)
async def text_search(
    request: SearchRequest,
    db: Session = Depends(get_db)
):
    """文本搜索器物"""
    service = ArtifactService(db)
    return service.search_artifacts(request)


@router.get("/text", response_model=ArtifactListResponse)
async def text_search_get(
    query: Optional[str] = None,
    category: Optional[str] = None,
    material_type: Optional[str] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """文本搜索器物（GET 版本）"""
    service = ArtifactService(db)
    request = SearchRequest(
        query=query,
        category=category,
        material_type=material_type,
        page=page,
        page_size=page_size
    )
    return service.search_artifacts(request)


@router.post("/similar", response_model=List[SimilarImageResult])
async def similar_image_search(
    request: SimilarImageRequest,
    db: Session = Depends(get_db)
):
    """以图搜相似器物"""
    service = ArtifactService(db)
    return service.find_similar_images(request.image_id, request.limit)


@router.get("/similar/{image_id}", response_model=List[SimilarImageResult])
async def similar_image_search_get(
    image_id: str,
    limit: int = Query(10, ge=1, le=50),
    db: Session = Depends(get_db)
):
    """以图搜相似器物（GET 版本）"""
    service = ArtifactService(db)
    return service.find_similar_images(image_id, limit)
