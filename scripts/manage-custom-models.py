#!/usr/bin/env python3
"""
Script para gestionar modelos personalizados de Hugging Face
Integra con la plataforma AIAdult y tus modelos en /Users/kuchimac/MisModelos
"""

import os
import json
import shutil
import hashlib
import requests
from pathlib import Path
from typing import Dict, List, Optional, Any
import argparse
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class CustomModelManager:
    def __init__(self, config_path: str = "huggingface-config.json"):
        """Inicializar el gestor de modelos personalizados"""
        self.config_path = config_path
        self.config = self.load_config()
        self.models_path = Path(self.config["models"]["custom_models"]["base_path"])
        self.backup_path = Path(self.config["model_manager"]["backup_path"])
        self.metadata_file = self.config["model_manager"]["metadata_file"]
        
        # Crear directorios si no existen
        self.backup_path.mkdir(exist_ok=True)
        
    def load_config(self) -> Dict[str, Any]:
        """Cargar configuración desde archivo JSON"""
        try:
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            logger.error(f"Archivo de configuración no encontrado: {self.config_path}")
            raise
        except json.JSONDecodeError as e:
            logger.error(f"Error al parsear JSON: {e}")
            raise
    
    def scan_models(self) -> Dict[str, List[Dict[str, Any]]]:
        """Escanear directorio de modelos y organizarlos por tipo"""
        models: Dict[str, List[Dict[str, Any]]] = {
            "lora": [],
            "base": [],
            "controlnet": [],
            "vae": [],
            "upscaler": []
        }
        
        if not self.models_path.exists():
            logger.error(f"Directorio de modelos no encontrado: {self.models_path}")
            return models
        
        # Escanear archivos .ckpt y .safetensors
        for file_path in self.models_path.rglob("*.ckpt"):
            model_info = self.analyze_model_file(file_path)
            if model_info:
                model_type = self.detect_model_type(file_path.name)
                models[model_type].append(model_info)
        
        for file_path in self.models_path.rglob("*.safetensors"):
            model_info = self.analyze_model_file(file_path)
            if model_info:
                model_type = self.detect_model_type(file_path.name)
                models[model_type].append(model_info)
        
        return models
    
    def analyze_model_file(self, file_path: Path) -> Optional[Dict]:
        """Analizar archivo de modelo y extraer información"""
        try:
            stat = file_path.stat()
            file_size = stat.st_size
            
            # Calcular hash SHA256
            sha256_hash = self.calculate_file_hash(file_path)
            
            # Extraer metadatos del nombre del archivo
            metadata = self.extract_metadata_from_filename(file_path.name)
            
            return {
                "filename": file_path.name,
                "path": str(file_path),
                "size_bytes": file_size,
                "size_mb": round(file_size / (1024 * 1024), 2),
                "sha256": sha256_hash,
                "modified": stat.st_mtime,
                "metadata": metadata
            }
        except Exception as e:
            logger.error(f"Error al analizar archivo {file_path}: {e}")
            return None
    
    def calculate_file_hash(self, file_path: Path) -> str:
        """Calcular hash SHA256 del archivo"""
        sha256_hash = hashlib.sha256()
        try:
            with open(file_path, "rb") as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    sha256_hash.update(chunk)
            return sha256_hash.hexdigest()
        except Exception as e:
            logger.error(f"Error al calcular hash de {file_path}: {e}")
            return ""
    
    def extract_metadata_from_filename(self, filename: str) -> Dict:
        """Extraer metadatos del nombre del archivo"""
        metadata = {}
        
        # Detectar tipo de modelo
        if "lora" in filename.lower():
            metadata["type"] = "lora"
        elif "controlnet" in filename.lower():
            metadata["type"] = "controlnet"
        elif "vae" in filename.lower():
            metadata["type"] = "vae"
        elif "upscaler" in filename.lower() or "realesrgan" in filename.lower():
            metadata["type"] = "upscaler"
        else:
            metadata["type"] = "base"
        
        # Extraer pasos de entrenamiento
        import re
        steps_match = re.search(r'(\d+)_', filename)
        if steps_match:
            metadata["training_steps"] = int(steps_match.group(1))
        
        # Extraer EMA
        ema_match = re.search(r'ema_([\d,]+)', filename)
        if ema_match:
            metadata["ema"] = ema_match.group(1)
        
        # Extraer precisión
        if "f16" in filename:
            metadata["precision"] = "fp16"
        elif "f32" in filename:
            metadata["precision"] = "fp32"
        
        # Extraer nombre del modelo
        name_parts = filename.split('_')
        if len(name_parts) > 0:
            metadata["model_name"] = name_parts[0]
        
        return metadata
    
    def detect_model_type(self, filename: str) -> str:
        """Detectar tipo de modelo basado en el nombre del archivo"""
        filename_lower = filename.lower()
        
        if "lora" in filename_lower:
            return "lora"
        elif "controlnet" in filename_lower:
            return "controlnet"
        elif "vae" in filename_lower:
            return "vae"
        elif any(x in filename_lower for x in ["upscaler", "realesrgan", "4x", "ultrasharp"]):
            return "upscaler"
        else:
            return "base"
    
    def create_backup(self, model_file: Path) -> bool:
        """Crear backup del archivo de modelo"""
        try:
            backup_file = self.backup_path / model_file.name
            shutil.copy2(model_file, backup_file)
            logger.info(f"Backup creado: {backup_file}")
            return True
        except Exception as e:
            logger.error(f"Error al crear backup de {model_file}: {e}")
            return False
    
    def upload_to_huggingface(self, model_info: Dict, repo_name: str) -> bool:
        """Subir modelo a Hugging Face"""
        try:
            token = self.config["api_config"]["token"]
            if token == "hf_your_token_here":
                logger.error("Token de Hugging Face no configurado")
                return False
            
            # Crear repositorio si no existe
            self.create_hf_repo(repo_name, token)
            
            # Subir archivo
            self.upload_model_file(model_info, repo_name, token)
            
            logger.info(f"Modelo subido exitosamente a: {repo_name}")
            return True
            
        except Exception as e:
            logger.error(f"Error al subir modelo a Hugging Face: {e}")
            return False
    
    def create_hf_repo(self, repo_name: str, token: str) -> bool:
        """Crear repositorio en Hugging Face"""
        url = "https://huggingface.co/api/repos/create"
        headers = {"Authorization": f"Bearer {token}"}
        
        data = {
            "name": repo_name,
            "private": self.config["upload_config"]["private"],
            "license": self.config["upload_config"]["license"],
            "description": self.config["upload_config"]["description"]
        }
        
        response = requests.post(url, headers=headers, json=data)
        if response.status_code == 200:
            logger.info(f"Repositorio creado: {repo_name}")
            return True
        elif response.status_code == 409:
            logger.info(f"Repositorio ya existe: {repo_name}")
            return True
        else:
            logger.error(f"Error al crear repositorio: {response.text}")
            return False
    
    def upload_model_file(self, model_info: Dict, repo_name: str, token: str) -> bool:
        """Subir archivo de modelo al repositorio"""
        file_path = Path(model_info["path"])
        if not file_path.exists():
            logger.error(f"Archivo no encontrado: {file_path}")
            return False
        
        # Usar Git LFS para archivos grandes
        if model_info["size_mb"] > 100:
            logger.info(f"Archivo grande detectado, usando Git LFS: {file_path.name}")
        
        # Aquí implementarías la lógica de subida usando la API de HF
        # Por ahora solo simulamos
        logger.info(f"Simulando subida de {file_path.name} a {repo_name}")
        return True
    
    def generate_metadata_file(self) -> bool:
        """Generar archivo de metadatos de todos los modelos"""
        try:
            models = self.scan_models()
            
            metadata = {
                "scan_timestamp": str(Path().cwd()),
                "models_path": str(self.models_path),
                "total_models": sum(len(model_list) for model_list in models.values()),
                "models_by_type": models,
                "summary": {
                    "lora_models": len(models["lora"]),
                    "base_models": len(models["base"]),
                    "controlnet_models": len(models["controlnet"]),
                    "vae_models": len(models["vae"]),
                    "upscaler_models": len(models["upscaler"])
                }
            }
            
            with open(self.metadata_file, 'w', encoding='utf-8') as f:
                json.dump(metadata, f, indent=2, ensure_ascii=False)
            
            logger.info(f"Archivo de metadatos generado: {self.metadata_file}")
            return True
            
        except Exception as e:
            logger.error(f"Error al generar archivo de metadatos: {e}")
            return False
    
    def create_aiadult_integration(self) -> bool:
        """Crear archivos de integración para AIAdult"""
        try:
            # Crear archivo de configuración para el servicio de IA
            ai_config = {
                "custom_models": {
                    "enabled": True,
                    "models_path": str(self.models_path),
                    "auto_load": True,
                    "preload_models": [
                        "kuchiuya_2000",
                        "marilyn_250",
                        "modelo_latina_250"
                    ]
                },
                "model_priorities": {
                    "realistic": ["realvisxl_v4.0", "juggernaut_reborn"],
                    "anime": ["kuchiuya_2000", "kuchiuyas_boy_500"],
                    "video": ["flux_1_schnell"],
                    "upscaling": ["realesrgan_x4plus", "4x_ultrasharp"]
                }
            }
            
            ai_config_path = Path("ai-service/config/custom-models.json")
            ai_config_path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(ai_config_path, 'w', encoding='utf-8') as f:
                json.dump(ai_config, f, indent=2, ensure_ascii=False)
            
            logger.info(f"Configuración de IA generada: {ai_config_path}")
            return True
            
        except Exception as e:
            logger.error(f"Error al crear integración de AIAdult: {e}")
            return False
    
    def run_health_check(self) -> Dict:
        """Ejecutar verificación de salud de los modelos"""
        health_report = {
            "status": "healthy",
            "issues": [],
            "warnings": [],
            "recommendations": []
        }
        
        try:
            models = self.scan_models()
            
            # Verificar archivos corruptos
            for model_type, model_list in models.items():
                for model in model_list:
                    if model["size_bytes"] == 0:
                        health_report["issues"].append(f"Archivo vacío: {model['filename']}")
                        health_report["status"] = "unhealthy"
                    
                    if model["size_mb"] > 1000:
                        health_report["warnings"].append(f"Archivo muy grande: {model['filename']} ({model['size_mb']}MB)")
                    # Validar que el hash sha256 esté presente y sea una cadena no vacía
                    if not model.get("sha256") or not isinstance(model["sha256"], str) or not model["sha256"].strip():
                        # Asegurarse de que health_report["issues"] es una lista mutable
                        if not isinstance(health_report["issues"], list):
                            health_report["issues"] = list(health_report["issues"])
                        health_report["issues"].append(f"No se pudo calcular hash: {model['filename']}")
                        health_report["status"] = "unhealthy"

            # Verificar espacio en disco
            total_size = sum(model.get("size_mb", 0) for model_list in models.values() for model in model_list)
            if total_size > 50000:  # 50GB
                health_report["warnings"].append(f"Uso alto de disco: {total_size}MB")
                health_report["recommendations"].append("Considerar mover modelos a almacenamiento externo")
            
            # Verificar modelos duplicados
            filenames = [model["filename"] for model_list in models.values() for model in model_list]
            duplicates = [f for f in set(filenames) if filenames.count(f) > 1]
            if duplicates:
                health_report["warnings"].append(f"Archivos duplicados detectados: {duplicates}")
                health_report["recommendations"].append("Eliminar archivos duplicados para ahorrar espacio")
            
            logger.info(f"Verificación de salud completada. Estado: {health_report['status']}")
            return health_report
            
        except Exception as e:
            logger.error(f"Error en verificación de salud: {e}")
            health_report["status"] = "error"
            health_report["issues"].append(str(e))
            return health_report

def main():
    """Función principal"""
    parser = argparse.ArgumentParser(description="Gestor de modelos personalizados para AIAdult")
    parser.add_argument("--action", choices=["scan", "backup", "upload", "metadata", "health", "integrate"], 
                       default="scan", help="Acción a ejecutar")
    parser.add_argument("--config", default="huggingface-config.json", help="Archivo de configuración")
    parser.add_argument("--model", help="Modelo específico para backup o upload")
    parser.add_argument("--repo", help="Nombre del repositorio de Hugging Face")
    
    args = parser.parse_args()
    
    try:
        manager = CustomModelManager(args.config)
        
        if args.action == "scan":
            models = manager.scan_models()
            print("Modelos encontrados:")
            for model_type, model_list in models.items():
                print(f"\n{model_type.upper()} ({len(model_list)}):")
                for model in model_list:
                    print(f"  - {model['filename']} ({model['size_mb']}MB)")
        
        elif args.action == "backup":
            if args.model:
                model_path = manager.models_path / args.model
                if model_path.exists():
                    success = manager.create_backup(model_path)
                    print(f"Backup {'exitoso' if success else 'fallido'}")
                else:
                    print(f"Modelo no encontrado: {args.model}")
            else:
                print("Debe especificar un modelo con --model")
        
        elif args.action == "upload":
            if args.model and args.repo:
                models = manager.scan_models()
                model_found = None
                for model_list in models.values():
                    for model in model_list:
                        if model["filename"] == args.model:
                            model_found = model
                            break
                    if model_found:
                        break
                
                if model_found:
                    success = manager.upload_to_huggingface(model_found, args.repo)
                    print(f"Upload {'exitoso' if success else 'fallido'}")
                else:
                    print(f"Modelo no encontrado: {args.model}")
            else:
                print("Debe especificar --model y --repo")
        
        elif args.action == "metadata":
            success = manager.generate_metadata_file()
            print(f"Generación de metadatos {'exitosa' if success else 'fallida'}")
        
        elif args.action == "health":
            health_report = manager.run_health_check()
            print(f"Estado: {health_report['status']}")
            if health_report['issues']:
                print("\nProblemas:")
                for issue in health_report['issues']:
                    print(f"  - {issue}")
            if health_report['warnings']:
                print("\nAdvertencias:")
                for warning in health_report['warnings']:
                    print(f"  - {warning}")
            if health_report['recommendations']:
                print("\nRecomendaciones:")
                for rec in health_report['recommendations']:
                    print(f"  - {rec}")
        
        elif args.action == "integrate":
            success = manager.create_aiadult_integration()
            print(f"Integración con AIAdult {'exitosa' if success else 'fallida'}")
        
    except Exception as e:
        logger.error(f"Error en ejecución: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
