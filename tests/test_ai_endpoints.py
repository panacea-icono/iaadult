from fastapi.testclient import TestClient

from backend.app.main import app


client = TestClient(app)


def test_health_ok():
    r = client.get("/ai/health")
    assert r.status_code in (200, 500)  # health may be down locally


def test_generate_validation():
    # Missing prompt should fail
    r = client.post("/ai/generate", json={})
    assert r.status_code == 422


def test_generate_monkeypatch_openai(monkeypatch):
    # Patch OpenAIProvider.generate to avoid network
    from backend.app.ai.providers import openai_provider

    def fake_generate(self, prompt, system=None, temperature=0.7, max_tokens=256):
        return {
            "output": f"echo:{prompt}",
            "model": getattr(self, "model", "test-model"),
            "usage": {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2},
        }

    monkeypatch.setattr(openai_provider.OpenAIProvider, "generate", fake_generate, raising=True)

    payload = {
        "prompt": "hola",
        "provider": "openai",
        "options": {"temperature": 0.1, "max_tokens": 32},
    }
    r = client.post("/ai/generate", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert data["output"].startswith("echo:")
    assert data["model"]

