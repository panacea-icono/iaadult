from typing import Any, Dict, List, Optional

from ..providers.base import AIProvider


class OpenAIProvider(AIProvider):
    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        model: str = "gpt-4o-mini",
    ) -> None:
        # Lazy import to avoid hard dep at import-time in tests
        from openai import OpenAI  # type: ignore

        self.model = model
        self._client = OpenAI(api_key=api_key, base_url=base_url)

    def generate(
        self,
        prompt: str,
        system: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 256,
    ) -> Dict[str, Any]:
        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})

        resp = self._client.chat.completions.create(
            model=self.model,
            messages=messages,  # type: ignore[arg-type]
            temperature=temperature,
            max_tokens=max_tokens,
        )

        output = resp.choices[0].message.content if resp.choices else ""
        usage = {
            "prompt_tokens": getattr(resp.usage, "prompt_tokens", None),
            "completion_tokens": getattr(resp.usage, "completion_tokens", None),
            "total_tokens": getattr(resp.usage, "total_tokens", None),
        }
        return {"output": output, "model": self.model, "usage": usage}

    def models(self) -> List[str]:
        # Minimal: return configured model. Extend to list via API if needed.
        return [self.model]

    def health(self) -> Dict[str, Any]:
        return {"status": "ok", "provider": "openai", "model": self.model}

