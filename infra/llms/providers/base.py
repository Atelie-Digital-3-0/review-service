from typing import Protocol

from infra.llms.schemas import Message

class LLMProvider(Protocol):
    async def generate(
        self,
        messages: list[Message]
    ) -> str:
        ...