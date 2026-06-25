from .schemas import Message
from .providers.base import LLMProvider
from .factory import get_provider


class LLMService:
    def __init__(self, provider: LLMProvider) -> None:
        self.provider = provider

    async def generate(
        self,
        messages: list[Message]
    ) -> str:
        return await self.provider.generate(messages)

def get_llm_service() -> LLMService:
    provider = get_provider()
    service = LLMService(provider)
    return service