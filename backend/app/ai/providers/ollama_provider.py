from typing import Any, Dict, List

import httpx

from ..providers.base import AIProvider


class OllamaProvider(AIProvider):
    def __init__(self, base_url: str = "http://localhost:11434", model: str = "llama3.1:8b") -> None:
        self.base_url = base_url.rstrip("/")
        self.model = model

    def generate(self, prompt: str, system: str | None = None, temperature: float = 0.7, max_tokens: int = 256) -> Dict[str, Any]:
        # Non-stream simple call to /api/generate
        payload: Dict[str, Any] = {
            "model": self.model,
            "prompt": prompt if not system else f"[SYSTEM]\n{system}\n[USER]\n{prompt}",
            "stream": False,
            "options": {"temperature": temperature, "num_predict": max_tokens},
        }
        with httpx.Client(base_url=self.base_url, timeout=60) as client:
            r = client.post("/api/generate", json=payload)
            r.raise_for_status()
            data = r.json()
        output = data.get("response", "")
        usage = {"prompt_tokens": None, "completion_tokens": None, "total_tokens": None}
        return {"output": output, "model": self.model, "usage": usage}

    def models(self) -> List[str]:
        try:
            with httpx.Client(base_url=self.base_url, timeout=10) as client:
                r = client.get("/api/tags")
                r.raise_for_status()
                data = r.json()
            return [m.get("name", "") for m in data.get("models", []) if m.get("name")]
        except Exception:
            return [self.model]

    def health(self) -> Dict[str, Any]:
        try:
            with httpx.Client(base_url=self.base_url, timeout=3) as client:
                r = client.get("/")
                ok = r.status_code == 200
        except Exception:
            ok = False
        return {"status": "ok" if ok else "down", "provider": "ollama", "model": self.model}

