<!-- PANACEA_ECOSYSTEM_HEADER -->
# iaadult

> Parte del ecosistema Panacea | Icono SA. Hub: [Ton-telegram](https://github.com/panacea-icono/Ton-telegram)

- Organización: [@panacea-icono](https://github.com/panacea-icono)
- Documentación de repos: [/docs/REPOSITORIES.md](https://github.com/panacea-icono/Ton-telegram/tree/main/docs/REPOSITORIES.md)
- Estructura y submódulos: [/docs/REPOS-STRUCTURE.md](https://github.com/panacea-icono/Ton-telegram/tree/main/docs/REPOS-STRUCTURE.md)

# IAAdult – Ejemplos de OpenAI (Python y Node)

Este repositorio contiene ejemplos mínimos para usar el SDK de OpenAI:
- Python: `python/example_chat.py`
- Node.js (ESM): `node/example_chat.mjs`
- Script de ayuda: `scripts/run_codex.sh` carga `.env.codex`/`.env` y ejecuta ambos.

## Requisitos
- Clave de API (`OPENAI_API_KEY`) de OpenAI.
- Python 3.9+ y/o Node.js 18+.

## Configuración rápida
1) Variables de entorno (elige una):
- Crea `./.env.codex` con `OPENAI_API_KEY=sk-...` (ignorado por git), o
- Crea `./.env` con la misma línea, o
- Exporta en tu shell `export OPENAI_API_KEY="sk-..."`.

2) Python
```
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r python/requirements.txt
python python/example_chat.py
```

3) Node.js
```
cd node
npm install
npm start
```

4) Script combinado (opcional)
```
bash scripts/run_codex.sh
```

> Nota: No subas `.env`/`.env.codex` a repos públicos.
