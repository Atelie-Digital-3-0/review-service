from uuid import UUID
from fastapi import APIRouter, HTTPException
from httpx import HTTPError, HTTPStatusError
from openai import OpenAIError

from .dependencies import SummaryServiceDep
from .schemas import GenerationResponse

router = APIRouter()


@router.get("/ia/reviews/summary/", response_model=GenerationResponse)
async def get_summaries(
    product_id: UUID, service: SummaryServiceDep
) -> GenerationResponse:
    try:
        content = await service.summary(product_id)
    except HTTPStatusError as error:
        if error.response.status_code == 404:
            raise HTTPException(
                status_code=404, detail="Produto não encontrado"
            ) from error
        raise HTTPException(
            status_code=502, detail="Não foi possível obter as avaliações no catálogo"
        ) from error
    except HTTPError as error:
        raise HTTPException(
            status_code=502, detail="Não foi possível obter as avaliações no catálogo"
        ) from error
    except OpenAIError as error:
        raise HTTPException(
            status_code=502, detail="Não foi possível gerar o resumo com o modelo de IA"
        ) from error
    return GenerationResponse(content=content)
