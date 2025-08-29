from typing import Literal, Optional

from pydantic import BaseModel, Field


class GenerationOptions(BaseModel):
    temperature: float = Field(default=0.7, ge=0.0, le=2.0)
    max_tokens: int = Field(default=256, ge=1, le=4096)
    system: Optional[str] = None


class GenerationRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=8000)
    provider: Optional[Literal["openai", "ollama"]] = None
    options: GenerationOptions = Field(default_factory=GenerationOptions)


class GenerationResponse(BaseModel):
    output: str
    model: str
    usage: dict

