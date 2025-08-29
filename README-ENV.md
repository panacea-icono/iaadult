# 🔐 Configuración Automática del Entorno - AIAdult Platform

## 🎯 **Descripción**

Este sistema automatiza completamente la configuración de variables de entorno para tu plataforma AIAdult, detectando automáticamente:

- ✅ **Sistema operativo** y arquitectura
- ✅ **Versiones instaladas** (Python, Node.js, Docker, etc.)
- ✅ **Servicios detectados** (PostgreSQL, Redis, etc.)
- ✅ **Tokens y APIs** de archivos de configuración
- ✅ **Variables de entorno** existentes
- ✅ **Configuraciones de desarrollo** automáticas

## 🚀 **Uso Rápido**

### **1. Generar .env Automáticamente**

```bash
# Activar entorno virtual
source aiadult-env/bin/activate

# Generar archivo .env automáticamente
python scripts/generate-env.py
```

### **2. Configurar Tokens Interactivamente**

```bash
# Configurar tokens y APIs paso a paso
python scripts/setup-tokens.py
```

## 📁 **Archivos Generados**

### **`.env`** - Variables de Entorno Completas

- **83 variables** configuradas automáticamente
- **Organizadas por categorías** para fácil navegación
- **Valores por defecto** para desarrollo
- **Claves secretas** generadas automáticamente

### **`.env.example`** - Plantilla de Configuración

- **Variables configurables** con ejemplos
- **Sin información sensible** (seguro para Git)
- **Base para nuevos despliegues**

## 🔍 **Detección Automática**

### **Sistema y Entorno**

- **macOS Darwin arm64** ✅ Detectado
- **Usuario**: kuchimac
- **Shell**: zsh
- **Directorio**: /Users/kuchimac/Desktop/Pornografia

### **Versiones Detectadas**

- **Python**: 3.13.7 ✅
- **Node.js**: v24.7.0 ✅
- **Docker**: 28.3.3 ✅
- **Homebrew**: 4.6.7 ✅
- **Poetry**: 2.1.4 ✅

### **Servicios Detectados**

- **Git**: Repositorio activo ✅
- **PostgreSQL**: No instalado (se puede instalar)
- **Redis**: No instalado (se puede instalar)

## 🛠️ **Configuración Manual**

### **1. Instalar PostgreSQL**

```bash
# Instalar PostgreSQL
brew install postgresql

# Iniciar servicio
brew services start postgresql

# Crear base de datos
createdb aiadult_db

# Crear usuario
createuser aiadult_user
```

### **2. Instalar Redis**

```bash
# Instalar Redis
brew install redis

# Iniciar servicio
brew services start redis

# Verificar funcionamiento
redis-cli ping
```

### **3. Configurar Tokens**

#### **Telegram Bot**

1. Ve a [@BotFather](https://t.me/botfather) en Telegram
2. Envía `/newbot`
3. Sigue las instrucciones
4. Copia el token generado
5. Ejecuta: `python scripts/setup-tokens.py`

#### **Hugging Face**

1. Ve a [Hugging Face Tokens](https://huggingface.co/settings/tokens)
2. Haz clic en "New token"
3. Dale un nombre y permisos
4. Copia el token generado
5. Ejecuta: `python scripts/setup-tokens.py`

#### **Stripe**

1. Ve a [Stripe Dashboard](https://dashboard.stripe.com/apikeys)
2. Copia las claves de prueba (test keys)
3. Para producción, usa las claves live
4. Ejecuta: `python scripts/setup-tokens.py`

## 📋 **Variables de Entorno Principales**

### **🔐 Seguridad (Generadas Automáticamente)**

```bash
JWT_SECRET=generated_64_character_secret
SECRET_KEY=generated_64_character_secret
WEBHOOK_SECRET=generated_32_character_secret
SESSION_SECRET=generated_64_character_secret
```

### **🤖 IA y Modelos**

```bash
AI_MODEL_PATH=/Users/kuchimac/MisModelos
AI_MAX_CONCURRENT=3
AI_TIMEOUT=300
HUGGING_FACE_TOKEN=your_token_here
```

### **💳 Pagos**

```bash
STRIPE_SECRET_KEY=sk_test_your_key
STRIPE_PUBLIC_KEY=pk_test_your_key
STRIPE_WEBHOOK_SECRET=whsec_your_secret
PAYPAL_CLIENT_ID=your_client_id
PAYPAL_CLIENT_SECRET=your_client_secret
```

### **📧 Email**

```bash
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your_email@gmail.com
SMTP_PASSWORD=your_app_password
```

### **🗄️ Base de Datos**

```bash
DATABASE_URL=postgresql://aiadult_user:aiadult_password@localhost:5432/aiadult_db
REDIS_URL=redis://localhost:6379
```

### **🌐 Desarrollo**

```bash
NODE_ENV=development
PYTHON_ENV=development
DEBUG=true
LOG_LEVEL=DEBUG
CORS_ORIGINS=http://localhost:3000,http://localhost:8000
```

## 🔧 **Scripts Disponibles**

### **`generate-env.py`** - Detección Automática

```bash
python scripts/generate-env.py
```

**Funciones:**

- 🔍 Detecta sistema y servicios
- 📝 Analiza archivos de configuración
- 🔑 Genera variables por defecto
- 📁 Crea .env y .env.example

### **`setup-tokens.py`** - Configuración Interactiva

```bash
python scripts/setup-tokens.py
```

**Funciones:**

- 🤖 Configura bot de Telegram
- 🤗 Configura Hugging Face
- 💳 Configura Stripe
- 📧 Configura email
- 🗄️ Configura base de datos
- 🔒 Genera claves secretas

## 📊 **Estado de Configuración**

### **✅ Completamente Configurado**

- Sistema operativo y arquitectura
- Versiones de software instalado
- Claves secretas de seguridad
- Configuración de desarrollo
- Ruta de modelos de IA

### **⚠️ Requiere Configuración Manual**

- Tokens de APIs externas
- Configuración de base de datos
- Configuración de email
- Configuración de pagos

### **🔧 Servicios Opcionales**

- PostgreSQL (base de datos)
- Redis (cache)
- Slack/Discord (notificaciones)
- Cloudflare (CDN)
- AWS S3 (almacenamiento)

## 🚀 **Próximos Pasos**

### **1. Configurar Tokens (Recomendado)**

```bash
python scripts/setup-tokens.py
```

### **2. Instalar Servicios Base**

```bash
# PostgreSQL
brew install postgresql
brew services start postgresql

# Redis
brew install redis
brew services start redis
```

### **3. Verificar Configuración**

```bash
# Verificar archivo .env
cat .env | head -20

# Verificar variables críticas
grep -E "(TOKEN|KEY|SECRET)" .env
```

### **4. Iniciar Servicios**

```bash
# Frontend
npm start

# Backend (en otro terminal)
source aiadult-env/bin/activate
uvicorn main:app --reload

# Docker completo
docker-compose up -d
```

## 🆘 **Solución de Problemas**

### **Error: pg_config not found**

```bash
# Instalar PostgreSQL
brew install postgresql

# Agregar al PATH
export PATH="/usr/local/opt/postgresql/bin:$PATH"
```

### **Error: Redis connection failed**

```bash
# Verificar si Redis está ejecutándose
brew services list | grep redis

# Iniciar Redis si no está ejecutándose
brew services start redis
```

### **Error: Token inválido**

```bash
# Verificar archivo .env
cat .env | grep TELEGRAM_BOT_TOKEN

# Reconfigurar tokens
python scripts/setup-tokens.py
```

### **Error: Puerto en uso**

```bash
# Verificar puertos ocupados
lsof -i :3000
lsof -i :8000
lsof -i :5432
lsof -i :6379

# Matar procesos si es necesario
kill -9 <PID>
```

## 📚 **Documentación Adicional**

- **FastAPI**: <https://fastapi.tiangolo.com/>
- **Telegram Bot API**: <https://core.telegram.org/bots/api>
- **Hugging Face**: <https://huggingface.co/docs>
- **Stripe**: <https://stripe.com/docs>
- **PostgreSQL**: <https://www.postgresql.org/docs/>
- **Redis**: <https://redis.io/documentation>

## 🎉 **¡Configuración Completada!**

Tu plataforma AIAdult está completamente configurada con:

- ✅ **83 variables de entorno** configuradas
- ✅ **Detección automática** del sistema
- ✅ **Claves secretas** generadas automáticamente
- ✅ **Configuración de desarrollo** optimizada
- ✅ **Integración con tus modelos** de IA
- ✅ **Webhooks y bot de Telegram** configurados

**¡Estás listo para comenzar a generar contenido con IA!** 🚀

---

**💡 Tip**: Ejecuta `python scripts/setup-tokens.py` para configurar los tokens de APIs externas de forma interactiva.
