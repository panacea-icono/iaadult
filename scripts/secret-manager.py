#!/usr/bin/env python3
"""
Gestor de Secretos para AIAdult Platform
Maneja de forma segura todos los secretos, tokens y claves de la plataforma
"""

import os
import json
import base64
import hashlib
import secrets
import logging
from pathlib import Path
from typing import Dict, Any, List, Optional
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import getpass

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SecretManager:
    """Gestor principal de secretos con encriptación"""
    
    def __init__(self, master_key: Optional[str] = None):
        """Inicializar gestor de secretos"""
        self.secrets_file = ".secrets.enc"
        self.master_key = master_key or self._generate_master_key()
        self.cipher = self._create_cipher()
        self.secrets = self._load_secrets()
        
    def _generate_master_key(self) -> str:
        """Generar clave maestra segura"""
        return secrets.token_urlsafe(32)
    
    def _create_cipher(self) -> Fernet:
        """Crear cifrador usando la clave maestra"""
        # Derivar clave de 32 bytes para Fernet
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=b'aiadult_salt_2024',
            iterations=100000,
        )
        key = base64.urlsafe_b64encode(kdf.derive(self.master_key.encode()))
        return Fernet(key)
    
    def _encrypt_data(self, data: str) -> str:
        """Encriptar datos"""
        return self.cipher.encrypt(data.encode()).decode()
    
    def _decrypt_data(self, encrypted_data: str) -> str:
        """Desencriptar datos"""
        return self.cipher.decrypt(encrypted_data.encode()).decode()
    
    def _load_secrets(self) -> Dict[str, Any]:
        """Cargar secretos encriptados"""
        if Path(self.secrets_file).exists():
            try:
                with open(self.secrets_file, 'r') as f:
                    encrypted_data = f.read()
                    decrypted_data = self._decrypt_data(encrypted_data)
                    return json.loads(decrypted_data)
            except Exception as e:
                logger.warning(f"Error cargando secretos: {e}")
                return {}
        return {}
    
    def _save_secrets(self) -> None:
        """Guardar secretos encriptados"""
        try:
            encrypted_data = self._encrypt_data(json.dumps(self.secrets, indent=2))
            with open(self.secrets_file, 'w') as f:
                f.write(encrypted_data)
            logger.info("✅ Secretos guardados de forma segura")
        except Exception as e:
            logger.error(f"❌ Error guardando secretos: {e}")
    
    def set_secret(self, key: str, value: str, category: str = "general") -> None:
        """Establecer un secreto"""
        if category not in self.secrets:
            self.secrets[category] = {}
        
        self.secrets[category][key] = {
            "value": value,
            "created": self._get_timestamp(),
            "hash": self._hash_value(value)
        }
        self._save_secrets()
        logger.info(f"✅ Secreto '{key}' guardado en categoría '{category}'")
    
    def get_secret(self, key: str, category: str = "general") -> Optional[str]:
        """Obtener un secreto"""
        try:
            return self.secrets.get(category, {}).get(key, {}).get("value")
        except KeyError:
            return None
    
    def remove_secret(self, key: str, category: str = "general") -> bool:
        """Eliminar un secreto"""
        try:
            if category in self.secrets and key in self.secrets[category]:
                del self.secrets[category][key]
                self._save_secrets()
                logger.info(f"✅ Secreto '{key}' eliminado")
                return True
            return False
        except Exception as e:
            logger.error(f"❌ Error eliminando secreto: {e}")
            return False
    
    def _hash_value(self, value: str) -> str:
        """Generar hash del valor para verificación"""
        return hashlib.sha256(value.encode()).hexdigest()[:16]
    
    def _get_timestamp(self) -> str:
        """Obtener timestamp actual"""
        from datetime import datetime
        return datetime.now().isoformat()
    
    def list_secrets(self, category: Optional[str] = None) -> Dict[str, Any]:
        """Listar secretos disponibles"""
        if category:
            return {category: self.secrets.get(category, {})}
        return self.secrets
    
    def export_env_file(self, output_file: str = ".env") -> None:
        """Exportar secretos a archivo .env"""
        try:
            with open(output_file, 'w') as f:
                f.write("# AIAdult Platform - Variables de Entorno\n")
                f.write("# Generado automáticamente por Secret Manager\n\n")
                
                for category, secrets in self.secrets.items():
                    f.write(f"# {category.upper()}\n")
                    f.write("#" + "=" * (len(category) + 2) + "\n")
                    
                    for key, data in secrets.items():
                        f.write(f"{key}={data['value']}\n")
                    
                    f.write("\n")
            
            logger.info(f"✅ Archivo .env exportado: {output_file}")
        except Exception as e:
            logger.error(f"❌ Error exportando .env: {e}")
    
    def import_from_env(self, env_file: str = ".env") -> None:
        """Importar secretos desde archivo .env"""
        try:
            if not Path(env_file).exists():
                logger.warning(f"⚠️ Archivo {env_file} no encontrado")
                return
            
            with open(env_file, 'r') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#') and '=' in line:
                        key, value = line.split('=', 1)
                        category = self._categorize_key(key)
                        self.set_secret(key, value, category)
            
            logger.info(f"✅ Secretos importados desde {env_file}")
        except Exception as e:
            logger.error(f"❌ Error importando desde .env: {e}")
    
    def _categorize_key(self, key: str) -> str:
        """Categorizar clave automáticamente"""
        key_lower = key.lower()
        
        if any(x in key_lower for x in ['heroku', 'app_name']):
            return "heroku"
        elif any(x in key_lower for x in ['stripe', 'paypal', 'payment']):
            return "payments"
        elif any(x in key_lower for x in ['telegram', 'bot']):
            return "telegram"
        elif any(x in key_lower for x in ['hugging', 'hf_', 'ai_']):
            return "ai_models"
        elif any(x in key_lower for x in ['database', 'redis', 'postgres']):
            return "database"
        elif any(x in key_lower for x in ['smtp', 'email', 'mail']):
            return "email"
        elif any(x in key_lower for x in ['jwt', 'secret', 'key']):
            return "security"
        elif any(x in key_lower for x in ['api', 'token']):
            return "apis"
        else:
            return "general"
    
    def generate_secure_values(self) -> None:
        """Generar valores seguros para claves faltantes"""
        secure_values = {
            "security": {
                "JWT_SECRET": secrets.token_urlsafe(64),
                "SECRET_KEY": secrets.token_urlsafe(64),
                "WEBHOOK_SECRET": secrets.token_urlsafe(32),
                "SESSION_SECRET": secrets.token_urlsafe(64)
            },
            "database": {
                "DATABASE_URL": "postgresql://aiadult_user:aiadult_password@localhost:5432/aiadult_db",
                "REDIS_URL": "redis://localhost:6379"
            }
        }
        
        for category, secrets_dict in secure_values.items():
            for key, value in secrets_dict.items():
                if not self.get_secret(key, category):
                    self.set_secret(key, value, category)
        
        logger.info("✅ Valores seguros generados automáticamente")
    
    def resolve_github_secrets(self) -> Dict[str, str]:
        """Resolver secretos necesarios para GitHub Actions"""
        github_secrets = {}
        
        # Secretos de Heroku
        heroku_api_key = self.get_secret("HEROKU_API_KEY", "heroku")
        if heroku_api_key:
            github_secrets["HEROKU_API_KEY"] = heroku_api_key
        
        # Nombres de apps
        for app_type in ["frontend", "ai_service", "backend"]:
            app_name = self.get_secret(f"HEROKU_{app_type.upper()}_APP_NAME", "heroku")
            if app_name:
                github_secrets[f"HEROKU_{app_type.upper()}_APP_NAME"] = app_name
        
        # Secretos de la aplicación
        app_secrets = [
            "REACT_APP_API_URL",
            "REACT_APP_WEBHOOK_URL", 
            "REACT_APP_STRIPE_PUBLIC_KEY"
        ]
        
        for secret in app_secrets:
            value = self.get_secret(secret, "apis") or self.get_secret(secret, "payments")
            if value:
                github_secrets[secret] = value
        
        return github_secrets
    
    def create_github_secrets_guide(self, output_file: str = "GITHUB_SECRETS_GUIDE.md") -> None:
        """Crear guía para configurar secretos en GitHub"""
        github_secrets = self.resolve_github_secrets()
        
        guide_content = f"""# 🔐 Guía de Configuración de Secretos para GitHub

## 📋 **Secretos Requeridos para AIAdult Platform**

### **Secretos Detectados Automáticamente**
Tu gestor de secretos ha detectado los siguientes valores que puedes usar:

{self._format_secrets_guide(github_secrets)}

### **Cómo Configurar en GitHub**

1. Ve a tu repositorio en GitHub
2. **Settings** → **Secrets and variables** → **Actions**
3. Haz clic en **"New repository secret"**
4. Agrega cada secreto con su valor correspondiente

### **Verificación de Configuración**

Una vez configurados, tu workflow de GitHub Actions debería funcionar correctamente.

### **Seguridad**

- ✅ Los secretos están encriptados localmente
- ✅ Nunca se suben al repositorio
- ✅ Solo tú tienes acceso a la clave maestra
- ✅ Se pueden rotar fácilmente

---
*Generado automáticamente por Secret Manager - {self._get_timestamp()}*
"""
        
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(guide_content)
            logger.info(f"✅ Guía de GitHub creada: {output_file}")
        except Exception as e:
            logger.error(f"❌ Error creando guía: {e}")
    
    def _format_secrets_guide(self, secrets: Dict[str, str]) -> str:
        """Formatear guía de secretos"""
        if not secrets:
            return "**No se detectaron secretos configurados**\n\n"
        
        guide = ""
        for key, value in secrets.items():
            # Ocultar valores sensibles
            if any(sensitive in key.lower() for sensitive in ['key', 'secret', 'token', 'password']):
                display_value = f"***{value[:8]}...*** (valor completo en tu gestor local)"
            else:
                display_value = value
            
            guide += f"**{key}**\n```\n{display_value}\n```\n\n"
        
        return guide

def main():
    """Función principal del gestor de secretos"""
    print("🔐 AIAdult Secret Manager")
    print("=" * 40)
    
    # Solicitar clave maestra
    master_key = getpass.getpass("🔑 Ingresa tu clave maestra (o Enter para generar una nueva): ")
    if not master_key:
        master_key = None
        print("🔄 Generando nueva clave maestra...")
    
    # Crear gestor
    manager = SecretManager(master_key)
    
    if not master_key:
        print(f"🔑 Tu nueva clave maestra: {manager.master_key}")
        print("⚠️  ¡GUARDA ESTA CLAVE EN UN LUGAR SEGURO!")
        print("   Sin ella no podrás acceder a tus secretos encriptados\n")
    
    while True:
        print("\n📋 Opciones disponibles:")
        print("1. 🔍 Ver secretos")
        print("2. ➕ Agregar secreto")
        print("3. 🔑 Obtener secreto")
        print("4. 🗑️  Eliminar secreto")
        print("5. 📤 Exportar a .env")
        print("6. 📥 Importar desde .env")
        print("7. 🔒 Generar valores seguros")
        print("8. 📚 Crear guía de GitHub")
        print("9. 🚪 Salir")
        
        choice = input("\n🎯 Selecciona una opción (1-9): ").strip()
        
        if choice == "1":
            category = input("📂 Categoría (Enter para todas): ").strip() or None
            secrets = manager.list_secrets(category)
            print("\n📋 Secretos disponibles:")
            print(json.dumps(secrets, indent=2, default=str))
            
        elif choice == "2":
            key = input("🔑 Clave: ").strip()
            value = getpass.getpass("💎 Valor: ")
            category = input("📂 Categoría (Enter para auto-detectar): ").strip() or None
            
            if not category:
                category = manager._categorize_key(key)
            
            manager.set_secret(key, value, category)
            
        elif choice == "3":
            key = input("🔑 Clave: ").strip()
            category = input("📂 Categoría (Enter para general): ").strip() or "general"
            value = manager.get_secret(key, category)
            
            if value:
                print(f"✅ Valor: {value}")
            else:
                print("❌ Secreto no encontrado")
                
        elif choice == "4":
            key = input("🔑 Clave: ").strip()
            category = input("📂 Categoría (Enter para general): ").strip() or "general"
            if manager.remove_secret(key, category):
                print("✅ Secreto eliminado")
            else:
                print("❌ Error eliminando secreto")
                
        elif choice == "5":
            output_file = input("📁 Archivo de salida (Enter para .env): ").strip() or ".env"
            manager.export_env_file(output_file)
            
        elif choice == "6":
            input_file = input("📁 Archivo de entrada (Enter para .env): ").strip() or ".env"
            manager.import_from_env(input_file)
            
        elif choice == "7":
            manager.generate_secure_values()
            
        elif choice == "8":
            output_file = input("📁 Archivo de salida (Enter para GITHUB_SECRETS_GUIDE.md): ").strip() or "GITHUB_SECRETS_GUIDE.md"
            manager.create_github_secrets_guide(output_file)
            
        elif choice == "9":
            print("👋 ¡Hasta luego!")
            break
            
        else:
            print("❌ Opción inválida")

if __name__ == "__main__":
    main()
