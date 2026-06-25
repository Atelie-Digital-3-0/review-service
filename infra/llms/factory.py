from config import settings

from .providers.openrouter import OpenRouterProvider


def get_provider():
    return OpenRouterProvider(
        api_key=settings.OPENROUTER_API_KEY,
        model=settings.OPENROUTER_MODEL,
    )