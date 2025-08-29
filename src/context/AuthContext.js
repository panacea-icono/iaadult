import React, { createContext, useContext, useState, useEffect } from 'react';
import { authService } from '../services/api';

// Crear contexto de autenticación
const AuthContext = createContext();

// Hook personalizado para usar el contexto de autenticación
export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth debe ser usado dentro de un AuthProvider');
  }
  return context;
};

// Proveedor del contexto de autenticación
export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // Verificar si el usuario está autenticado al cargar la aplicación
  useEffect(() => {
    const checkAuth = async () => {
      try {
        if (authService.isAuthenticated()) {
          const userData = authService.getCurrentUser();
          if (userData) {
            setUser(userData);
          } else {
            // Token válido pero no hay datos del usuario, obtener del servidor
            try {
              const profile = await authService.getUserProfile();
              setUser(profile);
            } catch (error) {
              // Error al obtener perfil, limpiar autenticación
              authService.logout();
            }
          }
        }
      } catch (error) {
        console.error('Error al verificar autenticación:', error);
        authService.logout();
      } finally {
        setLoading(false);
      }
    };

    checkAuth();
  }, []);

  // Función de login
  const login = async (credentials) => {
    try {
      setLoading(true);
      setError(null);
      
      const response = await authService.login(credentials);
      setUser(response.user);
      
      return response;
    } catch (error) {
      setError(error.message);
      throw error;
    } finally {
      setLoading(false);
    }
  };

  // Función de registro
  const register = async (userData) => {
    try {
      setLoading(true);
      setError(null);
      
      const response = await authService.register(userData);
      
      // Si el registro incluye login automático
      if (response.user) {
        setUser(response.user);
      }
      
      return response;
    } catch (error) {
      setError(error.message);
      throw error;
    } finally {
      setLoading(false);
    }
  };

  // Función de logout
  const logout = () => {
    setUser(null);
    setError(null);
    authService.logout();
  };

  // Función para actualizar datos del usuario
  const updateUser = (userData) => {
    setUser(userData);
  };

  // Función para limpiar errores
  const clearError = () => {
    setError(null);
  };

  // Verificar si el usuario tiene suscripción premium
  const isPremium = () => {
    return user?.subscription?.plan === 'premium' || user?.subscription?.plan === 'vip';
  };

  // Verificar si el usuario tiene suscripción VIP
  const isVIP = () => {
    return user?.subscription?.plan === 'vip';
  };

  // Verificar si el usuario puede acceder a contenido específico
  const canAccessContent = (contentLevel) => {
    if (!user) return false;
    
    switch (contentLevel) {
      case 'free':
        return true;
      case 'premium':
        return isPremium();
      case 'vip':
        return isVIP();
      default:
        return false;
    }
  };

  // Verificar si el usuario puede descargar contenido
  const canDownload = () => {
    if (!user) return false;
    
    if (isVIP()) return true;
    if (isPremium()) return true;
    
    // Usuarios básicos tienen límite de descargas
    const downloadsThisMonth = user?.downloadsThisMonth || 0;
    const downloadLimit = user?.subscription?.downloadLimit || 5;
    
    return downloadsThisMonth < downloadLimit;
  };

  // Obtener límite de descargas restantes
  const getRemainingDownloads = () => {
    if (!user) return 0;
    
    if (isPremium() || isVIP()) return 'ilimitado';
    
    const downloadsThisMonth = user?.downloadsThisMonth || 0;
    const downloadLimit = user?.subscription?.downloadLimit || 5;
    
    return Math.max(0, downloadLimit - downloadsThisMonth);
  };

  // Valor del contexto
  const value = {
    user,
    loading,
    error,
    login,
    register,
    logout,
    updateUser,
    clearError,
    isPremium,
    isVIP,
    canAccessContent,
    canDownload,
    getRemainingDownloads,
    isAuthenticated: !!user
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
};

export default AuthContext;
