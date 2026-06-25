from httpx import AsyncClient
from config import settings

CATALOG_BASE_URL = settings.CATALOG_BASE_URL

class CatalogIntegrations:
    
    async def get_reviews(self, product_id: int):
        async with AsyncClient() as client:
            try:
                response = await client.get(CATALOG_BASE_URL + f"/reviews/{product_id}")
                return response.text
            except Exception as e:
                print(e)