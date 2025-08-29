#!/usr/bin/env python3
"""
Script de integración de Ollama con AIAdult Platform
Proporciona API para generación de contenido con modelos locales
"""

import os
import json
import requests
import logging
from typing import Dict, Any, List, Optional
from pathlib import Path
import asyncio
import aiohttp

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class OllamaIntegration:
    def __init__(self, host: str = "http://localhost:11434"):
        """Inicializar integración con Ollama"""
        self.host = host
        self.models: List[Dict[str, Any]] = []
        self.load_models()
    
    def load_models(self) -> None:
        """Cargar modelos disponibles de Ollama"""
        try:
            response = requests.get(f"{self.host}/api/tags")
            if response.status_code == 200:
                data = response.json()
                self.models = data.get("models", [])
                logger.info(f"✅ {len(self.models)} modelos cargados de Ollama")
            else:
                logger.warning(f"⚠️ Error cargando modelos: {response.status_code}")
        except Exception as e:
            logger.error(f"❌ Error conectando con Ollama: {e}")
    
    def generate_content(self, model: str, prompt: str, system: str = "", 
                        temperature: float = 0.7, max_tokens: int = 1000) -> Dict[str, Any]:
        """Generar contenido usando un modelo de Ollama"""
        try:
            payload = {
                "model": model,
                "prompt": prompt,
                "system": system,
                "options": {
                    "temperature": temperature,
                    "num_predict": max_tokens
                }
            }
            
            response = requests.post(f"{self.host}/api/generate", json=payload)
            
            if response.status_code == 200:
                data = response.json()
                return {
                    "success": True,
                    "content": data.get("response", ""),
                    "model": model,
                    "usage": {
                        "prompt_tokens": len(prompt.split()),
                        "completion_tokens": len(data.get("response", "").split()),
                        "total_tokens": len(prompt.split()) + len(data.get("response", "").split())
                    }
                }
            else:
                return {
                    "success": False,
                    "error": f"Error {response.status_code}: {response.text}"
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Error de conexión: {e}"
            }
    
    def generate_aiadult_prompt(self, content_type: str, style: str, 
                               description: str = "") -> Dict[str, Any]:
        """Generar prompt especializado para contenido adulto"""
        
        # Usar el modelo especializado si está disponible
        model = "aiadult-specialist" if "aiadult-specialist" in [m["name"] for m in self.models] else "llama2:7b"
        
        system_prompt = """Eres un especialista en generación de prompts para contenido adulto con IA. 
        Genera prompts detallados y técnicamente precisos para Stable Diffusion y otros modelos de IA."""
        
        user_prompt = f"""Genera un prompt detallado para {content_type} con estilo {style}.
        
        Descripción adicional: {description}
        
        El prompt debe incluir:
        1. Descripción visual detallada
        2. Parámetros técnicos recomendados
        3. Estilo y atmósfera
        4. Elementos de composición
        
        Formato: PROMPT_DETALLADO | PARAMETROS_TECNICOS | ESTILO_ARTISTICO"""
        
        return self.generate_content(model, user_prompt, system_prompt, temperature=0.8)
    
    def analyze_content(self, content_description: str) -> Dict[str, Any]:
        """Analizar contenido existente y sugerir mejoras"""
        model = "aiadult-specialist" if "aiadult-specialist" in [m["name"] for m in self.models] else "llama2:7b"
        
        system_prompt = """Eres un crítico experto en contenido adulto generado por IA. 
        Analiza el contenido y sugiere mejoras técnicas y artísticas."""
        
        user_prompt = f"""Analiza este contenido y sugiere mejoras:
        
        {content_description}
        
        Proporciona:
        1. Evaluación de calidad
        2. Áreas de mejora
        3. Sugerencias técnicas
        4. Recomendaciones de estilo"""
        
        return self.generate_content(model, user_prompt, system_prompt, temperature=0.6)
    
    def get_model_info(self, model_name: str) -> Optional[Dict[str, Any]]:
        """Obtener información de un modelo específico"""
        try:
            response = requests.post(f"{self.host}/api/show", json={"name": model_name})
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            logger.error(f"Error obteniendo info del modelo {model_name}: {e}")
            return None
    
    def health_check(self) -> Dict[str, Any]:
        """Verificar estado de salud de Ollama"""
        try:
            response = requests.get(f"{self.host}/api/tags")
            if response.status_code == 200:
                return {
                    "status": "healthy",
                    "models_count": len(response.json().get("models", [])),
                    "host": self.host
                }
            else:
                return {
                    "status": "unhealthy",
                    "error": f"HTTP {response.status_code}",
                    "host": self.host
                }
        except Exception as e:
            return {
                "status": "error",
                "error": str(e),
                "host": self.host
            }

class AIAdultOllamaAPI:
    """API para integrar Ollama con AIAdult Platform"""
    
    def __init__(self):
        """Inicializar API de integración"""
        self.ollama = OllamaIntegration()
        self.setup_routes()
    
    def setup_routes(self):
        """Configurar rutas de la API"""
        # Aquí se configurarían las rutas si usas FastAPI o Flask
        pass
    
    async def generate_content_async(self, model: str, prompt: str, **kwargs) -> Dict[str, Any]:
        """Generar contenido de forma asíncrona"""
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(
            None, 
            self.ollama.generate_content, 
            model, prompt, **kwargs
        )
    
    def get_available_models(self) -> List[Dict[str, Any]]:
        """Obtener lista de modelos disponibles"""
        return self.ollama.models
    
    def get_model_status(self) -> Dict[str, Any]:
        """Obtener estado de todos los modelos"""
        status = {}
        for model in self.ollama.models:
            model_name = model["name"]
            info = self.ollama.get_model_info(model_name)
            status[model_name] = {
                "name": model_name,
                "size": model.get("size", "Unknown"),
                "modified": model.get("modified", "Unknown"),
                "details": info
            }
        return status

def main():
    """Función principal para pruebas"""
    print("🚀 AIAdult Ollama Integration")
    print("=" * 40)
    
    # Crear instancia de integración
    ollama = OllamaIntegration()
    
    # Verificar estado
    health = ollama.health_check()
    print(f"Estado: {health['status']}")
    print(f"Modelos: {health.get('models_count', 0)}")
    
    if health['status'] == 'healthy':
        print("\n📋 Modelos disponibles:")
        for model in ollama.models:
            print(f"  - {model['name']} ({model.get('size', 'Unknown')})")
        
        # Probar generación de prompt
        print("\n🧪 Probando generación de prompt...")
        result = ollama.generate_aiadult_prompt("imagen", "realista", "mujer joven en estudio")
        
        if result['success']:
            print("✅ Prompt generado exitosamente:")
            print(result['content'][:200] + "...")
        else:
            print(f"❌ Error: {result['error']}")
    
    else:
        print(f"❌ Ollama no está disponible: {health.get('error', 'Unknown error')}")

if __name__ == "__main__":
    main()
