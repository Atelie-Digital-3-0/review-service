from pydantic import BaseModel

class GenerationResponse(BaseModel):
    content: str