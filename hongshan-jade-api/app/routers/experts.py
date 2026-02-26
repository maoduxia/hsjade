from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from models import Expert

router = APIRouter()


@router.get("")
async def list_experts(
    is_verified: bool = True,
    db: Session = Depends(get_db)
):
    """获取专家列表"""
    query = db.query(Expert)
    if is_verified:
        query = query.filter(Expert.is_verified == True)
    experts = query.filter(Expert.is_active == True).all()
    return experts


@router.get("/{expert_id}")
async def get_expert(
    expert_id: str,
    db: Session = Depends(get_db)
):
    """获取专家详情"""
    expert = db.query(Expert).filter(Expert.id == expert_id).first()
    if not expert:
        raise HTTPException(status_code=404, detail="专家不存在")
    return expert
