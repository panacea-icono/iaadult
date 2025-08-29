# 🔐 Configuración de Secretos de GitHub para AIAdult Platform

## 📋 **Secretos Requeridos para el Workflow de Despliegue**

### **1. Secretos de Heroku (Obligatorios)**

```bash
HEROKU_API_KEY=tu_api_key_de_heroku
HEROKU_APP_NAME=nombre-de-tu-app-frontend
HEROKU_AI_SERVICE_APP_NAME=nombre-de-tu-app-ai-service
HEROKU_BACKEND_APP_NAME=nombre-de-tu-app-backend
```

### **2. Secretos de la Aplicación (Opcionales)**

```bash
REACT_APP_API_URL=https://tu-backend.herokuapp.com
REACT_APP_WEBHOOK_URL=https://tu-app.herokuapp.com/webhooks
REACT_APP_STRIPE_PUBLIC_KEY=pk_test_tu_stripe_key
```

## 🚀 **Cómo Configurar los Secretos**

### **Paso 1: Obtener API Key de Heroku**

1. Ve a [Heroku Dashboard](https://dashboard.heroku.com/account)
2. Haz clic en "API Key"
3. Copia la clave generada

### **Paso 2: Crear Apps en Heroku**

```bash
# Crear app para frontend
heroku create tu-app-frontend

# Crear app para AI service
heroku create tu-app-ai-service

# Crear app para backend
heroku create tu-app-backend
```

### **Paso 3: Configurar Secretos en GitHub**

1. Ve a tu repositorio en GitHub
2. Settings → Secrets and variables → Actions
3. "New repository secret"
4. Agrega cada secreto con su valor

## ✅ **Verificación de Configuración**

Una vez configurados los secretos, tu workflow debería funcionar correctamente sin errores de `HEROKU_EMAIL`.

## 🔧 **Próximos Pasos**

1. Configurar los secretos en GitHub
2. Crear las apps en Heroku
3. Ejecutar el workflow de despliegue
4. Integrar Ollama con tu plataforma
