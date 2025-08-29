#!/usr/bin/env bash
set -euo pipefail

# Directorios robustos
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"

# Carga variables para uso local sin afectar tu shell

# 1) Intentar secretos externos
if [ -z "${OPENAI_API_KEY:-}" ] && [ -f "/Users/kuchimac/Documents/secretos/.env" ]; then
  set -a; . "/Users/kuchimac/Documents/secretos/.env"; set +a
fi

# 2) Intentar .env.codex y .env en la raíz
if [ -z "${OPENAI_API_KEY:-}" ] && [ -f "$ROOT_DIR/.env.codex" ]; then
  set -a; . "$ROOT_DIR/.env.codex"; set +a
fi
if [ -z "${OPENAI_API_KEY:-}" ] && [ -f "$ROOT_DIR/.env" ]; then
  set -a; . "$ROOT_DIR/.env"; set +a
fi

if [ -z "${OPENAI_API_KEY:-}" ]; then
  echo "OPENAI_API_KEY no configurada. Define en /Users/kuchimac/Documents/secretos/.env, ./.env.codex o ./.env"
  exit 1
fi

echo "Ejecutando Python..."
"$ROOT_DIR/.venv/bin/python" "$ROOT_DIR/python/example_chat.py" || true
echo
echo "Ejecutando Node..."
(cd "$ROOT_DIR/node" && npm start) || true
