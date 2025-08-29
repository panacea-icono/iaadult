from fastapi import APIRouter, HTTPException

from ...ai.providers import get_provider
from ...core.config import get_settings
from ...schemas.ai import GenerationRequest, GenerationResponse


router = APIRouter(prefix="/ai", tags=["ai"])


def _build_provider_kwargs(chosen: str):
    s = get_settings()
    if chosen == "openai":
        return {
            "api_key": s.OPENAI_API_KEY,
            "base_url": str(s.OPENAI_BASE_URL) if s.OPENAI_BASE_URL else None,
            "model": s.OPENAI_MODEL,
        }
    if chosen == "ollama":
        return {"base_url": s.OLLAMA_BASE_URL, "model": s.OLLAMA_MODEL}
    return {}


@router.get("/health")
def health() -> dict:
    s = get_settings()
    try:
        chosen = (s.PROVIDER or "ollama").lower()
        provider = get_provider(chosen, **_build_provider_kwargs(chosen))
        return {"status": "ok", "provider": s.PROVIDER, **provider.health()}
    except Exception as e:  # noqa: BLE001 - surface as HTTP error
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/models")
def list_models() -> dict:
    s = get_settings()
    chosen = (s.PROVIDER or "ollama").lower()
    provider = get_provider(chosen, **_build_provider_kwargs(chosen))
    return {"models": provider.models()}


@router.post("/generate", response_model=GenerationResponse)
def generate(req: GenerationRequest) -> GenerationResponse:
    s = get_settings()
    chosen = (req.provider or s.PROVIDER or "ollama").lower()

    provider = get_provider(chosen, **_build_provider_kwargs(chosen))
    data = provider.generate(
        prompt=req.prompt,
        system=req.options.system,
        temperature=req.options.temperature,
        max_tokens=req.options.max_tokens,
    )
    return GenerationResponse(**data)
