Backend (FastAPI) - Integración OpenAI/Ollama

Estructura
- app/main.py: crea la app, CORS y rutas
- app/core/config.py: settings via pydantic-settings
- app/api/routes/ai.py: endpoints /ai
- app/ai/providers/*: providers OpenAI y Ollama
- app/schemas/ai.py: modelos pydantic

Endpoints
- GET /ai/health: estado del proveedor
- GET /ai/models: modelos disponibles
- POST /ai/generate: { prompt, provider?, options { temperature, max_tokens, system? } }

Variables de entorno (.env)
- PROVIDER: openai | ollama (por defecto: ollama)
- OPENAI_API_KEY, OPENAI_BASE_URL (opcional), OPENAI_MODEL (p.ej. gpt-4o-mini)
- OLLAMA_BASE_URL (por defecto http://localhost:11434), OLLAMA_MODEL
- CORS_ORIGINS: URLs separadas por coma (frontend)

Arranque local
- uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

Despliegue (Heroku)
- Procfile incluye: api: cd backend && uvicorn app.main:app --host 0.0.0.0 --port $PORT
- Variables en Heroku: las mismas que .env

Pruebas
- tests/test_ai_endpoints.py incluye tests básicos; se mockea el proveedor OpenAI para evitar red.

