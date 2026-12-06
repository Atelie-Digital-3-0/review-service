from uuid import UUID

from httpx import AsyncClient

from config import settings

CATALOG_BASE_URL = settings.CATALOG_BASE_URL


class CatalogIntegrations:
    async def get_reviews(self, product_id: UUID):
        async with AsyncClient() as client:
            response = await client.get(CATALOG_BASE_URL + f"/reviews/{product_id}")
            response.raise_for_status()
            return response.json()
