from fastapi import APIRouter
from .schemas import GenerationResponse
from .dependencies import SummaryServiceDep

router = APIRouter()

@router.get("/ia/reviews/summary/")
async def get_summaries(product_id:int, service: SummaryServiceDep):
    return await service.summary(product_id)
