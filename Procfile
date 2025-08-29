# Web process - Frontend React
web: npm start

# Backend API process
api: cd backend && uvicorn app.main:app --host 0.0.0.0 --port $PORT

# Webhook handler process
webhook: cd webhook-handler && python main.py

# AI Service process
ai-service: cd ai-service && python main.py

# Worker process for background tasks
worker: cd backend && celery -A app.celery worker --loglevel=info

# Beat process for scheduled tasks
beat: cd backend && celery -A app.celery beat --loglevel=info

# Models service process
models: cd models-service && python main.py

# Content service process
content: cd content-service && python main.py

# Search service process
search: cd search-service && python main.py

# Analytics service process
analytics: cd analytics-service && python main.py

# Subscription service process
subscription: cd subscription-service && python main.py

# Payment service process
payment: cd payment-service && python main.py

# Notification service process
notification: cd notification-service && python main.py
