from typing import Annotated
from .services import SummaryService
from fastapi import Depends

def get_summary_service() -> SummaryService:
    service = SummaryService()
    return service

SummaryServiceDep = Annotated[
    SummaryService,
    Depends(get_summary_service)
]