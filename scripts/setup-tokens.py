#!/usr/bin/env python3
"""
Script para configurar tokens y APIs automáticamente
Guía al usuario para configurar las variables más importantes
"""

import os
import json
import getpass
from pathlib import Path
from typing import Dict, Any
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TokenSetup:
    def __init__(self):
        """Inicializar configurador de tokens"""
        self.env_file = ".env"
        self.env_vars = {}
        self.load_env_file()
        
    def load_env_file(self):
        """Cargar archivo .env existente"""
        if Path(self.env_file).exists():
            with open(self.env_file, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#') and '=' in line:
                        key, value = line.split('=', 1)
                        self.env_vars[key] = value
            logger.info(f"✅ Archivo .env cargado con {len(self.env_vars)} variables")
        else:
            logger.warning("⚠️ Archivo .env no encontrado")
    
    def save_env_file(self):
        """Guardar archivo .env"""
        try:
            with open(self.env_file, 'w', encoding='utf-8') as f:
                f.write("# AIAdult Platform - Archivo de Variables de Entorno\n")
                f.write("# Configurado automáticamente por setup-tokens.py\n\n")
                
                # Agrupar variables por categoría
                categories = {
                    "TELEGRAM": [k for k in self.env_vars.keys() if "TELEGRAM" in k],
                    "HUGGING FACE": [k for k in self.env_vars.keys() if "HF" in k or "HUGGING" in k],
                    "WEBHOOKS": [k for k in self.env_vars.keys() if "WEBHOOK" in k],
                    "STRIPE": [k for k in self.env_vars.keys() if "STRIPE" in k],
                    "EMAIL": [k for k in self.env_vars.keys() if "SMTP" in k],
                    "BASE DE DATOS": [k for k in self.env_vars.keys() if "DATABASE" in k or "REDIS" in k],
                    "SEGURIDAD": [k for k in self.env_vars.keys() if "JWT" in k or "SECRET" in k],
                    "CONFIGURACIÓN": [k for k in self.env_vars.keys() if "DEBUG" in k or "LOG" in k or "CORS" in k],
                    "OTRAS": [k for k in self.env_vars.keys() if k not in [item for sublist in categories.values() for item in sublist]]
                }
                
                for category, variables in categories.items():
                    if variables:
                        f.write(f"\n# {category}\n")
                        f.write("#" + "=" * (len(category) + 2) + "\n")
                        
                        for var in sorted(variables):
                            value = self.env_vars[var]
                            f.write(f"{var}={value}\n")
                
                f.write("\n# Fin del archivo\n")
            
            logger.info(f"✅ Archivo {self.env_file} guardado exitosamente")
            return True
            
        except Exception as e:
            logger.error(f"❌ Error guardando archivo {self.env_file}: {e}")
            return False
    
    def setup_telegram(self):
        """Configurar bot de Telegram"""
        print("\n🤖 CONFIGURACIÓN DEL BOT DE TELEGRAM")
        print("=" * 40)
        
        print("\nPara crear un bot de Telegram:")
        print("1. Ve a @BotFather en Telegram")
        print("2. Envía /newbot")
        print("3. Sigue las instrucciones")
        print("4. Copia el token que te dé\n")
        
        bot_token = input("Token del bot de Telegram: ").strip()
        if bot_token:
            self.env_vars["TELEGRAM_BOT_TOKEN"] = bot_token
            
            # Configurar webhook URL
            webhook_url = input("URL del webhook (dejar vacío para usar por defecto): ").strip()
            if webhook_url:
                self.env_vars["TELEGRAM_WEBHOOK_URL"] = webhook_url
            
            # Configurar usuarios permitidos
            user_id = input("Tu ID de usuario de Telegram (dejar vacío para saltar): ").strip()
            if user_id:
                self.env_vars["TELEGRAM_ALLOWED_USERS"] = user_id
            
            logger.info("✅ Configuración de Telegram completada")
        else:
            logger.info("ℹ️ Configuración de Telegram saltada")
    
    def setup_huggingface(self):
        """Configurar Hugging Face"""
        print("\n🤗 CONFIGURACIÓN DE HUGGING FACE")
        print("=" * 40)
        
        print("\nPara obtener tu token de Hugging Face:")
        print("1. Ve a https://huggingface.co/settings/tokens")
        print("2. Haz clic en 'New token'")
        print("3. Dale un nombre y selecciona permisos")
        print("4. Copia el token generado\n")
        
        hf_token = input("Token de Hugging Face: ").strip()
        if hf_token:
            self.env_vars["HUGGING_FACE_TOKEN"] = hf_token
            
            # Configurar organización
            org = input("Nombre de la organización (dejar vacío para saltar): ").strip()
            if org:
                self.env_vars["HF_ORGANIZATION"] = org
            
            logger.info("✅ Configuración de Hugging Face completada")
        else:
            logger.info("ℹ️ Configuración de Hugging Face saltada")
    
    def setup_stripe(self):
        """Configurar Stripe"""
        print("\n💳 CONFIGURACIÓN DE STRIPE")
        print("=" * 40)
        
        print("\nPara obtener tus claves de Stripe:")
        print("1. Ve a https://dashboard.stripe.com/apikeys")
        print("2. Copia las claves de prueba (test keys)")
        print("3. Para producción, usa las claves live\n")
        
        secret_key = input("Clave secreta de Stripe (sk_test_...): ").strip()
        if secret_key:
            self.env_vars["STRIPE_SECRET_KEY"] = secret_key
            
            public_key = input("Clave pública de Stripe (pk_test_...): ").strip()
            if public_key:
                self.env_vars["STRIPE_PUBLIC_KEY"] = public_key
            
            webhook_secret = input("Secreto del webhook de Stripe (whsec_...): ").strip()
            if webhook_secret:
                self.env_vars["STRIPE_WEBHOOK_SECRET"] = webhook_secret
            
            logger.info("✅ Configuración de Stripe completada")
        else:
            logger.info("ℹ️ Configuración de Stripe saltada")
    
    def setup_email(self):
        """Configurar email"""
        print("\n📧 CONFIGURACIÓN DE EMAIL")
        print("=" * 40)
        
        print("\nConfiguración para Gmail:")
        print("1. Activa la verificación en 2 pasos")
        print("2. Genera una contraseña de aplicación")
        print("3. Usa esa contraseña aquí\n")
        
        smtp_host = input("Servidor SMTP (dejar vacío para Gmail): ").strip() or "smtp.gmail.com"
        self.env_vars["SMTP_HOST"] = smtp_host
        
        smtp_port = input("Puerto SMTP (dejar vacío para 587): ").strip() or "587"
        self.env_vars["SMTP_PORT"] = smtp_port
        
        smtp_user = input("Email: ").strip()
        if smtp_user:
            self.env_vars["SMTP_USER"] = smtp_user
            
            smtp_password = getpass.getpass("Contraseña de aplicación: ")
            if smtp_password:
                self.env_vars["SMTP_PASSWORD"] = smtp_password
                logger.info("✅ Configuración de email completada")
            else:
                logger.info("ℹ️ Contraseña no proporcionada")
        else:
            logger.info("ℹ️ Configuración de email saltada")
    
    def setup_database(self):
        """Configurar base de datos"""
        print("\n🗄️ CONFIGURACIÓN DE BASE DE DATOS")
        print("=" * 40)
        
        print("\nConfiguración de PostgreSQL:")
        print("1. Instala PostgreSQL: brew install postgresql")
        print("2. Crea una base de datos: createdb aiadult_db")
        print("3. Crea un usuario: createuser aiadult_user\n")
        
        db_url = input("URL de la base de datos (dejar vacío para usar por defecto): ").strip()
        if db_url:
            self.env_vars["DATABASE_URL"] = db_url
        else:
            # Usar valor por defecto
            self.env_vars["DATABASE_URL"] = "postgresql://aiadult_user:aiadult_password@localhost:5432/aiadult_db"
        
        redis_url = input("URL de Redis (dejar vacío para usar por defecto): ").strip()
        if redis_url:
            self.env_vars["REDIS_URL"] = redis_url
        else:
            # Usar valor por defecto
            self.env_vars["REDIS_URL"] = "redis://localhost:6379"
        
        logger.info("✅ Configuración de base de datos completada")
    
    def setup_security(self):
        """Configurar seguridad"""
        print("\n🔒 CONFIGURACIÓN DE SEGURIDAD")
        print("=" * 40)
        
        print("\nGenerando claves secretas seguras...")
        
        import secrets
        import string
        
        # Generar JWT secret
        jwt_secret = ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(64))
        self.env_vars["JWT_SECRET"] = jwt_secret
        
        # Generar secret key
        secret_key = ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(64))
        self.env_vars["SECRET_KEY"] = secret_key
        
        # Generar webhook secret
        webhook_secret = ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(32))
        self.env_vars["WEBHOOK_SECRET"] = webhook_secret
        
        # Generar session secret
        session_secret = ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(64))
        self.env_vars["SESSION_SECRET"] = session_secret
        
        logger.info("✅ Claves secretas generadas automáticamente")
    
    def setup_development(self):
        """Configurar entorno de desarrollo"""
        print("\n🛠️ CONFIGURACIÓN DE DESARROLLO")
        print("=" * 40)
        
        # Configurar entorno de desarrollo
        self.env_vars["NODE_ENV"] = "development"
        self.env_vars["PYTHON_ENV"] = "development"
        self.env_vars["DEBUG"] = "true"
        self.env_vars["LOG_LEVEL"] = "DEBUG"
        self.env_vars["RELOAD_ON_CHANGE"] = "true"
        self.env_vars["AUTO_MIGRATE"] = "true"
        self.env_vars["MOCK_EXTERNAL_APIS"] = "true"
        
        # Configurar CORS para desarrollo
        self.env_vars["CORS_ORIGINS"] = "http://localhost:3000,http://localhost:8000,http://127.0.0.1:3000,http://127.0.0.1:8000"
        
        logger.info("✅ Configuración de desarrollo completada")
    
    def setup_ai_config(self):
        """Configurar IA y modelos"""
        print("\n🤖 CONFIGURACIÓN DE IA Y MODELOS")
        print("=" * 40)
        
        # Verificar ruta de modelos
        model_path = "/Users/kuchimac/MisModelos"
        if Path(model_path).exists():
            self.env_vars["AI_MODEL_PATH"] = model_path
            logger.info(f"✅ Ruta de modelos detectada: {model_path}")
        else:
            logger.warning(f"⚠️ Ruta de modelos no encontrada: {model_path}")
            custom_path = input("Ruta personalizada a tus modelos: ").strip()
            if custom_path:
                self.env_vars["AI_MODEL_PATH"] = custom_path
        
        # Configurar parámetros de IA
        self.env_vars["AI_MAX_CONCURRENT"] = "3"
        self.env_vars["AI_TIMEOUT"] = "300"
        
        logger.info("✅ Configuración de IA completada")
    
    def run_setup(self):
        """Ejecutar configuración completa"""
        print("🚀 CONFIGURADOR AUTOMÁTICO DE TOKENS Y APIS")
        print("=" * 60)
        print("Este script te guiará para configurar las variables más importantes")
        print("Puedes saltar cualquier sección presionando Enter\n")
        
        try:
            # Configuraciones básicas
            self.setup_security()
            self.setup_development()
            self.setup_ai_config()
            
            # Configuraciones opcionales
            print("\n" + "="*60)
            print("CONFIGURACIONES OPCIONALES")
            print("="*60)
            
            if input("\n¿Configurar Telegram? (y/N): ").lower() == 'y':
                self.setup_telegram()
            
            if input("\n¿Configurar Hugging Face? (y/N): ").lower() == 'y':
                self.setup_huggingface()
            
            if input("\n¿Configurar Stripe? (y/N): ").lower() == 'y':
                self.setup_stripe()
            
            if input("\n¿Configurar email? (y/N): ").lower() == 'y':
                self.setup_email()
            
            if input("\n¿Configurar base de datos? (y/N): ").lower() == 'y':
                self.setup_database()
            
            # Guardar archivo
            if self.save_env_file():
                print("\n🎉 ¡Configuración completada exitosamente!")
                print(f"📁 Archivo guardado: {self.env_file}")
                print("\n📋 Próximos pasos:")
                print("1. Revisar el archivo .env generado")
                print("2. Configurar variables adicionales si es necesario")
                print("3. Reiniciar servicios para aplicar cambios")
                print("4. ¡Tu plataforma está lista para usar!")
            else:
                print("\n❌ Error guardando el archivo .env")
                
        except KeyboardInterrupt:
            print("\n\n⚠️ Configuración interrumpida por el usuario")
            if input("¿Guardar cambios parciales? (y/N): ").lower() == 'y':
                self.save_env_file()
        except Exception as e:
            logger.error(f"❌ Error en la configuración: {e}")

def main():
    """Función principal"""
    try:
        setup = TokenSetup()
        setup.run_setup()
    except Exception as e:
        logger.error(f"❌ Error fatal: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
