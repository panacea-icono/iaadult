# Guía de Despliegue - AIAdult Platform

## 🚀 Despliegue Completo con Docker, Heroku, GitHub y Hugging Face

### 📋 Prerrequisitos

- Docker y Docker Compose instalados
- Cuenta de Heroku
- Cuenta de GitHub
- Cuenta de Hugging Face
- Node.js 18+ y npm
- Python 3.9+ y Poetry
- AlgoKit para blockchain

### 🐳 Despliegue Local con Docker

#### 1. Construir y ejecutar todos los servicios

```bash
# Construir todas las imágenes
docker-compose build

# Ejecutar todos los servicios
docker-compose up -d

# Ver logs
docker-compose logs -f
```

#### 2. Verificar servicios

```bash
# Frontend: http://localhost:3000
# Backend: http://localhost:8000
# AI Service: http://localhost:8002
# Grafana: http://localhost:3001 (admin/admin)
# Prometheus: http://localhost:9090
# Elasticsearch: http://localhost:9200
# Kibana: http://localhost:5601
```

### ☁️ Despliegue en Heroku

#### 1. Configurar Heroku CLI

```bash
# Instalar Heroku CLI
brew install heroku/brew/heroku

# Login
heroku login

# Crear aplicación
heroku create aiadult-platform

# Configurar variables de entorno
heroku config:set NODE_ENV=production
heroku config:set JWT_SECRET=your_jwt_secret_here
heroku config:set DATABASE_URL=your_postgresql_url
heroku config:set REDIS_URL=your_redis_url
```

#### 2. Desplegar aplicación

```bash
# Desplegar frontend
git push heroku main

# Escalar dynos
heroku ps:scale web=1 worker=1 ai-service=1

# Ver logs
heroku logs --tail
```

### 🔄 CI/CD con GitHub Actions

#### 1. Configurar secrets en GitHub

```bash
# Ir a Settings > Secrets and variables > Actions
# Agregar los siguientes secrets:

HEROKU_API_KEY=your_heroku_api_key
HEROKU_APP_NAME=aiadult-platform
HEROKU_EMAIL=your_email@example.com
REACT_APP_API_URL=https://your-app.herokuapp.com/api
REACT_APP_WEBHOOK_URL=https://your-app.herokuapp.com/webhooks
```

#### 2. Configurar webhook de Heroku

```bash
# En Heroku, ir a Deploy > GitHub
# Conectar repositorio y habilitar auto-deploy
```

### 🤗 Integración con Hugging Face

#### 1. Configurar token de HF

```bash
# Editar huggingface-config.json
# Cambiar "hf_your_token_here" por tu token real
```

#### 2. Gestionar modelos personalizados

```bash
# Escanear modelos
python scripts/manage-custom-models.py --action scan

# Generar metadatos
python scripts/manage-custom-models.py --action metadata

# Verificar salud
python scripts/manage-custom-models.py --action health

# Integrar con AIAdult
python scripts/manage-custom-models.py --action integrate
```

#### 3. Subir modelos a HF

```bash
# Subir modelo específico
python scripts/manage-custom-models.py --action upload --model kuchiuya_2000_lora_f32.ckpt --repo aiadult-kuchiuya-model
```

### 🔧 Configuración de Servicios

#### 1. Servicio de IA

```bash
# El servicio de IA está configurado para usar tus modelos personalizados
# Ubicación: /Users/kuchimac/MisModelos
# Configuración: ai-service/config/custom-models.json
```

#### 2. Base de datos

```bash
# PostgreSQL se inicializa automáticamente
# Redis para cache y sesiones
# Elasticsearch para búsqueda
```

#### 3. Monitoreo

```bash
# Prometheus para métricas
# Grafana para dashboards
# Logs centralizados
```

### 📊 Monitoreo y Métricas

#### 1. Métricas disponibles

- **Frontend**: Usuarios activos, páginas vistas, errores
- **Backend**: Requests/segundo, latencia, errores
- **IA Service**: Generaciones/segundo, uso de GPU, tiempo de respuesta
- **Base de datos**: Conexiones activas, queries lentas, uso de disco
- **Sistema**: CPU, memoria, disco, red

#### 2. Alertas configuradas

- Servicios caídos
- Alto uso de recursos
- Errores críticos
- Latencia alta

### 🔒 Seguridad

#### 1. Headers de seguridad

- X-Frame-Options: SAMEORIGIN
- X-XSS-Protection: 1; mode=block
- X-Content-Type-Options: nosniff
- Strict-Transport-Security
- Content-Security-Policy

#### 2. Rate limiting

- API: 10 requests/segundo
- Login: 5 requests/minuto
- IA Generation: 2 requests/minuto

#### 3. Autenticación

- JWT tokens
- Verificación de webhooks
- Control de acceso basado en roles

### 🚨 Troubleshooting

#### 1. Servicios no inician

```bash
# Verificar logs
docker-compose logs [service-name]

# Verificar puertos
netstat -an | grep LISTEN

# Reiniciar servicio
docker-compose restart [service-name]
```

#### 2. Problemas de memoria

```bash
# Verificar uso de memoria
docker stats

# Ajustar límites en docker-compose.yml
```

#### 3. Problemas de red

```bash
# Verificar conectividad entre servicios
docker-compose exec [service] ping [other-service]

# Verificar configuración de nginx
docker-compose exec nginx-proxy nginx -t
```

### 📈 Escalabilidad

#### 1. Escalar servicios

```bash
# Escalar servicio específico
docker-compose up -d --scale ai-service=3

# En Heroku
heroku ps:scale ai-service=3
```

#### 2. Load balancing

- Nginx como reverse proxy
- Múltiples instancias de servicios
- Health checks automáticos

### 🔄 Actualizaciones

#### 1. Actualizar código

```bash
# Pull cambios
git pull origin main

# Reconstruir y reiniciar
docker-compose down
docker-compose up -d --build
```

#### 2. Actualizar modelos

```bash
# El script detecta cambios automáticamente
python scripts/manage-custom-models.py --action scan

# Regenerar configuración
python scripts/manage-custom-models.py --action integrate
```

### 📞 Soporte

- **Documentación**: README.md
- **Issues**: GitHub Issues
- **Logs**: Heroku logs o Docker logs
- **Métricas**: Grafana dashboards

### 🎯 Próximos Pasos

1. Configurar dominio personalizado
2. Implementar CDN para contenido
3. Configurar backup automático
4. Implementar alertas por email/Slack
5. Configurar monitoreo de costos
6. Implementar A/B testing
7. Configurar analytics avanzado
8. Implementar CI/CD para modelos de IA
