import React, { useState } from 'react';
import { User, Settings, Heart, Eye, Download, Crown, Star, Edit, Camera, Bell, Shield, CreditCard, LogOut } from 'lucide-react';

const Profile = () => {
  const [activeTab, setActiveTab] = useState('overview');
  const [isEditing, setIsEditing] = useState(false);

  // Datos del usuario
  const userProfile = {
    username: 'usuario_premium',
    email: 'usuario@email.com',
    membership: 'Premium',
    joinDate: 'Enero 2024',
    totalViews: '45.2K',
    totalLikes: '12.8K',
    totalDownloads: '3.4K',
    favoriteModels: ['Anastasia Petrova', 'Kateryna Shevchenko', 'Olena Kovalenko'],
    recentActivity: [
      { type: 'view', content: 'Anastasia en la Playa de Crimea', model: 'Anastasia Petrova', time: '2 horas atrás' },
      { type: 'like', content: 'Kateryna en Lencería de Seda', model: 'Kateryna Shevchenko', time: '5 horas atrás' },
      { type: 'download', content: 'Olena en Traje Tradicional', model: 'Olena Kovalenko', time: '1 día atrás' },
      { type: 'purchase', content: 'Maria en Fantasía Erótica', model: 'Maria Romanova', time: '2 días atrás' }
    ]
  };

  // Planes de suscripción
  const subscriptionPlans = [
    {
      name: 'Básico',
      price: '$9.99/mes',
      features: ['Acceso a contenido gratuito', '5 descargas por mes', 'Soporte básico'],
      current: false
    },
    {
      name: 'Premium',
      price: '$19.99/mes',
      features: ['Todo el contenido premium', 'Descargas ilimitadas', 'Soporte prioritario', 'Sin anuncios'],
      current: true
    },
    {
      name: 'VIP',
      price: '$39.99/mes',
      features: ['Contenido exclusivo VIP', 'Acceso anticipado', 'Soporte 24/7', 'Chat personalizado'],
      current: false
    }
  ];

  const tabs = [
    { id: 'overview', name: 'Resumen', icon: User },
    { id: 'activity', name: 'Actividad', icon: Eye },
    { id: 'favorites', name: 'Favoritos', icon: Heart },
    { id: 'subscription', name: 'Suscripción', icon: Crown },
    { id: 'settings', name: 'Configuración', icon: Settings }
  ];

  const getActivityIcon = (type) => {
    switch (type) {
      case 'view': return Eye;
      case 'like': return Heart;
      case 'download': return Download;
      case 'purchase': return Crown;
      default: return Eye;
    }
  };

  const getActivityColor = (type) => {
    switch (type) {
      case 'view': return 'text-blue-400';
      case 'like': return 'text-red-400';
      case 'download': return 'text-green-400';
      case 'purchase': return 'text-yellow-400';
      default: return 'text-blue-400';
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-dark-900 via-dark-800 to-dark-900 py-8">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Header del Perfil */}
        <div className="card mb-8">
          <div className="flex flex-col md:flex-row items-center md:items-start gap-6">
            <div className="relative">
              <div className="w-32 h-32 bg-gradient-to-r from-primary-500 to-primary-600 rounded-full flex items-center justify-center">
                <User className="w-16 h-16 text-white" />
              </div>
              <button className="absolute bottom-0 right-0 p-2 bg-primary-600 rounded-full text-white hover:bg-primary-700 transition-colors">
                <Camera className="w-4 h-4" />
              </button>
            </div>
            
            <div className="flex-1 text-center md:text-left">
              <div className="flex items-center justify-center md:justify-start gap-3 mb-3">
                <h1 className="text-3xl font-bold text-white">{userProfile.username}</h1>
                <span className="bg-gradient-to-r from-yellow-400 to-yellow-600 text-black px-3 py-1 rounded-full text-sm font-bold flex items-center">
                  <Crown className="w-4 h-4 mr-1" />
                  {userProfile.membership}
                </span>
              </div>
              
              <p className="text-dark-400 mb-4">Miembro desde {userProfile.joinDate}</p>
              
              <div className="flex flex-wrap justify-center md:justify-start gap-6 mb-4">
                <div className="text-center">
                  <p className="text-2xl font-bold text-white">{userProfile.totalViews}</p>
                  <p className="text-dark-400 text-sm">Vistas</p>
                </div>
                <div className="text-center">
                  <p className="text-2xl font-bold text-white">{userProfile.totalLikes}</p>
                  <p className="text-dark-400 text-sm">Me Gusta</p>
                </div>
                <div className="text-center">
                  <p className="text-2xl font-bold text-white">{userProfile.totalDownloads}</p>
                  <p className="text-dark-400 text-sm">Descargas</p>
                </div>
              </div>
              
              <div className="flex flex-wrap justify-center md:justify-start gap-2">
                <button className="btn-primary">
                  <Edit className="w-4 h-4 mr-2" />
                  Editar Perfil
                </button>
                <button className="btn-secondary">
                  <Settings className="w-4 h-4 mr-2" />
                  Configuración
                </button>
              </div>
            </div>
          </div>
        </div>

        {/* Tabs de Navegación */}
        <div className="card mb-8">
          <div className="flex flex-wrap gap-2">
            {tabs.map((tab) => {
              const Icon = tab.icon;
              return (
                <button
                  key={tab.id}
                  onClick={() => setActiveTab(tab.id)}
                  className={`flex items-center space-x-2 px-4 py-2 rounded-lg transition-all duration-200 ${
                    activeTab === tab.id
                      ? 'bg-primary-600 text-white'
                      : 'bg-dark-700 text-dark-300 hover:bg-dark-600 hover:text-white'
                  }`}
                >
                  <Icon className="w-4 h-4" />
                  <span>{tab.name}</span>
                </button>
              );
            })}
          </div>
        </div>

        {/* Contenido de los Tabs */}
        <div className="card">
          {/* Tab: Resumen */}
          {activeTab === 'overview' && (
            <div className="space-y-6">
              <h2 className="text-2xl font-bold text-white mb-4">Resumen de Actividad</h2>
              
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div>
                  <h3 className="text-lg font-semibold text-white mb-3">Modelos Favoritos</h3>
                  <div className="space-y-2">
                    {userProfile.favoriteModels.map((model, index) => (
                      <div key={index} className="flex items-center space-x-3 p-3 bg-dark-700 rounded-lg">
                        <div className="w-10 h-10 bg-gradient-to-r from-primary-500 to-primary-600 rounded-full flex items-center justify-center">
                          <User className="w-5 h-5 text-white" />
                        </div>
                        <span className="text-white">{model}</span>
                      </div>
                    ))}
                  </div>
                </div>
                
                <div>
                  <h3 className="text-lg font-semibold text-white mb-3">Actividad Reciente</h3>
                  <div className="space-y-2">
                    {userProfile.recentActivity.slice(0, 3).map((activity, index) => {
                      const Icon = getActivityIcon(activity.type);
                      return (
                        <div key={index} className="flex items-center space-x-3 p-3 bg-dark-700 rounded-lg">
                          <Icon className={`w-5 h-5 ${getActivityColor(activity.type)}`} />
                          <div className="flex-1">
                            <p className="text-white text-sm">{activity.content}</p>
                            <p className="text-dark-400 text-xs">{activity.model} • {activity.time}</p>
                          </div>
                        </div>
                      );
                    })}
                  </div>
                </div>
              </div>
            </div>
          )}

          {/* Tab: Actividad */}
          {activeTab === 'activity' && (
            <div>
              <h2 className="text-2xl font-bold text-white mb-4">Historial de Actividad</h2>
              <div className="space-y-3">
                {userProfile.recentActivity.map((activity, index) => {
                  const Icon = getActivityIcon(activity.type);
                  return (
                    <div key={index} className="flex items-center space-x-4 p-4 bg-dark-700 rounded-lg">
                      <div className={`p-2 rounded-full ${getActivityColor(activity.type)}/20`}>
                        <Icon className={`w-5 h-5 ${getActivityColor(activity.type)}`} />
                      </div>
                      <div className="flex-1">
                        <p className="text-white font-medium">{activity.content}</p>
                        <p className="text-dark-400 text-sm">{activity.model}</p>
                      </div>
                      <span className="text-dark-400 text-sm">{activity.time}</span>
                    </div>
                  );
                })}
              </div>
            </div>
          )}

          {/* Tab: Favoritos */}
          {activeTab === 'favorites' && (
            <div>
              <h2 className="text-2xl font-bold text-white mb-4">Contenido Favorito</h2>
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                {userProfile.favoriteModels.map((model, index) => (
                  <div key={index} className="p-4 bg-dark-700 rounded-lg text-center">
                    <div className="w-16 h-16 bg-gradient-to-r from-primary-500 to-primary-600 rounded-full flex items-center justify-center mx-auto mb-3">
                      <User className="w-8 h-8 text-white" />
                    </div>
                    <h3 className="text-white font-medium mb-2">{model}</h3>
                    <button className="btn-primary w-full">
                      <Heart className="w-4 h-4 mr-2" />
                      Ver Perfil
                    </button>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Tab: Suscripción */}
          {activeTab === 'subscription' && (
            <div>
              <h2 className="text-2xl font-bold text-white mb-6">Planes de Suscripción</h2>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                {subscriptionPlans.map((plan, index) => (
                  <div key={index} className={`p-6 rounded-lg border-2 ${
                    plan.current 
                      ? 'border-primary-500 bg-primary-500/10' 
                      : 'border-dark-600 bg-dark-700'
                  }`}>
                    <div className="text-center mb-4">
                      <h3 className="text-xl font-semibold text-white mb-2">{plan.name}</h3>
                      <p className="text-2xl font-bold text-primary-400">{plan.price}</p>
                    </div>
                    
                    <ul className="space-y-2 mb-6">
                      {plan.features.map((feature, featureIndex) => (
                        <li key={featureIndex} className="flex items-center space-x-2 text-dark-300">
                          <div className="w-2 h-2 bg-primary-500 rounded-full"></div>
                          <span className="text-sm">{feature}</span>
                        </li>
                      ))}
                    </ul>
                    
                    <button className={`w-full py-2 px-4 rounded-lg font-medium transition-colors ${
                      plan.current
                        ? 'bg-primary-600 text-white cursor-default'
                        : 'bg-dark-600 text-white hover:bg-dark-500'
                    }`}>
                      {plan.current ? 'Plan Actual' : 'Cambiar Plan'}
                    </button>
                  </div>
                ))}
              </div>
              
              <div className="mt-8 p-4 bg-dark-700 rounded-lg">
                <h3 className="text-lg font-semibold text-white mb-3">Información de Facturación</h3>
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-white">Tarjeta terminada en ****1234</p>
                    <p className="text-dark-400 text-sm">Próxima facturación: 15 de Febrero 2024</p>
                  </div>
                  <button className="btn-secondary">
                    <CreditCard className="w-4 h-4 mr-2" />
                    Gestionar
                  </button>
                </div>
              </div>
            </div>
          )}

          {/* Tab: Configuración */}
          {activeTab === 'settings' && (
            <div className="space-y-6">
              <h2 className="text-2xl font-bold text-white mb-4">Configuración de Cuenta</h2>
              
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div>
                  <h3 className="text-lg font-semibold text-white mb-4">Preferencias</h3>
                  <div className="space-y-4">
                    <div className="flex items-center justify-between">
                      <span className="text-white">Notificaciones por email</span>
                      <button className="w-12 h-6 bg-primary-600 rounded-full relative">
                        <div className="w-4 h-4 bg-white rounded-full absolute right-1 top-1"></div>
                      </button>
                    </div>
                    <div className="flex items-center justify-between">
                      <span className="text-white">Notificaciones push</span>
                      <button className="w-12 h-6 bg-dark-600 rounded-full relative">
                        <div className="w-4 h-4 bg-white rounded-full absolute left-1 top-1"></div>
                      </button>
                    </div>
                    <div className="flex items-center justify-between">
                      <span className="text-white">Modo oscuro</span>
                      <button className="w-12 h-6 bg-primary-600 rounded-full relative">
                        <div className="w-4 h-4 bg-white rounded-full absolute right-1 top-1"></div>
                      </button>
                    </div>
                  </div>
                </div>
                
                <div>
                  <h3 className="text-lg font-semibold text-white mb-4">Seguridad</h3>
                  <div className="space-y-3">
                    <button className="w-full btn-secondary text-left">
                      <Shield className="w-4 h-4 mr-2" />
                      Cambiar Contraseña
                    </button>
                    <button className="w-full btn-secondary text-left">
                      <Bell className="w-4 h-4 mr-2" />
                      Configurar 2FA
                    </button>
                    <button className="w-full btn-secondary text-left">
                      <Settings className="w-4 h-4 mr-2" />
                      Privacidad
                    </button>
                  </div>
                </div>
              </div>
              
              <div className="pt-6 border-t border-dark-600">
                <button className="btn-secondary text-red-400 hover:text-red-300">
                  <LogOut className="w-4 h-4 mr-2" />
                  Cerrar Sesión
                </button>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default Profile;
