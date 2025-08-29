# AIAdult Platform - Procfile para Heroku
# Servicios esenciales sin dependencias pesadas de IA

# Frontend (React)
web: npm start

# Backend API básico
api: gunicorn backend.app.main:app -w 2 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:$PORT

# Worker básico para tareas en segundo plano
worker: celery -A backend.app.celery_app worker --loglevel=info

# Beat para tareas programadas
beat: celery -A backend.app.celery_app beat --loglevel=info
