import { useEffect, useCallback, useRef } from 'react';
import { webhookConfig, webhookService } from '../services/api';

/**
 * Hook personalizado para manejar webhooks y eventos en tiempo real
 * @param {Object} options - Opciones de configuración
 * @param {boolean} options.enabled - Si los webhooks están habilitados
 * @param {string} options.userId - ID del usuario actual
 * @returns {Object} Funciones y estado de los webhooks
 */
export const useWebhooks = ({ enabled = true, userId = null } = {}) => {
  const webhookRefs = useRef(new Map());
  const eventListeners = useRef(new Map());

  // Función para registrar un webhook
  const registerWebhook = useCallback(async (event, callback, options = {}) => {
    if (!enabled || !userId) return null;

    try {
      const webhookData = {
        event,
        callbackUrl: `${window.location.origin}/webhook/${event}`,
        userId,
        options: {
          retryAttempts: options.retryAttempts || 3,
          timeout: options.timeout || 5000,
          ...options
        }
      };

      const response = await webhookService.registerWebhook(webhookData);
      
      // Guardar referencia del webhook
      webhookRefs.current.set(event, response.webhookId);
      
      // Configurar listener local
      const eventName = `webhook_${event}`;
      if (!eventListeners.current.has(eventName)) {
        eventListeners.current.set(eventName, new Set());
      }
      eventListeners.current.get(eventName).add(callback);
      
      // Configurar listener del navegador
      window.addEventListener(eventName, callback);
      
      console.log(`Webhook registrado para evento: ${event}`);
      return response;
    } catch (error) {
      console.error(`Error al registrar webhook para ${event}:`, error);
      throw error;
    }
  }, [enabled, userId]);

  // Función para cancelar un webhook
  const unregisterWebhook = useCallback(async (event) => {
    if (!enabled) return;

    try {
      const webhookId = webhookRefs.current.get(event);
      if (webhookId) {
        // Aquí podrías hacer una llamada a la API para cancelar el webhook
        // await webhookService.unregisterWebhook(webhookId);
        
        // Limpiar listeners locales
        const eventName = `webhook_${event}`;
        const listeners = eventListeners.current.get(eventName);
        if (listeners) {
          listeners.forEach(callback => {
            window.removeEventListener(eventName, callback);
          });
          eventListeners.current.delete(eventName);
        }
        
        webhookRefs.current.delete(event);
        console.log(`Webhook cancelado para evento: ${event}`);
      }
    } catch (error) {
      console.error(`Error al cancelar webhook para ${event}:`, error);
    }
  }, [enabled]);

  // Función para verificar el estado de un webhook
  const checkWebhookStatus = useCallback(async (event) => {
    if (!enabled) return null;

    try {
      const webhookId = webhookRefs.current.get(event);
      if (webhookId) {
        const status = await webhookService.checkWebhookStatus(webhookId);
        return status;
      }
      return null;
    } catch (error) {
      console.error(`Error al verificar estado del webhook ${event}:`, error);
      return null;
    }
  }, [enabled]);

  // Función para emitir un evento local (para testing)
  const emitLocalEvent = useCallback((event, data) => {
    const eventName = `webhook_${event}`;
    const customEvent = new CustomEvent(eventName, { detail: data });
    window.dispatchEvent(customEvent);
  }, []);

  // Función para obtener todos los webhooks registrados
  const getRegisteredWebhooks = useCallback(() => {
    return Array.from(webhookRefs.current.keys());
  }, []);

  // Función para limpiar todos los webhooks
  const clearAllWebhooks = useCallback(async () => {
    if (!enabled) return;

    const events = Array.from(webhookRefs.current.keys());
    for (const event of events) {
      await unregisterWebhook(event);
    }
  }, [enabled, unregisterWebhook]);

  // Configurar webhooks por defecto al montar el componente
  useEffect(() => {
    if (!enabled || !userId) return;

    // Webhooks por defecto para la aplicación
    const defaultWebhooks = [
      {
        event: webhookConfig.events.NEW_CONTENT,
        callback: (event) => {
          console.log('Nuevo contenido disponible:', event.detail);
          // Aquí podrías actualizar el estado de la aplicación
          // o mostrar una notificación
        }
      },
      {
        event: webhookConfig.events.MODEL_UPDATE,
        callback: (event) => {
          console.log('Modelo actualizado:', event.detail);
          // Actualizar información del modelo en la UI
        }
      },
      {
        event: webhookConfig.events.SUBSCRIPTION_CHANGE,
        callback: (event) => {
          console.log('Cambio de suscripción:', event.detail);
          // Actualizar estado de suscripción del usuario
        }
      },
      {
        event: webhookConfig.events.PAYMENT_SUCCESS,
        callback: (event) => {
          console.log('Pago exitoso:', event.detail);
          // Mostrar confirmación de pago
        }
      },
      {
        event: webhookConfig.events.PAYMENT_FAILED,
        callback: (event) => {
          console.log('Pago fallido:', event.detail);
          // Mostrar error de pago
        }
      },
      {
        event: webhookConfig.events.USER_ACTIVITY,
        callback: (event) => {
          console.log('Actividad del usuario:', event.detail);
          // Actualizar estadísticas del usuario
        }
      }
    ];

    // Registrar webhooks por defecto
    defaultWebhooks.forEach(({ event, callback }) => {
      registerWebhook(event, callback);
    });

    // Cleanup al desmontar
    return () => {
      clearAllWebhooks();
    };
  }, [enabled, userId, registerWebhook, clearAllWebhooks]);

  // Función para simular eventos de webhook (para desarrollo)
  const simulateWebhookEvent = useCallback((event, data) => {
    if (process.env.NODE_ENV === 'development') {
      console.log(`Simulando webhook: ${event}`, data);
      emitLocalEvent(event, data);
    }
  }, [emitLocalEvent]);

  return {
    // Funciones principales
    registerWebhook,
    unregisterWebhook,
    checkWebhookStatus,
    
    // Utilidades
    emitLocalEvent,
    simulateWebhookEvent,
    getRegisteredWebhooks,
    clearAllWebhooks,
    
    // Estado
    isEnabled: enabled,
    registeredCount: webhookRefs.current.size,
    
    // Eventos disponibles
    events: webhookConfig.events
  };
};

export default useWebhooks;
