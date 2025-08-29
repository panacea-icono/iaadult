# AIAdult - Plataforma de Contenido de Adultos con IA

Una plataforma moderna y profesional para contenido de adultos generado por inteligencia artificial, especializada en modelos virtuales rusas y ucranianas.

## 🚀 Características Principales

- **Modelos Virtuales de IA**: Bellezas eslavas rusas y ucranianas generadas por IA
- **Estudio de IA**: Genera contenido personalizado con diferentes estilos
- **Galería Premium**: Contenido exclusivo y de alta calidad
- **Sistema de Suscripciones**: Planes básico, premium y VIP
- **Interfaz Moderna**: Diseño responsive con Tailwind CSS
- **Navegación Intuitiva**: Experiencia de usuario optimizada

## 🛠️ Tecnologías Utilizadas

- **Frontend**: React 18 + React Router
- **Estilos**: Tailwind CSS + Framer Motion
- **Iconos**: Lucide React
- **Build Tool**: Create React App
- **Gestión de Estado**: React Hooks

## 📱 Páginas Principales

### 🏠 Inicio
- Hero section con llamadas a la acción
- Modelos IA destacados
- Categorías de contenido
- Contenido premium destacado

### 🖼️ Galería
- Vista en grid y lista
- Filtros por categoría y nacionalidad
- Búsqueda avanzada
- Sistema de paginación

### 🤖 Estudio de IA
- Selección de modelos eslavos
- Configuración de estilos visuales
- Generación de contenido personalizado
- Prompts sugeridos

### 👤 Perfil de Usuario
- Gestión de cuenta
- Historial de actividad
- Contenido favorito
- Gestión de suscripciones
- Configuración de privacidad

## 🎨 Diseño y UX

- **Tema Oscuro**: Interfaz elegante y moderna
- **Colores Primarios**: Paleta rosa/magenta para adultos
- **Responsive**: Optimizado para móviles y desktop
- **Animaciones**: Transiciones suaves con Framer Motion
- **Accesibilidad**: Navegación por teclado y lectores de pantalla

## 🚀 Instalación y Configuración

### Prerrequisitos
- Node.js 16+ 
- npm o yarn

### Instalación

1. **Clonar el repositorio**
```bash
git clone <repository-url>
cd adult-ai-content-platform
```

2. **Instalar dependencias**
```bash
npm install
```

3. **Iniciar en desarrollo**
```bash
npm start
```

4. **Construir para producción**
```bash
npm run build
```

### Variables de Entorno

Crear un archivo `.env` en la raíz del proyecto:

```env
REACT_APP_API_URL=https://api.aiadult.com
REACT_APP_STRIPE_PUBLIC_KEY=pk_test_...
REACT_APP_ANALYTICS_ID=G-...
```

## 📁 Estructura del Proyecto

```
src/
├── components/          # Componentes reutilizables
│   ├── Navbar.js       # Navegación principal
│   └── Footer.js       # Pie de página
├── pages/              # Páginas de la aplicación
│   ├── Home.js         # Página principal
│   ├── Gallery.js      # Galería de contenido
│   ├── AIStudio.js     # Estudio de IA
│   └── Profile.js      # Perfil de usuario
├── styles/             # Estilos globales
├── utils/              # Utilidades y helpers
├── App.js              # Componente principal
└── index.js            # Punto de entrada
```

## 🔧 Configuración de Tailwind CSS

El proyecto utiliza Tailwind CSS con configuración personalizada:

- **Colores primarios**: Paleta rosa/magenta
- **Colores oscuros**: Escala de grises para el tema oscuro
- **Fuentes**: Inter como fuente principal
- **Animaciones**: Transiciones y keyframes personalizados

## 📊 Funcionalidades de IA

### Modelos Disponibles
- **Anastasia Petrova**: Modelo rusa premium
- **Kateryna Shevchenko**: Modelo ucraniana premium  
- **Svetlana Volkova**: Modelo rusa gratuita
- **Olena Kovalenko**: Modelo ucraniana top
- **Maria Romanova**: Modelo rusa especialista
- **Yulia Melnyk**: Modelo ucraniana auténtica

### Estilos Visuales
- Realista, Anime, Artístico
- Fantasía, Vintage, Moderno

### Generación de Contenido
- Prompts personalizados
- Configuración de estilos
- Selección de modelos
- Descarga de resultados

## 💳 Sistema de Suscripciones

### Planes Disponibles
- **Básico**: $9.99/mes - Contenido gratuito + 5 descargas
- **Premium**: $19.99/mes - Todo el contenido + descargas ilimitadas
- **VIP**: $39.99/mes - Contenido exclusivo + soporte 24/7

## 🔒 Seguridad y Privacidad

- **Verificación de edad**: Solo usuarios 18+
- **Contenido verificado**: Modelos de IA autenticados
- **Privacidad del usuario**: Datos protegidos y encriptados
- **Cumplimiento legal**: Términos y políticas claras

## 🚀 Despliegue

### Build de Producción
```bash
npm run build
```

### Servidor de Producción
```bash
npm install -g serve
serve -s build -l 3000
```

### Docker (Opcional)
```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production
COPY . .
RUN npm run build
EXPOSE 3000
CMD ["npm", "start"]
```

## 🧪 Testing

```bash
# Tests unitarios
npm test

# Tests con coverage
npm test -- --coverage

# Tests en modo watch
npm test -- --watch
```

## 📈 Métricas y Analytics

- Seguimiento de usuarios
- Métricas de contenido
- Análisis de comportamiento
- Reportes de rendimiento

## 🤝 Contribución

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 📞 Soporte

- **Email**: support@aiadult.com
- **Documentación**: [docs.aiadult.com](https://docs.aiadult.com)
- **Discord**: [discord.gg/aiadult](https://discord.gg/aiadult)

## 🔮 Roadmap

### Fase 1 (Actual)
- ✅ Página principal
- ✅ Galería de contenido
- ✅ Estudio de IA básico
- ✅ Sistema de perfiles

### Fase 2 (Próxima)
- 🔄 Chat en vivo con modelos IA
- 🔄 Generación de videos
- 🔄 Sistema de mensajería
- 🔄 Integración con blockchain

### Fase 3 (Futuro)
- 📋 Realidad virtual (VR)
- 📋 Inteligencia artificial avanzada
- 📋 Marketplace de contenido
- 📋 Aplicación móvil nativa

## ⚠️ Advertencias

- **Contenido para adultos**: Solo usuarios mayores de 18 años
- **Modelos virtuales**: Todo el contenido es generado por IA
- **Uso responsable**: Consumir contenido de manera responsable
- **Cumplimiento legal**: Respetar las leyes locales

---

**Desarrollado con ❤️ por el equipo de AIAdult**

*La revolución del entretenimiento adulto está aquí*
