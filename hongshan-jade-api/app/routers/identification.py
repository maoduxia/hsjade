from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from schemas import IdentificationRequest, IdentificationResponse
from services.identification_service import IdentificationService

router = APIRouter()


@router.post("/analyze", response_model=IdentificationResponse)
async def analyze_artifact(
    request: IdentificationRequest,
    db: Session = Depends(get_db)
):
    """
    分析上传的玉器图片，提供红山风格鉴定意见
    
    - 判断是否为红山风格
    - 评估各维度可信度
    - 提供相似器物参考
    - 给出收藏建议
    """
    service = IdentificationService(db)
    result = service.analyze(request)
    
    return IdentificationResponse(
        success=True,
        case_id=str(result["case_id"]),
        result=result["analysis"]
    )


@router.get("/cases/{case_id}")
async def get_case_result(
    case_id: str,
    db: Session = Depends(get_db)
):
    """获取鉴定案例详情"""
    service = IdentificationService(db)
    case = service.get_case(case_id)
    if not case:
        raise HTTPException(status_code=404, detail="案例不存在")
    return case
