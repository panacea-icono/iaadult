import axios from 'axios';

// Configuración base de la API
const API_BASE_URL = process.env.REACT_APP_API_URL || 'https://api.aiadult.com';
const WEBHOOK_URL = process.env.REACT_APP_WEBHOOK_URL || 'https://webhooks.aiadult.com';

// Instancia de axios con configuración base
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Interceptor para agregar token de autenticación
apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('authToken');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Interceptor para manejar respuestas y errores
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token expirado, redirigir al login
      localStorage.removeItem('authToken');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Servicios de autenticación
export const authService = {
  // Login de usuario
  async login(credentials) {
    try {
      const response = await apiClient.post('/auth/login', credentials);
      if (response.data.token) {
        localStorage.setItem('authToken', response.data.token);
        localStorage.setItem('userData', JSON.stringify(response.data.user));
      }
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.message || 'Error en el login');
    }
  },

  // Registro de usuario
  async register(userData) {
    try {
      const response = await apiClient.post('/auth/register', userData);
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.message || 'Error en el registro');
    }
  },

  // Logout
  logout() {
    localStorage.removeItem('authToken');
    localStorage.removeItem('userData');
    window.location.href = '/';
  },

  // Verificar si el usuario está autenticado
  isAuthenticated() {
    return !!localStorage.getItem('authToken');
  },

  // Obtener datos del usuario actual
  getCurrentUser() {
    const userData = localStorage.getItem('userData');
    return userData ? JSON.parse(userData) : null;
  }
};

// Servicios de modelos de IA
export const modelsService = {
  // Obtener todos los modelos
  async getModels(filters = {}) {
    try {
      const response = await apiClient.get('/models', { params: filters });
      return response.data;
    } catch (error) {
      throw new Error('Error al obtener modelos');
    }
  },

  // Obtener modelo por ID
  async getModelById(id) {
    try {
      const response = await apiClient.get(`/models/${id}`);
      return response.data;
    } catch (error) {
      throw new Error('Error al obtener modelo');
    }
  },

  // Obtener contenido de un modelo
  async getModelContent(modelId, filters = {}) {
    try {
      const response = await apiClient.get(`/models/${modelId}/content`, { params: filters });
      return response.data;
    } catch (error) {
      throw new Error('Error al obtener contenido del modelo');
    }
  }
};

// Servicios de contenido
export const contentService = {
  // Obtener galería de contenido
  async getGallery(filters = {}) {
    try {
      const response = await apiClient.get('/content/gallery', { params: filters });
      return response.data;
    } catch (error) {
      throw new Error('Error al obtener galería');
    }
  },

  // Obtener contenido por ID
  async getContentById(id) {
    try {
      const response = await apiClient.get(`/content/${id}`);
      return response.data;
    } catch (error) {
      throw new Error('Error al obtener contenido');
    }
  },

  // Marcar contenido como favorito
  async toggleFavorite(contentId) {
    try {
      const response = await apiClient.post(`/content/${contentId}/favorite`);
      return response.data;
    } catch (error) {
      throw new Error('Error al marcar favorito');
    }
  },

  // Descargar contenido
  async downloadContent(contentId) {
    try {
      const response = await apiClient.get(`/content/${contentId}/download`, {
        responseType: 'blob'
      });
      return response.data;
    } catch (error) {
      throw new Error('Error al descargar contenido');
    }
  }
};

// Servicios del estudio de IA
export const aiStudioService = {
  // Generar contenido con IA
  async generateContent(generationData) {
    try {
      const response = await apiClient.post('/ai/generate', generationData);
      return response.data;
    } catch (error) {
      throw new Error('Error al generar contenido');
    }
  },

  // Obtener estilos disponibles
  async getAvailableStyles() {
    try {
      const response = await apiClient.get('/ai/styles');
      return response.data;
    } catch (error) {
      throw new Error('Error al obtener estilos');
    }
  },

  // Obtener prompts sugeridos
  async getSuggestedPrompts() {
    try {
      const response = await apiClient.get('/ai/prompts');
      return response.data;
    } catch (error) {
      throw new Error('Error al obtener prompts');
    }
  }
};

// Servicios de usuario
export const userService = {
  // Obtener perfil del usuario
  async getUserProfile() {
    try {
      const response = await apiClient.get('/user/profile');
      return response.data;
    } catch (error) {
      throw new Error('Error al obtener perfil');
    }
  },

  // Actualizar perfil del usuario
  async updateUserProfile(profileData) {
    try {
      const response = await apiClient.put('/user/profile', profileData);
      return response.data;
    } catch (error) {
      throw new Error('Error al actualizar perfil');
    }
  },

  // Obtener actividad del usuario
  async getUserActivity(filters = {}) {
    try {
      const response = await apiClient.get('/user/activity', { params: filters });
      return response.data;
    } catch (error) {
      throw new Error('Error al obtener actividad');
    }
  },

  // Obtener favoritos del usuario
  async getUserFavorites() {
    try {
      const response = await apiClient.get('/user/favorites');
      return response.data;
    } catch (error) {
      throw new Error('Error al obtener favoritos');
    }
  }
};

// Servicios de suscripción
export const subscriptionService = {
  // Obtener planes disponibles
  async getSubscriptionPlans() {
    try {
      const response = await apiClient.get('/subscriptions/plans');
      return response.data;
    } catch (error) {
      throw new Error('Error al obtener planes');
    }
  },

  // Obtener suscripción actual del usuario
  async getCurrentSubscription() {
    try {
      const response = await apiClient.get('/subscriptions/current');
      return response.data;
    } catch (error) {
      throw new Error('Error al obtener suscripción');
    }
  },

  // Cambiar plan de suscripción
  async changeSubscription(planId) {
    try {
      const response = await apiClient.post('/subscriptions/change', { planId });
      return response.data;
    } catch (error) {
      throw new Error('Error al cambiar suscripción');
    }
  },

  // Cancelar suscripción
  async cancelSubscription() {
    try {
      const response = await apiClient.post('/subscriptions/cancel');
      return response.data;
    } catch (error) {
      throw new Error('Error al cancelar suscripción');
    }
  }
};

// Servicios de webhooks
export const webhookService = {
  // Registrar webhook para notificaciones
  async registerWebhook(webhookData) {
    try {
      const response = await axios.post(`${WEBHOOK_URL}/register`, webhookData);
      return response.data;
    } catch (error) {
      throw new Error('Error al registrar webhook');
    }
  },

  // Verificar estado del webhook
  async checkWebhookStatus(webhookId) {
    try {
      const response = await axios.get(`${WEBHOOK_URL}/status/${webhookId}`);
      return response.data;
    } catch (error) {
      throw new Error('Error al verificar webhook');
    }
  }
};

// Servicios de búsqueda
export const searchService = {
  // Búsqueda global
  async globalSearch(query, filters = {}) {
    try {
      const response = await apiClient.get('/search', { 
        params: { q: query, ...filters } 
      });
      return response.data;
    } catch (error) {
      throw new Error('Error en la búsqueda');
    }
  },

  // Búsqueda de modelos
  async searchModels(query, filters = {}) {
    try {
      const response = await apiClient.get('/search/models', { 
        params: { q: query, ...filters } 
      });
      return response.data;
    } catch (error) {
      throw new Error('Error en la búsqueda de modelos');
    }
  },

  // Búsqueda de contenido
  async searchContent(query, filters = {}) {
    try {
      const response = await apiClient.get('/search/content', { 
        params: { q: query, ...filters } 
      });
      return response.data;
    } catch (error) {
      throw new Error('Error en la búsqueda de contenido');
    }
  }
};

// Servicios de analytics
export const analyticsService = {
  // Registrar vista de contenido
  async trackContentView(contentId) {
    try {
      await apiClient.post('/analytics/view', { contentId });
    } catch (error) {
      console.error('Error al registrar vista:', error);
    }
  },

  // Registrar like de contenido
  async trackContentLike(contentId) {
    try {
      await apiClient.post('/analytics/like', { contentId });
    } catch (error) {
      console.error('Error al registrar like:', error);
    }
  },

  // Registrar descarga de contenido
  async trackContentDownload(contentId) {
    try {
      await apiClient.post('/analytics/download', { contentId });
    } catch (error) {
      console.error('Error al registrar descarga:', error);
    }
  }
};

// Configuración de webhooks para eventos en tiempo real
export const webhookConfig = {
  // Eventos disponibles para webhooks
  events: {
    NEW_CONTENT: 'new_content',
    MODEL_UPDATE: 'model_update',
    SUBSCRIPTION_CHANGE: 'subscription_change',
    PAYMENT_SUCCESS: 'payment_success',
    PAYMENT_FAILED: 'payment_failed',
    USER_ACTIVITY: 'user_activity'
  },

  // Configurar webhook para evento específico
  async subscribeToEvent(event, callback) {
    try {
      const webhookData = {
        event,
        callbackUrl: `${window.location.origin}/webhook/${event}`,
        userId: authService.getCurrentUser()?.id
      };
      
      const response = await webhookService.registerWebhook(webhookData);
      
      // Configurar listener local para el evento
      window.addEventListener(`webhook_${event}`, callback);
      
      return response;
    } catch (error) {
      throw new Error(`Error al suscribirse al evento ${event}`);
    }
  }
};

export default {
  authService,
  modelsService,
  contentService,
  aiStudioService,
  userService,
  subscriptionService,
  webhookService,
  searchService,
  analyticsService,
  webhookConfig
};
