#!/usr/bin/env python3
"""
Script para generar archivo .env automáticamente
Detecta tokens, APIs y claves del entorno para AIAdult Platform
"""

import os
import json
import re
import subprocess
import platform
import requests
from pathlib import Path
from typing import Dict, List, Optional, Any
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class EnvironmentDetector:
    def __init__(self):
        """Inicializar detector de entorno"""
        self.env_vars = {}
        self.detected_services = []
        self.config_files = [
            "telegram-config.json",
            "webhooks-config.json", 
            "huggingface-config.json",
            "app.json"
        ]
        
    def detect_system_info(self):
        """Detectar información del sistema"""
        logger.info("🔍 Detectando información del sistema...")
        
        self.env_vars.update({
            "NODE_ENV": "development",
            "PYTHON_ENV": "development",
            "PLATFORM": platform.system(),
            "ARCHITECTURE": platform.machine(),
            "HOSTNAME": platform.node(),
            "USER": os.getenv("USER", "unknown"),
            "HOME": os.getenv("HOME", ""),
            "PWD": os.getcwd()
        })
        
        # Detectar shell
        shell = os.getenv("SHELL", "")
        if shell:
            self.env_vars["SHELL"] = shell.split("/")[-1]
        
        logger.info(f"✅ Sistema detectado: {platform.system()} {platform.machine()}")
    
    def detect_git_info(self):
        """Detectar información de Git"""
        logger.info("🔍 Detectando información de Git...")
        
        try:
            # Verificar si es un repositorio Git
            result = subprocess.run(["git", "rev-parse", "--git-dir"], 
                                  capture_output=True, text=True)
            
            if result.returncode == 0:
                # Obtener URL del repositorio remoto
                result = subprocess.run(["git", "config", "--get", "remote.origin.url"], 
                                      capture_output=True, text=True)
                if result.returncode == 0:
                    repo_url = result.stdout.strip()
                    self.env_vars["GIT_REPOSITORY"] = repo_url
                
                # Obtener branch actual
                result = subprocess.run(["git", "branch", "--show-current"], 
                                      capture_output=True, text=True)
                if result.returncode == 0:
                    current_branch = result.stdout.strip()
                    self.env_vars["GIT_BRANCH"] = current_branch
                
                # Obtener commit actual
                result = subprocess.run(["git", "rev-parse", "--short", "HEAD"], 
                                      capture_output=True, text=True)
                if result.returncode == 0:
                    current_commit = result.stdout.strip()
                    self.env_vars["GIT_COMMIT"] = current_commit
                
                logger.info("✅ Repositorio Git detectado")
            else:
                logger.info("ℹ️ No es un repositorio Git")
                
        except Exception as e:
            logger.warning(f"⚠️ Error detectando Git: {e}")
    
    def detect_docker_info(self):
        """Detectar información de Docker"""
        logger.info("🔍 Detectando información de Docker...")
        
        try:
            # Verificar si Docker está instalado
            result = subprocess.run(["docker", "--version"], 
                                  capture_output=True, text=True)
            
            if result.returncode == 0:
                docker_version = result.stdout.strip()
                self.env_vars["DOCKER_VERSION"] = docker_version
                
                # Verificar Docker Compose
                result = subprocess.run(["docker-compose", "--version"], 
                                      capture_output=True, text=True)
                if result.returncode == 0:
                    compose_version = result.stdout.strip()
                    self.env_vars["DOCKER_COMPOSE_VERSION"] = compose_version
                
                # Verificar si Docker está ejecutándose
                result = subprocess.run(["docker", "info"], 
                                      capture_output=True, text=True)
                if result.returncode == 0:
                    self.env_vars["DOCKER_RUNNING"] = "true"
                else:
                    self.env_vars["DOCKER_RUNNING"] = "false"
                
                logger.info("✅ Docker detectado")
            else:
                logger.info("ℹ️ Docker no está instalado")
                
        except Exception as e:
            logger.warning(f"⚠️ Error detectando Docker: {e}")
    
    def detect_node_info(self):
        """Detectar información de Node.js"""
        logger.info("🔍 Detectando información de Node.js...")
        
        try:
            # Verificar Node.js
            result = subprocess.run(["node", "--version"], 
                                  capture_output=True, text=True)
            
            if result.returncode == 0:
                node_version = result.stdout.strip()
                self.env_vars["NODE_VERSION"] = node_version
                
                # Verificar npm
                result = subprocess.run(["npm", "--version"], 
                                      capture_output=True, text=True)
                if result.returncode == 0:
                    npm_version = result.stdout.strip()
                    self.env_vars["NPM_VERSION"] = npm_version
                
                # Verificar yarn
                result = subprocess.run(["yarn", "--version"], 
                                      capture_output=True, text=True)
                if result.returncode == 0:
                    yarn_version = result.stdout.strip()
                    self.env_vars["YARN_VERSION"] = yarn_version
                
                logger.info("✅ Node.js detectado")
            else:
                logger.info("ℹ️ Node.js no está instalado")
                
        except Exception as e:
            logger.warning(f"⚠️ Error detectando Node.js: {e}")
    
    def detect_python_info(self):
        """Detectar información de Python"""
        logger.info("🔍 Detectando información de Python...")
        
        try:
            # Verificar Python
            result = subprocess.run(["python3", "--version"], 
                                  capture_output=True, text=True)
            
            if result.returncode == 0:
                python_version = result.stdout.strip()
                self.env_vars["PYTHON_VERSION"] = python_version
                
                # Verificar pip
                result = subprocess.run(["pip3", "--version"], 
                                      capture_output=True, text=True)
                if result.returncode == 0:
                    pip_version = result.stdout.strip()
                    self.env_vars["PIP_VERSION"] = pip_version
                
                # Verificar Poetry
                result = subprocess.run(["poetry", "--version"], 
                                      capture_output=True, text=True)
                if result.returncode == 0:
                    poetry_version = result.stdout.strip()
                    self.env_vars["POETRY_VERSION"] = poetry_version
                
                # Verificar entorno virtual
                if os.getenv("VIRTUAL_ENV"):
                    self.env_vars["VIRTUAL_ENV"] = os.getenv("VIRTUAL_ENV")
                    self.env_vars["PYTHON_ENV"] = "virtual"
                
                logger.info("✅ Python detectado")
            else:
                logger.info("ℹ️ Python no está instalado")
                
        except Exception as e:
            logger.warning(f"⚠️ Error detectando Python: {e}")
    
    def detect_brew_info(self):
        """Detectar información de Homebrew (macOS)"""
        if platform.system() == "Darwin":
            logger.info("🔍 Detectando información de Homebrew...")
            
            try:
                result = subprocess.run(["brew", "--version"], 
                                      capture_output=True, text=True)
                
                if result.returncode == 0:
                    brew_version = result.stdout.strip()
                    self.env_vars["BREW_VERSION"] = brew_version
                    
                    # Detectar servicios de Homebrew
                    result = subprocess.run(["brew", "services", "list"], 
                                          capture_output=True, text=True)
                    if result.returncode == 0:
                        services = result.stdout.strip()
                        if services:
                            self.env_vars["BREW_SERVICES"] = "available"
                    
                    logger.info("✅ Homebrew detectado")
                else:
                    logger.info("ℹ️ Homebrew no está instalado")
                    
            except Exception as e:
                logger.warning(f"⚠️ Error detectando Homebrew: {e}")
    
    def detect_postgresql_info(self):
        """Detectar información de PostgreSQL"""
        logger.info("🔍 Detectando información de PostgreSQL...")
        
        try:
            # Verificar PostgreSQL
            result = subprocess.run(["psql", "--version"], 
                                  capture_output=True, text=True)
            
            if result.returncode == 0:
                psql_version = result.stdout.strip()
                self.env_vars["POSTGRESQL_VERSION"] = psql_version
                
                # Verificar si PostgreSQL está ejecutándose
                result = subprocess.run(["pg_isready"], 
                                      capture_output=True, text=True)
                if result.returncode == 0:
                    self.env_vars["POSTGRESQL_RUNNING"] = "true"
                else:
                    self.env_vars["POSTGRESQL_RUNNING"] = "false"
                
                logger.info("✅ PostgreSQL detectado")
            else:
                logger.info("ℹ️ PostgreSQL no está instalado")
                
        except Exception as e:
            logger.warning(f"⚠️ Error detectando PostgreSQL: {e}")
    
    def detect_redis_info(self):
        """Detectar información de Redis"""
        logger.info("🔍 Detectando información de Redis...")
        
        try:
            # Verificar Redis
            result = subprocess.run(["redis-cli", "--version"], 
                                  capture_output=True, text=True)
            
            if result.returncode == 0:
                redis_version = result.stdout.strip()
                self.env_vars["REDIS_VERSION"] = redis_version
                
                # Verificar si Redis está ejecutándose
                result = subprocess.run(["redis-cli", "ping"], 
                                      capture_output=True, text=True)
                if result.returncode == 0 and result.stdout.strip() == "PONG":
                    self.env_vars["REDIS_RUNNING"] = "true"
                else:
                    self.env_vars["REDIS_RUNNING"] = "false"
                
                logger.info("✅ Redis detectado")
            else:
                logger.info("ℹ️ Redis no está instalado")
                
        except Exception as e:
            logger.warning(f"⚠️ Error detectando Redis: {e}")
    
    def detect_environment_variables(self):
        """Detectar variables de entorno existentes"""
        logger.info("🔍 Detectando variables de entorno existentes...")
        
        # Variables comunes que podrían estar definidas
        common_vars = [
            "PATH", "LANG", "LC_ALL", "TZ", "EDITOR", "VISUAL",
            "GOPATH", "JAVA_HOME", "ANDROID_HOME", "FLUTTER_ROOT",
            "AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY", "AWS_DEFAULT_REGION",
            "GOOGLE_APPLICATION_CREDENTIALS", "AZURE_STORAGE_CONNECTION_STRING"
        ]
        
        for var in common_vars:
            value = os.getenv(var)
            if value:
                self.env_vars[f"ENV_{var}"] = value
        
        logger.info(f"✅ {len([v for v in self.env_vars.keys() if v.startswith('ENV_')])} variables de entorno detectadas")
    
    def detect_config_files(self):
        """Detectar y analizar archivos de configuración"""
        logger.info("🔍 Analizando archivos de configuración...")
        
        for config_file in self.config_files:
            file_path = Path(config_file)
            if file_path.exists():
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        config = json.load(f)
                    
                    self.analyze_config_file(config_file, config)
                    logger.info(f"✅ {config_file} analizado")
                except Exception as e:
                    logger.warning(f"⚠️ Error analizando {config_file}: {e}")
            else:
                logger.info(f"ℹ️ {config_file} no encontrado")
    
    def analyze_config_file(self, filename: str, config: Dict[str, Any]):
        """Analizar archivo de configuración específico"""
        if filename == "telegram-config.json":
            self.analyze_telegram_config(config)
        elif filename == "webhooks-config.json":
            self.analyze_webhooks_config(config)
        elif filename == "huggingface-config.json":
            self.analyze_huggingface_config(config)
        elif filename == "app.json":
            self.analyze_heroku_config(config)
    
    def analyze_telegram_config(self, config: Dict[str, Any]):
        """Analizar configuración de Telegram"""
        bot_config = config.get("bot", {})
        
        # Detectar token de bot
        bot_token = bot_config.get("token")
        if bot_token and bot_token != "YOUR_TELEGRAM_BOT_TOKEN":
            self.env_vars["TELEGRAM_BOT_TOKEN"] = bot_token
            self.detected_services.append("telegram")
        
        # Detectar webhook URL
        webhook_url = bot_config.get("webhook_url")
        if webhook_url and webhook_url != "https://aiadult.com/webhooks/telegram":
            self.env_vars["TELEGRAM_WEBHOOK_URL"] = webhook_url
        
        # Detectar usuarios permitidos
        allowed_users = bot_config.get("allowed_users", [])
        if allowed_users and allowed_users != ["YOUR_TELEGRAM_USER_ID"]:
            self.env_vars["TELEGRAM_ALLOWED_USERS"] = ",".join(map(str, allowed_users))
    
    def analyze_webhooks_config(self, config: Dict[str, Any]):
        """Analizar configuración de webhooks"""
        webhooks_config = config.get("webhooks", {})
        
        # Detectar token secreto
        secret_token = webhooks_config.get("secret_token")
        if secret_token and secret_token != "your_webhook_secret_here":
            self.env_vars["WEBHOOK_SECRET"] = secret_token
        
        # Detectar base URL
        base_url = webhooks_config.get("base_url")
        if base_url and base_url != "https://aiadult.com/webhooks":
            self.env_vars["WEBHOOK_BASE_URL"] = base_url
        
        # Analizar integraciones
        integrations = config.get("integrations", {})
        
        # Slack
        slack_config = integrations.get("slack", {})
        if slack_config.get("enabled") and slack_config.get("webhook_url") != "https://hooks.slack.com/services/YOUR/SLACK/WEBHOOK":
            self.env_vars["SLACK_WEBHOOK_URL"] = slack_config.get("webhook_url")
            self.detected_services.append("slack")
        
        # Discord
        discord_config = integrations.get("discord", {})
        if discord_config.get("enabled") and discord_config.get("webhook_url") != "https://discord.com/api/webhooks/YOUR/DISCORD/WEBHOOK":
            self.env_vars["DISCORD_WEBHOOK_URL"] = discord_config.get("webhook_url")
            self.detected_services.append("discord")
        
        # Email
        email_config = integrations.get("email", {})
        if email_config.get("enabled"):
            self.env_vars["SMTP_HOST"] = email_config.get("smtp_host", "")
            self.env_vars["SMTP_PORT"] = str(email_config.get("smtp_port", 587))
            self.env_vars["SMTP_USER"] = email_config.get("smtp_user", "")
            self.env_vars["SMTP_PASSWORD"] = email_config.get("smtp_password", "")
    
    def analyze_huggingface_config(self, config: Dict[str, Any]):
        """Analizar configuración de Hugging Face"""
        api_config = config.get("api_config", {})
        
        # Detectar token de HF
        hf_token = api_config.get("token")
        if hf_token and hf_token != "hf_your_token_here":
            self.env_vars["HUGGING_FACE_TOKEN"] = hf_token
            self.detected_services.append("huggingface")
        
        # Detectar organización
        organization = config.get("organization")
        if organization:
            self.env_vars["HF_ORGANIZATION"] = organization
    
    def analyze_heroku_config(self, config: Dict[str, Any]):
        """Analizar configuración de Heroku"""
        env_config = config.get("env", {})
        
        # Detectar variables de Heroku
        for key, value in env_config.items():
            if isinstance(value, dict) and "value" in value:
                env_value = value["value"]
                if env_value and not env_value.startswith("your_") and not env_value.startswith("https://your-app-name"):
                    self.env_vars[f"HEROKU_{key}"] = env_value
        
        # Detectar nombre de la app
        app_name = config.get("name", "").replace(" ", "_").upper()
        if app_name:
            self.env_vars["HEROKU_APP_NAME"] = app_name
    
    def detect_common_apis(self):
        """Detectar APIs comunes del sistema"""
        logger.info("🔍 Detectando APIs comunes...")
        
        # Detectar GitHub token
        github_token = os.getenv("GITHUB_TOKEN") or os.getenv("GH_TOKEN")
        if github_token:
            self.env_vars["GITHUB_TOKEN"] = github_token
            self.detected_services.append("github")
        
        # Detectar OpenAI API key
        openai_key = os.getenv("OPENAI_API_KEY")
        if openai_key:
            self.env_vars["OPENAI_API_KEY"] = openai_key
            self.detected_services.append("openai")
        
        # Detectar Google API key
        google_key = os.getenv("GOOGLE_API_KEY")
        if google_key:
            self.env_vars["GOOGLE_API_KEY"] = google_key
            self.detected_services.append("google")
        
        # Detectar AWS credentials
        aws_access_key = os.getenv("AWS_ACCESS_KEY_ID")
        aws_secret_key = os.getenv("AWS_SECRET_ACCESS_KEY")
        if aws_access_key and aws_secret_key:
            self.env_vars["AWS_ACCESS_KEY_ID"] = aws_access_key
            self.env_vars["AWS_SECRET_ACCESS_KEY"] = aws_secret_key
            self.env_vars["AWS_DEFAULT_REGION"] = os.getenv("AWS_DEFAULT_REGION", "us-east-1")
            self.detected_services.append("aws")
        
        # Detectar Cloudflare
        cf_token = os.getenv("CLOUDFLARE_API_TOKEN")
        if cf_token:
            self.env_vars["CLOUDFLARE_API_TOKEN"] = cf_token
            self.detected_services.append("cloudflare")
    
    def generate_default_values(self):
        """Generar valores por defecto para variables faltantes"""
        logger.info("🔍 Generando valores por defecto...")
        
        # Valores por defecto para desarrollo
        defaults = {
            # Base de datos
            "DATABASE_URL": "postgresql://aiadult_user:aiadult_password@localhost:5432/aiadult_db",
            "REDIS_URL": "redis://localhost:6379",
            
            # JWT y seguridad
            "JWT_SECRET": "your_jwt_secret_here_change_in_production",
            "SECRET_KEY": "your_secret_key_here_change_in_production",
            
            # Stripe (modo test)
            "STRIPE_SECRET_KEY": "sk_test_your_stripe_secret_key",
            "STRIPE_PUBLIC_KEY": "pk_test_your_stripe_public_key",
            "STRIPE_WEBHOOK_SECRET": "whsec_your_webhook_secret",
            
            # PayPal (modo sandbox)
            "PAYPAL_CLIENT_ID": "your_paypal_client_id",
            "PAYPAL_CLIENT_SECRET": "your_paypal_client_secret",
            
            # Email
            "SMTP_HOST": "smtp.gmail.com",
            "SMTP_PORT": "587",
            "SMTP_USER": "your_email@gmail.com",
            "SMTP_PASSWORD": "your_app_password",
            
            # Monitoreo
            "SENTRY_DSN": "your_sentry_dsn_here",
            "NEW_RELIC_LICENSE_KEY": "your_new_relic_key_here",
            
            # Analytics
            "GOOGLE_ANALYTICS_ID": "G-XXXXXXXXXX",
            "MIXPANEL_TOKEN": "your_mixpanel_token",
            
            # CDN y almacenamiento
            "CLOUDFLARE_API_TOKEN": "your_cloudflare_token",
            "AWS_S3_BUCKET": "aiadult-content",
            "AWS_S3_REGION": "us-east-1",
            
            # APIs externas
            "AI_API_KEY": "your_ai_api_key",
            "CONTENT_MODERATION_API": "your_moderation_api_key",
            
            # Configuración de la aplicación
            "APP_NAME": "AIAdult Platform",
            "APP_VERSION": "1.0.0",
            "DEBUG": "true",
            "LOG_LEVEL": "INFO",
            "CORS_ORIGINS": "http://localhost:3000,http://localhost:8000",
            
            # Configuración de IA
            "AI_MODEL_PATH": "/Users/kuchimac/MisModelos",
            "AI_MAX_CONCURRENT": "3",
            "AI_TIMEOUT": "300",
            
            # Configuración de webhooks
            "WEBHOOK_TIMEOUT": "30",
            "WEBHOOK_MAX_RETRIES": "3",
            "WEBHOOK_RETRY_DELAY": "5",
            
            # Configuración de rate limiting
            "RATE_LIMIT_DEFAULT": "100/minute",
            "RATE_LIMIT_BURST": "200",
            
            # Configuración de cache
            "CACHE_TTL": "3600",
            "CACHE_MAX_SIZE": "1000",
            
            # Configuración de sesiones
            "SESSION_SECRET": "your_session_secret_here",
            "SESSION_TTL": "86400",
            
            # Configuración de archivos
            "MAX_FILE_SIZE": "10485760",  # 10MB
            "ALLOWED_FILE_TYPES": "jpg,jpeg,png,gif,webp,mp4,mov",
            "UPLOAD_PATH": "./uploads",
            
            # Configuración de notificaciones
            "NOTIFICATION_EMAIL": "notifications@aiadult.com",
            "NOTIFICATION_SMS": "false",
            "NOTIFICATION_PUSH": "true",
            
            # Configuración de pagos
            "PAYMENT_CURRENCY": "USD",
            "PAYMENT_MIN_AMOUNT": "1.00",
            "PAYMENT_MAX_AMOUNT": "999.99",
            
            # Configuración de suscripciones
            "SUBSCRIPTION_TRIAL_DAYS": "7",
            "SUBSCRIPTION_GRACE_PERIOD": "3",
            
            # Configuración de seguridad
            "PASSWORD_MIN_LENGTH": "8",
            "PASSWORD_REQUIRE_SPECIAL": "true",
            "LOGIN_MAX_ATTEMPTS": "5",
            "LOGIN_LOCKOUT_TIME": "900",
            
            # Configuración de desarrollo
            "RELOAD_ON_CHANGE": "true",
            "AUTO_MIGRATE": "true",
            "SEED_DATA": "false",
            "MOCK_EXTERNAL_APIS": "true"
        }
        
        # Agregar valores por defecto solo si no existen
        for key, value in defaults.items():
            if key not in self.env_vars:
                self.env_vars[key] = value
        
        logger.info(f"✅ {len(defaults)} valores por defecto generados")
    
    def generate_env_file(self, output_path: str = ".env"):
        """Generar archivo .env"""
        logger.info(f"📝 Generando archivo {output_path}...")
        
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write("# AIAdult Platform - Archivo de Variables de Entorno\n")
                f.write("# Generado automáticamente por generate-env.py\n")
                f.write(f"# Fecha: {os.popen('date').read().strip()}\n")
                f.write(f"# Sistema: {platform.system()} {platform.machine()}\n")
                f.write(f"# Usuario: {os.getenv('USER', 'unknown')}\n")
                f.write(f"# Directorio: {os.getcwd()}\n\n")
                
                # Agrupar variables por categoría
                categories = {
                    "INFORMACIÓN DEL SISTEMA": [k for k in self.env_vars.keys() if k.startswith(("PLATFORM", "ARCHITECTURE", "HOSTNAME", "USER", "HOME", "PWD", "SHELL"))],
                    "VERSIONES INSTALADAS": [k for k in self.env_vars.keys() if k.endswith("VERSION")],
                    "SERVICIOS DETECTADOS": [k for k in self.env_vars.keys() if k.endswith("RUNNING") or k.endswith("VERSION")],
                    "GIT": [k for k in self.env_vars.keys() if k.startswith("GIT")],
                    "DOCKER": [k for k in self.env_vars.keys() if k.startswith("DOCKER")],
                    "NODE.JS": [k for k in self.env_vars.keys() if k.startswith("NODE") or k.startswith("NPM") or k.startswith("YARN")],
                    "PYTHON": [k for k in self.env_vars.keys() if k.startswith("PYTHON") or k.startswith("PIP") or k.startswith("POETRY")],
                    "BASE DE DATOS": [k for k in self.env_vars.keys() if "DATABASE" in k or "POSTGRESQL" in k or "REDIS" in k],
                    "AUTENTICACIÓN Y SEGURIDAD": [k for k in self.env_vars.keys() if "JWT" in k or "SECRET" in k or "PASSWORD" in k],
                    "APIS EXTERNAS": [k for k in self.env_vars.keys() if "API" in k or "TOKEN" in k or "KEY" in k],
                    "PAGOS": [k for k in self.env_vars.keys() if "STRIPE" in k or "PAYPAL" in k],
                    "EMAIL Y NOTIFICACIONES": [k for k in self.env_vars.keys() if "SMTP" in k or "EMAIL" in k or "NOTIFICATION" in k],
                    "MONITOREO": [k for k in self.env_vars.keys() if "SENTRY" in k or "NEW_RELIC" in k or "PROMETHEUS" in k],
                    "ANALYTICS": [k for k in self.env_vars.keys() if "ANALYTICS" in k or "GOOGLE" in k or "MIXPANEL" in k],
                    "ALMACENAMIENTO": [k for k in self.env_vars.keys() if "S3" in k or "CLOUDFLARE" in k or "UPLOAD" in k],
                    "IA Y MODELOS": [k for k in self.env_vars.keys() if "AI" in k or "MODEL" in k],
                    "WEBHOOKS": [k for k in self.env_vars.keys() if "WEBHOOK" in k],
                    "TELEGRAM": [k for k in self.env_vars.keys() if "TELEGRAM" in k],
                    "HUGGING FACE": [k for k in self.env_vars.keys() if "HF" in k or "HUGGING" in k],
                    "CONFIGURACIÓN DE LA APLICACIÓN": [k for k in self.env_vars.keys() if "APP" in k or "DEBUG" in k or "LOG" in k],
                    "CONFIGURACIÓN DE DESARROLLO": [k for k in self.env_vars.keys() if "RELOAD" in k or "AUTO" in k or "SEED" in k or "MOCK" in k],
                    "VARIABLES DE ENTORNO EXISTENTES": [k for k in self.env_vars.keys() if k.startswith("ENV_")]
                }
                
                for category, variables in categories.items():
                    if variables:
                        f.write(f"\n# {category}\n")
                        f.write("#" + "=" * (len(category) + 2) + "\n")
                        
                        for var in sorted(variables):
                            value = self.env_vars[var]
                            if value is None:
                                value = ""
                            elif isinstance(value, bool):
                                value = str(value).lower()
                            
                            f.write(f"{var}={value}\n")
                
                f.write("\n# Fin del archivo\n")
            
            logger.info(f"✅ Archivo {output_path} generado exitosamente")
            return True
            
        except Exception as e:
            logger.error(f"❌ Error generando archivo {output_path}: {e}")
            return False
    
    def generate_env_example(self, output_path: str = ".env.example"):
        """Generar archivo .env.example"""
        logger.info(f"📝 Generando archivo {output_path}...")
        
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write("# AIAdult Platform - Archivo de Variables de Entorno de Ejemplo\n")
                f.write("# Copia este archivo a .env y configura los valores\n\n")
                
                # Agrupar variables por categoría (solo las configurables)
                configurable_categories = {
                    "BASE DE DATOS": ["DATABASE_URL", "REDIS_URL"],
                    "AUTENTICACIÓN Y SEGURIDAD": ["JWT_SECRET", "SECRET_KEY"],
                    "APIS EXTERNAS": ["HUGGING_FACE_TOKEN", "OPENAI_API_KEY", "GOOGLE_API_KEY"],
                    "PAGOS": ["STRIPE_SECRET_KEY", "STRIPE_PUBLIC_KEY", "PAYPAL_CLIENT_ID"],
                    "EMAIL": ["SMTP_HOST", "SMTP_USER", "SMTP_PASSWORD"],
                    "MONITOREO": ["SENTRY_DSN", "NEW_RELIC_LICENSE_KEY"],
                    "ANALYTICS": ["GOOGLE_ANALYTICS_ID"],
                    "ALMACENAMIENTO": ["CLOUDFLARE_API_TOKEN", "AWS_ACCESS_KEY_ID"],
                    "TELEGRAM": ["TELEGRAM_BOT_TOKEN"],
                    "WEBHOOKS": ["WEBHOOK_SECRET", "SLACK_WEBHOOK_URL"],
                    "CONFIGURACIÓN": ["DEBUG", "LOG_LEVEL", "CORS_ORIGINS"]
                }
                
                for category, variables in configurable_categories.items():
                    f.write(f"\n# {category}\n")
                    f.write("#" + "=" * (len(category) + 2) + "\n")
                    
                    for var in variables:
                        if var in self.env_vars:
                            value = self.env_vars[var]
                            if value and not value.startswith("your_") and not value.startswith("sk_test_") and not value.startswith("pk_test_"):
                                f.write(f"{var}={value}\n")
                            else:
                                f.write(f"{var}=your_{var.lower()}_here\n")
                        else:
                            f.write(f"{var}=your_{var.lower()}_here\n")
                
                f.write("\n# Fin del archivo\n")
            
            logger.info(f"✅ Archivo {output_path} generado exitosamente")
            return True
            
        except Exception as e:
            logger.error(f"❌ Error generando archivo {output_path}: {e}")
            return False
    
    def generate_summary(self):
        """Generar resumen de detección"""
        logger.info("\n" + "="*60)
        logger.info("📊 RESUMEN DE DETECCIÓN")
        logger.info("="*60)
        
        logger.info(f"🔧 Sistema: {self.env_vars.get('PLATFORM', 'Unknown')} {self.env_vars.get('ARCHITECTURE', 'Unknown')}")
        logger.info(f"🏠 Usuario: {self.env_vars.get('USER', 'Unknown')}")
        logger.info(f"📁 Directorio: {self.env_vars.get('PWD', 'Unknown')}")
        
        # Servicios detectados
        if self.detected_services:
            logger.info(f"✅ Servicios detectados: {', '.join(self.detected_services)}")
        else:
            logger.info("ℹ️ No se detectaron servicios externos")
        
        # Versiones principales
        versions = []
        for key in ['PYTHON_VERSION', 'NODE_VERSION', 'DOCKER_VERSION']:
            if key in self.env_vars:
                versions.append(f"{key.replace('_VERSION', '')}: {self.env_vars[key]}")
        
        if versions:
            logger.info(f"📦 Versiones: {', '.join(versions)}")
        
        # Variables generadas
        total_vars = len(self.env_vars)
        logger.info(f"🔑 Total de variables: {total_vars}")
        
        logger.info("="*60)
    
    def run_detection(self):
        """Ejecutar detección completa"""
        logger.info("🚀 Iniciando detección automática del entorno...")
        
        # Detectar información del sistema
        self.detect_system_info()
        self.detect_git_info()
        self.detect_docker_info()
        self.detect_node_info()
        self.detect_python_info()
        self.detect_brew_info()
        self.detect_postgresql_info()
        self.detect_redis_info()
        self.detect_environment_variables()
        self.detect_common_apis()
        
        # Analizar archivos de configuración
        self.detect_config_files()
        
        # Generar valores por defecto
        self.generate_default_values()
        
        # Generar archivos
        self.generate_env_file()
        self.generate_env_example()
        
        # Mostrar resumen
        self.generate_summary()
        
        logger.info("🎉 Detección completada exitosamente!")

def main():
    """Función principal"""
    try:
        detector = EnvironmentDetector()
        detector.run_detection()
        
        print("\n🎯 Archivos generados:")
        print("  ✅ .env - Variables de entorno completas")
        print("  ✅ .env.example - Ejemplo de configuración")
        print("\n📋 Próximos pasos:")
        print("  1. Revisar y editar el archivo .env")
        print("  2. Configurar tokens y APIs faltantes")
        print("  3. Copiar .env.example a .env si es necesario")
        print("  4. Reiniciar servicios para aplicar cambios")
        
    except Exception as e:
        logger.error(f"❌ Error en la detección: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
