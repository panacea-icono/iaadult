// Script para generar README.md dinámico
const fs = require('fs');
const path = require('path');
const pkg = require('./package.json');

function getDependencies() {
  return Object.entries(pkg.dependencies)
    .map(([dep, ver]) => `- ${dep}: ${ver}`)
    .join('\n');
}

function getScripts() {
  return Object.entries(pkg.scripts)
    .map(([script, cmd]) => `- \`${script}\` — ${cmd}`)
    .join('\n');
}

function getDate() {
  return new Date().toLocaleDateString('es-ES');
}

const readme = `# ${pkg.name} \n\n> Generado automáticamente el ${getDate()}\n\n## 📦 Dependencias principales\n${getDependencies()}\n\n## ⚙️ Scripts disponibles\n${getScripts()}\n\n## 🚀 Cómo ejecutar el proyecto\n\n\
```bash\
npm install\
npm start\
```\n\n## 📄 Licencia\nPrivado\n`;

fs.writeFileSync(path.join(__dirname, 'README.md'), readme);
console.log('README.md generado dinámicamente.');
