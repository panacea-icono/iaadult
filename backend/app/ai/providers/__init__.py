from typing import Literal

from .base import AIProvider
from .openai_provider import OpenAIProvider
from .ollama_provider import OllamaProvider

ProviderName = Literal["openai", "ollama"]


def get_provider(name: ProviderName, **kwargs) -> AIProvider:
    if name == "openai":
        return OpenAIProvider(**kwargs)
    if name == "ollama":
        return OllamaProvider(**kwargs)
    raise ValueError(f"Proveedor no soportado: {name}")

