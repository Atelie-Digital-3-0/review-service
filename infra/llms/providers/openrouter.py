from openai import AsyncOpenAI

from infra.llms.schemas import Message


class OpenRouterProvider:
    def __init__(
        self,
        api_key: str,
        model: str,
    ):
        self.model = model

        self.client = AsyncOpenAI(
            api_key=api_key,
            base_url="https://openrouter.ai/api/v1",
        )

    async def generate(
        self,
        messages: list[Message],
    ) -> str:

        response = await self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": msg.role,
                    "content": msg.content,
                }
                for msg in messages
            ],
        )

        return response.choices[0].message.content or ""