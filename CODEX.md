Uso de Codex CLI con Cursor

- Requisitos: tener instalado Codex CLI y que el comando `codex` esté en tu PATH. Si usas otro comando, edita `package.json` y `.vscode/tasks.json` según corresponda.

- Ejecutar desde Cursor:
  - Abrir Command Palette → "Tasks: Run Task" → "Codex: Start (global)".
  - Si no tienes `codex` global, usa "Codex: Start (npm script)" y modifica el script `codex` en `package.json` al comando que uses.

- Ejecutar desde terminal:
  - `npm run codex` (usa el binario `codex` del PATH).

- Ajustes:
  - Cambia el script `codex` en `package.json` si tu binario tiene otro nombre o necesitas flags.
  - Las tareas están en `.vscode/tasks.json` y puedes duplicarlas/renombrarlas si necesitas variantes.

