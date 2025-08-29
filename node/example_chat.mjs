import dotenv from 'dotenv';
import OpenAI from 'openai';
import { fileURLToPath } from 'url';
import path from 'path';

// Carga .env desde el cwd (node/) y, si no hay clave, intenta desde la raíz del repo
dotenv.config();
if (!process.env.OPENAI_API_KEY) {
  const __filename = fileURLToPath(import.meta.url);
  const __dirname = path.dirname(__filename);
  // Intentar .env.codex primero (solo para entorno Codex), luego .env
  dotenv.config({ path: path.resolve(__dirname, '../.env.codex') });
  if (!process.env.OPENAI_API_KEY) {
    dotenv.config({ path: path.resolve(__dirname, '../.env') });
  }
}

// Intentar cargar desde un directorio de secretos externo
if (!process.env.OPENAI_API_KEY) {
  const secretsDir = process.env.SECRETS_DIR || '/Users/kuchimac/Documents/secretos';
  dotenv.config({ path: path.join(secretsDir, '.env') });
}

const apiKey = process.env.OPENAI_API_KEY;
if (!apiKey) {
  console.error('Falta la variable de entorno OPENAI_API_KEY.');
  process.exit(1);
}

const client = new OpenAI({ apiKey });

const res = await client.chat.completions.create({
  model: 'gpt-4o-mini',
  messages: [
    { role: 'system', content: 'Eres un asistente experto en programación.' },
    { role: 'user', content: 'Escribe una función en JavaScript que invierta un array.' },
  ],
  max_tokens: 200,
});

console.log(res.choices[0].message.content);
