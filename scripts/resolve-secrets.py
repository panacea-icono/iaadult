#!/usr/bin/env python3
"""
Resolvedor Automático de Secretos para AIAdult Platform
Resuelve y configura automáticamente todos los secretos faltantes
"""

import os
import json
import subprocess
import logging
from pathlib import Path
from typing import Dict, Any, List, Optional
import secrets
import string

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SecretResolver:
    """Resolvedor automático de secretos y configuración"""
    
    def __init__(self) -> None:
        """Inicializar resolvedor de secretos"""
        self.env_file = ".env"
        self.secrets_file = ".secrets.enc"
        self.config_dir = Path(".")
        self.resolved_secrets: Dict[str, str] = {}
        
    def detect_missing_secrets(self) -> Dict[str, List[str]]:
        """Detectar secretos faltantes en el archivo .env"""
        missing: Dict[str, List[str]] = {
            "critical": [],
            "important": [],
            "optional": []
        }
        
        if not Path(self.env_file).exists():
            missing["critical"].extend([
                "JWT_SECRET", "SECRET_KEY", "WEBHOOK_SECRET", "SESSION_SECRET"
            ])
            return missing
        
        with open(self.env_file, 'r') as f:
            content = f.read()
            
        # Verificar secretos críticos
        critical_secrets = [
            "JWT_SECRET", "SECRET_KEY", "WEBHOOK_SECRET", "SESSION_SECRET"
        ]
        
        for secret in critical_secrets:
            if f"{secret}=" not in content or "your_" in content:
                missing["critical"].append(secret)
        
        # Verificar secretos importantes
        important_secrets = [
            "TELEGRAM_BOT_TOKEN", "HUGGING_FACE_TOKEN", 
            "STRIPE_SECRET_KEY", "STRIPE_PUBLIC_KEY"
        ]
        
        for secret in important_secrets:
            if f"{secret}=" not in content or "your_" in content:
                missing["important"].append(secret)
        
        # Verificar secretos opcionales
        optional_secrets = [
            "SMTP_PASSWORD", "PAYPAL_CLIENT_SECRET", "AWS_ACCESS_KEY_ID"
        ]
        
        for secret in optional_secrets:
            if f"{secret}=" not in content or "your_" in content:
                missing["optional"].append(secret)
        
        return missing
    
    def generate_secure_secret(self, length: int = 64) -> str:
        """Generar secreto seguro aleatorio"""
        alphabet = string.ascii_letters + string.digits + string.punctuation
        return ''.join(secrets.choice(alphabet) for _ in range(length))
    
    def resolve_critical_secrets(self) -> None:
        """Resolver secretos críticos automáticamente"""
        logger.info("🔐 Resolviendo secretos críticos...")
        
        critical_secrets = {
            "JWT_SECRET": self.generate_secure_secret(64),
            "SECRET_KEY": self.generate_secure_secret(64),
            "WEBHOOK_SECRET": self.generate_secure_secret(32),
            "SESSION_SECRET": self.generate_secure_secret(64),
            "ENCRYPTION_KEY": self.generate_secure_secret(32)
        }
        
        for key, value in critical_secrets.items():
            self.resolved_secrets[key] = value
            logger.info(f"✅ {key}: Generado automáticamente")
    
    def resolve_database_secrets(self) -> None:
        """Resolver configuración de base de datos"""
        logger.info("🗄️ Resolviendo configuración de base de datos...")
        
        # Detectar si PostgreSQL está instalado
        try:
            result = subprocess.run(["which", "psql"], capture_output=True, text=True)
            if result.returncode == 0:
                db_url = "postgresql://aiadult_user:aiadult_password@localhost:5432/aiadult_db"
                logger.info("✅ PostgreSQL detectado, configurando conexión")
            else:
                db_url = "postgresql://aiadult_user:aiadult_password@localhost:5432/aiadult_db"
                logger.warning("⚠️ PostgreSQL no detectado, configurando para instalación futura")
        except Exception:
            db_url = "postgresql://aiadult_user:aiadult_password@localhost:5432/aiadult_db"
            logger.warning("⚠️ Error detectando PostgreSQL")
        
        self.resolved_secrets.update({
            "DATABASE_URL": db_url,
            "DATABASE_HOST": "localhost",
            "DATABASE_PORT": "5432",
            "DATABASE_NAME": "aiadult_db",
            "DATABASE_USER": "aiadult_user",
            "DATABASE_PASSWORD": "aiadult_password"
        })
        
        # Redis
        try:
            result = subprocess.run(["which", "redis-cli"], capture_output=True, text=True)
            if result.returncode == 0:
                redis_url = "redis://localhost:6379"
                logger.info("✅ Redis detectado, configurando conexión")
            else:
                redis_url = "redis://localhost:6379"
                logger.warning("⚠️ Redis no detectado, configurando para instalación futura")
        except Exception:
            redis_url = "redis://localhost:6379"
            logger.warning("⚠️ Error detectando Redis")
        
        self.resolved_secrets.update({
            "REDIS_URL": redis_url,
            "REDIS_HOST": "localhost",
            "REDIS_PORT": "6379"
        })
    
    def resolve_ai_secrets(self) -> None:
        """Resolver configuración de IA y modelos"""
        logger.info("🤖 Resolviendo configuración de IA...")
        
        # Detectar ruta de modelos
        model_paths = [
            "/Users/kuchimac/MisModelos",
            "/Users/kuchimac/IA_ENCONTRADO",
            "./models",
            "./ai-models"
        ]
        
        ai_model_path = None
        for path in model_paths:
            if Path(path).exists():
                ai_model_path = path
                logger.info(f"✅ Ruta de modelos detectada: {path}")
                break
        
        if not ai_model_path:
            ai_model_path = "./models"
            logger.warning("⚠️ No se detectó ruta de modelos, usando ./models")
        
        self.resolved_secrets.update({
            "AI_MODEL_PATH": ai_model_path,
            "AI_MAX_CONCURRENT": "3",
            "AI_TIMEOUT": "300",
            "AI_BATCH_SIZE": "1",
            "AI_USE_GPU": "true",
            "AI_DEVICE": "auto"
        })
        
        # Ollama
        ollama_host = os.getenv("OLLAMA_HOST", "http://localhost:11434")
        self.resolved_secrets.update({
            "OLLAMA_HOST": ollama_host,
            "OLLAMA_MODELS_PATH": "/Users/kuchimac/.ollama/models",
            "OLLAMA_DEFAULT_MODEL": "llama2"
        })
    
    def resolve_webhook_secrets(self) -> None:
        """Resolver configuración de webhooks"""
        logger.info("🌐 Resolviendo configuración de webhooks...")
        
        # Generar secretos de webhook
        webhook_secrets = {
            "WEBHOOK_SECRET": self.generate_secure_secret(32),
            "STRIPE_WEBHOOK_SECRET": f"whsec_{self.generate_secure_secret(32)}",
            "TELEGRAM_WEBHOOK_SECRET": self.generate_secure_secret(32),
            "GITHUB_WEBHOOK_SECRET": self.generate_secure_secret(32)
        }
        
        self.resolved_secrets.update(webhook_secrets)
        
        # URLs de webhook
        base_url = os.getenv("BASE_URL", "http://localhost:8000")
        self.resolved_secrets.update({
            "WEBHOOK_BASE_URL": base_url,
            "STRIPE_WEBHOOK_URL": f"{base_url}/webhooks/stripe",
            "TELEGRAM_WEBHOOK_URL": f"{base_url}/webhooks/telegram",
            "GITHUB_WEBHOOK_URL": f"{base_url}/webhooks/github"
        })
    
    def resolve_development_secrets(self) -> None:
        """Resolver configuración de desarrollo"""
        logger.info("🔧 Resolviendo configuración de desarrollo...")
        
        # Detectar entorno
        node_env = os.getenv("NODE_ENV", "development")
        python_env = os.getenv("PYTHON_ENV", "development")
        
        self.resolved_secrets.update({
            "NODE_ENV": node_env,
            "PYTHON_ENV": python_env,
            "DEBUG": "true" if node_env == "development" else "false",
            "LOG_LEVEL": "DEBUG" if node_env == "development" else "INFO",
            "CORS_ORIGINS": "http://localhost:3000,http://localhost:8000",
            "ALLOWED_HOSTS": "localhost,127.0.0.1,0.0.0.0"
        })
        
        # Puertos
        self.resolved_secrets.update({
            "FRONTEND_PORT": "3000",
            "BACKEND_PORT": "8000",
            "AI_SERVICE_PORT": "8001",
            "WEBHOOK_PORT": "8002"
        })
    
    def resolve_external_services(self) -> None:
        """Resolver configuración de servicios externos"""
        logger.info("🌍 Resolviendo servicios externos...")
        
        # Configuración por defecto para servicios externos
        external_configs = {
            "SMTP_HOST": "smtp.gmail.com",
            "SMTP_PORT": "587",
            "SMTP_USER": "your_email@gmail.com",
            "SMTP_PASSWORD": "your_app_password",
            "STRIPE_SECRET_KEY": "sk_test_your_key_here",
            "STRIPE_PUBLIC_KEY": "pk_test_your_key_here",
            "PAYPAL_CLIENT_ID": "your_client_id_here",
            "PAYPAL_CLIENT_SECRET": "your_client_secret_here",
            "TELEGRAM_BOT_TOKEN": "your_bot_token_here",
            "HUGGING_FACE_TOKEN": "your_hf_token_here",
            "AWS_ACCESS_KEY_ID": "your_aws_key_here",
            "AWS_SECRET_ACCESS_KEY": "your_aws_secret_here",
            "AWS_REGION": "us-east-1",
            "AWS_S3_BUCKET": "aiadult-content"
        }
        
        self.resolved_secrets.update(external_configs)
        logger.info("✅ Configuración de servicios externos establecida")
    
    def update_env_file(self) -> None:
        """Actualizar archivo .env con secretos resueltos"""
        logger.info("📝 Actualizando archivo .env...")
        
        if not Path(self.env_file).exists():
            logger.error("❌ Archivo .env no encontrado")
            return
        
        # Leer archivo actual
        with open(self.env_file, 'r') as f:
            lines = f.readlines()
        
        # Actualizar líneas existentes y agregar nuevas
        updated_lines = []
        updated_keys = set()
        
        for line in lines:
            line = line.strip()
            if not line or line.startswith('#'):
                updated_lines.append(line)
                continue
            
            if '=' in line:
                key = line.split('=', 1)[0]
                if key in self.resolved_secrets:
                    updated_lines.append(f"{key}={self.resolved_secrets[key]}")
                    updated_keys.add(key)
                else:
                    updated_lines.append(line)
            else:
                updated_lines.append(line)
        
        # Agregar secretos no encontrados
        for key, value in self.resolved_secrets.items():
            if key not in updated_keys:
                updated_lines.append(f"{key}={value}")
        
        # Escribir archivo actualizado
        with open(self.env_file, 'w') as f:
            f.write('\n'.join(updated_lines))
        
        logger.info(f"✅ Archivo .env actualizado con {len(self.resolved_secrets)} secretos")
    
    def create_secrets_summary(self) -> None:
        """Crear resumen de secretos resueltos"""
        logger.info("📊 Creando resumen de secretos...")
        
        summary = {
            "timestamp": self._get_timestamp(),
            "total_secrets": len(self.resolved_secrets),
            "categories": {
                "critical": [],
                "database": [],
                "ai": [],
                "webhooks": [],
                "development": [],
                "external": []
            }
        }
        
        # Categorizar secretos
        for key, value in self.resolved_secrets.items():
            if key in ["JWT_SECRET", "SECRET_KEY", "WEBHOOK_SECRET", "SESSION_SECRET"]:
                summary["categories"]["critical"].append(key)
            elif "DATABASE" in key or "REDIS" in key:
                summary["categories"]["database"].append(key)
            elif "AI" in key or "OLLAMA" in key:
                summary["categories"]["ai"].append(key)
            elif "WEBHOOK" in key:
                summary["categories"]["webhooks"].append(key)
            elif key in ["DEBUG", "LOG_LEVEL", "CORS_ORIGINS"]:
                summary["categories"]["development"].append(key)
            else:
                summary["categories"]["external"].append(key)
        
        # Guardar resumen
        with open("secrets-summary.json", 'w') as f:
            json.dump(summary, f, indent=2)
        
        logger.info("✅ Resumen de secretos guardado en secrets-summary.json")
    
    def _get_timestamp(self) -> str:
        """Obtener timestamp actual"""
        from datetime import datetime
        return datetime.now().isoformat()
    
    def resolve_all_secrets(self) -> None:
        """Resolver todos los secretos automáticamente"""
        logger.info("🚀 Iniciando resolución automática de secretos...")
        
        try:
            # Resolver secretos críticos primero
            self.resolve_critical_secrets()
            
            # Resolver configuración de base de datos
            self.resolve_database_secrets()
            
            # Resolver configuración de IA
            self.resolve_ai_secrets()
            
            # Resolver configuración de webhooks
            self.resolve_webhook_secrets()
            
            # Resolver configuración de desarrollo
            self.resolve_development_secrets()
            
            # Resolver servicios externos
            self.resolve_external_services()
            
            # Actualizar archivo .env
            self.update_env_file()
            
            # Crear resumen
            self.create_secrets_summary()
            
            logger.info("🎉 ¡Resolución de secretos completada exitosamente!")
            
        except Exception as e:
            logger.error(f"❌ Error durante la resolución: {e}")
            raise
    
    def show_resolution_summary(self) -> None:
        """Mostrar resumen de la resolución"""
        print("\n" + "="*60)
        print("🔐 RESUMEN DE RESOLUCIÓN DE SECRETOS")
        print("="*60)
        
        print(f"\n📊 Total de secretos resueltos: {len(self.resolved_secrets)}")
        
        categories = {
            "🔐 Críticos": ["JWT_SECRET", "SECRET_KEY", "WEBHOOK_SECRET", "SESSION_SECRET"],
            "🗄️ Base de Datos": [k for k in self.resolved_secrets.keys() if "DATABASE" in k or "REDIS" in k],
            "🤖 IA y Modelos": [k for k in self.resolved_secrets.keys() if "AI" in k or "OLLAMA" in k],
            "🌐 Webhooks": [k for k in self.resolved_secrets.keys() if "WEBHOOK" in k],
            "🔧 Desarrollo": [k for k in self.resolved_secrets.keys() if k in ["DEBUG", "LOG_LEVEL", "CORS_ORIGINS"]],
            "🌍 Servicios Externos": [k for k in self.resolved_secrets.keys() if k not in [k for v in [["JWT_SECRET", "SECRET_KEY", "WEBHOOK_SECRET", "SESSION_SECRET"], [k for k in self.resolved_secrets.keys() if "DATABASE" in k or "REDIS" in k], [k for k in self.resolved_secrets.keys() if "AI" in k or "OLLAMA" in k], [k for k in self.resolved_secrets.keys() if "WEBHOOK" in k], ["DEBUG", "LOG_LEVEL", "CORS_ORIGINS"]] for k in v]]
        }
        
        for category, keys in categories.items():
            if keys:
                print(f"\n{category}:")
                for key in keys:
                    value = self.resolved_secrets[key]
                    if any(sensitive in key.lower() for sensitive in ["secret", "key", "token", "password"]):
                        display_value = f"***{value[:8]}...***"
                    else:
                        display_value = value
                    print(f"  • {key}: {display_value}")
        
        print(f"\n📁 Archivo .env actualizado: {self.env_file}")
        print(f"📊 Resumen guardado: secrets-summary.json")
        print("\n" + "="*60)

def main():
    """Función principal"""
    print("🔐 AIAdult Secret Resolver")
    print("=" * 40)
    
    resolver = SecretResolver()
    
    try:
        # Resolver todos los secretos
        resolver.resolve_all_secrets()
        
        # Mostrar resumen
        resolver.show_resolution_summary()
        
        print("\n✅ ¡Todos los secretos han sido resueltos automáticamente!")
        print("💡 Ejecuta 'python scripts/setup-tokens.py' para configurar tokens reales")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
