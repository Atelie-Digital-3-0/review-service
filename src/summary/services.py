from uuid import UUID
from infra.llms.services import get_llm_service
from .integrations.catalog import CatalogIntegrations
from infra.llms.schemas import Message
from json import dumps
from pathlib import Path


class SummaryService:
    def __init__(self) -> None:
        self.llm_service = get_llm_service()
        self.catalog_integrations = CatalogIntegrations()

    async def summary(self, product_id: UUID):
        reviews = await self.catalog_integrations.get_reviews(product_id)
        messages = [
            Message(
                role="system",
                content=Path("src/summary/prompts/summary.txt").read_text(
                    encoding="utf-8"
                ),
            ),
            Message(role="user", content=dumps(reviews)),
        ]

        return await self.llm_service.generate(messages=messages)
