#!/usr/bin/env python3
import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI


def main() -> None:
    # Cargar variables desde .env en la raíz del repo y desde cwd como respaldo
    root = Path(__file__).resolve().parents[1]
    # Primero, intentamos .env.codex (solo para entorno Codex), luego .env
    load_dotenv(dotenv_path=root / ".env.codex", override=False)
    load_dotenv(dotenv_path=root / ".env", override=False)
    load_dotenv(override=False)

    # Soporte para directorio de secretos externo
    if not os.getenv("OPENAI_API_KEY"):
        secrets_dir = os.getenv("SECRETS_DIR") or "/Users/kuchimac/Documents/secretos"
        secrets_env = Path(secrets_dir) / ".env"
        if secrets_env.exists():
            load_dotenv(dotenv_path=secrets_env, override=False)

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise SystemExit("Falta la variable de entorno OPENAI_API_KEY.")

    client = OpenAI(api_key=api_key)

    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Eres un asistente experto en programación."},
            {"role": "user", "content": "Escribe una función en Python que invierta una cadena."},
        ],
        max_tokens=200,
    )

    print(resp.choices[0].message.content)


if __name__ == "__main__":
    main()
