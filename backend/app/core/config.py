from functools import lru_cache
from typing import List, Optional

from pydantic import AnyHttpUrl, Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Provider selection: 'openai' or 'ollama'
    PROVIDER: str = Field(default="ollama")

    # OpenAI
    OPENAI_API_KEY: Optional[str] = None
    OPENAI_BASE_URL: Optional[AnyHttpUrl] = None
    OPENAI_MODEL: str = Field(default="gpt-4o-mini")

    # Ollama
    OLLAMA_BASE_URL: str = Field(default="http://localhost:11434")
    OLLAMA_MODEL: str = Field(default="llama3.1:8b")

    # API
    CORS_ORIGINS: List[AnyHttpUrl] = Field(default_factory=lambda: [])

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    return Settings()

