from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .api.routes.ai import router as ai_router
from .core.config import get_settings


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title="AIAdult API", version="1.0.0")

    # CORS
    origins = [str(o) for o in settings.CORS_ORIGINS]
    if origins:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=origins,
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )

    app.include_router(ai_router)
    return app


app = create_app()

