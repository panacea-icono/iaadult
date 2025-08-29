from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional


class AIProvider(ABC):
    @abstractmethod
    def generate(
        self,
        prompt: str,
        system: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 256,
    ) -> Dict[str, Any]:
        """Generate a response given a prompt.

        Returns a dict with keys: output, model, usage
        """

    @abstractmethod
    def models(self) -> List[str]:
        """Return list of available model identifiers."""

    @abstractmethod
    def health(self) -> Dict[str, Any]:
        """Basic health info for the provider."""

