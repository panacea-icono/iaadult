import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import { Heart, Star, Eye, MessageCircle, Crown, Sparkles, Play, Filter } from 'lucide-react';

const Home = () => {
  const [selectedCategory, setSelectedCategory] = useState('all');

  // Categorías de contenido
  const categories = [
    { id: 'all', name: 'Todo', icon: '🌟' },
    { id: 'russian', name: 'Rusas', icon: '🇷🇺' },
    { id: 'ukrainian', name: 'Ucranianas', icon: '🇺🇦' },
    { id: 'videos', name: 'Videos', icon: '🎥' },
    { id: 'photos', name: 'Fotos', icon: '📸' },
    { id: 'live', name: 'En Vivo', icon: '🔴' },
  ];

  // Modelos virtuales destacados - Rusas y Ucranianas
  const featuredModels = [
    {
      id: 1,
      name: 'Anastasia Petrova',
      username: '@anastasia_petrova',
      nationality: 'Rusa',
      avatar: 'https://images.unsplash.com/photo-1494790108755-2616b612b786?w=200&h=200&fit=crop&crop=face',
      followers: '189K',
      posts: 1247,
      rating: 4.9,
      isPremium: true,
      category: 'russian',
      tags: ['Rusa', 'IA', 'Premium', 'Rubia'],
      description: 'Modelo virtual rusa especializada en contenido elegante y sensual'
    },
    {
      id: 2,
      name: 'Kateryna Shevchenko',
      username: '@kateryna_shev',
      nationality: 'Ucraniana',
      avatar: 'https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=200&h=200&fit=crop&crop=face',
      followers: '156K',
      posts: 892,
      rating: 4.8,
      isPremium: true,
      category: 'ukrainian',
      tags: ['Ucraniana', 'IA', 'Premium', 'Pelirroja'],
      description: 'Modelo virtual ucraniana experta en contenido íntimo y romántico'
    },
    {
      id: 3,
      name: 'Svetlana Volkova',
      username: '@svetlana_volkova',
      nationality: 'Rusa',
      avatar: 'https://images.unsplash.com/photo-1544005313-94ddf0286df2?w=200&h=200&fit=crop&crop=face',
      followers: '98K',
      posts: 567,
      rating: 4.7,
      isPremium: false,
      category: 'russian',
      tags: ['Rusa', 'IA', 'Morena'],
      description: 'Modelo virtual rusa con estilo único y contenido auténtico'
    },
    {
      id: 4,
      name: 'Olena Kovalenko',
      username: '@olena_kovalenko',
      nationality: 'Ucraniana',
      avatar: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=200&h=200&fit=crop&crop=face',
      followers: '234K',
      posts: 1456,
      rating: 4.9,
      isPremium: true,
      category: 'ukrainian',
      tags: ['Ucraniana', 'IA', 'Premium', 'Top', 'Rubia'],
      description: 'Modelo virtual ucraniana número 1 en contenido premium'
    },
    {
      id: 5,
      name: 'Maria Romanova',
      username: '@maria_romanova',
      nationality: 'Rusa',
      avatar: 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=200&h=200&fit=crop&crop=face',
      followers: '167K',
      posts: 789,
      rating: 4.8,
      isPremium: true,
      category: 'russian',
      tags: ['Rusa', 'IA', 'Premium', 'Pelirroja'],
      description: 'Modelo virtual rusa especialista en fantasías eróticas'
    },
    {
      id: 6,
      name: 'Yulia Melnyk',
      username: '@yulia_melnyk',
      nationality: 'Ucraniana',
      avatar: 'https://images.unsplash.com/photo-1524504388940-b1c1722653e1?w=200&h=200&fit=crop&crop=face',
      followers: '145K',
      posts: 634,
      rating: 4.7,
      isPremium: false,
      category: 'ukrainian',
      tags: ['Ucraniana', 'IA', 'Morena'],
      description: 'Modelo virtual ucraniana con contenido fresco y auténtico'
    }
  ];

  // Contenido destacado
  const featuredContent = [
    {
      id: 1,
      title: 'Anastasia - Sesión Privada Rusa',
      thumbnail: 'https://images.unsplash.com/photo-1517841905240-472988babdf9?w=300&h=400&fit=crop',
      model: 'Anastasia Petrova',
      nationality: 'Rusa',
      views: '67K',
      likes: '3.2K',
      duration: '18:45',
      isPremium: true,
      price: '$12.99'
    },
    {
      id: 2,
      title: 'Kateryna - Behind the Scenes Ucraniana',
      thumbnail: 'https://images.unsplash.com/photo-1524504388940-b1c1722653e1?w=300&h=400&fit=crop',
      model: 'Kateryna Shevchenko',
      nationality: 'Ucraniana',
      views: '54K',
      likes: '2.8K',
      duration: '12:32',
      isPremium: false,
      price: 'Gratis'
    },
    {
      id: 3,
      title: 'Svetlana - Fantasía Rusa',
      thumbnail: 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=300&h=400&fit=crop',
      model: 'Svetlana Volkova',
      nationality: 'Rusa',
      views: '43K',
      likes: '2.1K',
      duration: '15:18',
      isPremium: true,
      price: '$8.99'
    }
  ];

  const filteredModels = selectedCategory === 'all' 
    ? featuredModels 
    : featuredModels.filter(model => model.category === selectedCategory);

  return (
    <div className="min-h-screen bg-gradient-to-br from-dark-900 via-dark-800 to-dark-900">
      {/* Hero Section */}
      <section className="relative py-20 px-4 sm:px-6 lg:px-8">
        <div className="max-w-7xl mx-auto text-center">
          <div className="mb-8">
            <h1 className="text-4xl md:text-6xl font-bold text-white mb-6">
              Descubre las
              <span className="text-transparent bg-clip-text bg-gradient-to-r from-primary-400 to-primary-600">
                {' '}Bellezas Eslavas
              </span>
              <br />
              Creadas por IA
            </h1>
            <p className="text-xl text-dark-300 max-w-3xl mx-auto">
              Modelos virtuales rusas y ucranianas generadas por inteligencia artificial. 
              Belleza eslava auténtica, contenido exclusivo y experiencias personalizadas.
            </p>
          </div>
          
          <div className="flex flex-col sm:flex-row gap-4 justify-center items-center">
            <button className="btn-primary text-lg px-8 py-4">
              <Sparkles className="w-5 h-5 mr-2" />
              Explorar Bellezas Eslavas
            </button>
            <button className="btn-secondary text-lg px-8 py-4">
              <Play className="w-5 h-5 mr-2" />
              Ver Demo
            </button>
          </div>
        </div>
      </section>

      {/* Categories Filter */}
      <section className="px-4 sm:px-6 lg:px-8 mb-12">
        <div className="max-w-7xl mx-auto">
          <div className="flex items-center justify-between mb-6">
            <h2 className="text-2xl font-bold text-white">Categorías</h2>
            <button className="flex items-center space-x-2 text-dark-300 hover:text-white transition-colors">
              <Filter className="w-4 h-4" />
              <span>Filtros</span>
            </button>
          </div>
          
          <div className="flex flex-wrap gap-3">
            {categories.map((category) => (
              <button
                key={category.id}
                onClick={() => setSelectedCategory(category.id)}
                className={`flex items-center space-x-2 px-4 py-2 rounded-full transition-all duration-200 ${
                  selectedCategory === category.id
                    ? 'bg-primary-600 text-white shadow-lg'
                    : 'bg-dark-700 text-dark-300 hover:bg-dark-600 hover:text-white'
                }`}
              >
                <span>{category.icon}</span>
                <span>{category.name}</span>
              </button>
            ))}
          </div>
        </div>
      </section>

      {/* Featured Models */}
      <section className="px-4 sm:px-6 lg:px-8 mb-16">
        <div className="max-w-7xl mx-auto">
          <h2 className="text-2xl font-bold text-white mb-8">Bellezas Eslavas Destacadas</h2>
          
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {filteredModels.map((model) => (
              <div key={model.id} className="card group hover:scale-105 transition-transform duration-200">
                <div className="relative mb-4">
                  <img
                    src={model.avatar}
                    alt={model.name}
                    className="w-full h-48 object-cover rounded-lg"
                  />
                  <div className="absolute top-2 left-2 bg-gradient-to-r from-red-500 to-blue-500 text-white px-2 py-1 rounded-full text-xs font-bold">
                    {model.nationality}
                  </div>
                  {model.isPremium && (
                    <div className="absolute top-2 right-2 bg-gradient-to-r from-yellow-400 to-yellow-600 text-black px-2 py-1 rounded-full text-xs font-bold flex items-center">
                      <Crown className="w-3 h-3 mr-1" />
                      Premium
                    </div>
                  )}
                  <div className="absolute inset-0 bg-gradient-to-t from-black/60 to-transparent rounded-lg opacity-0 group-hover:opacity-100 transition-opacity duration-200" />
                </div>
                
                <div className="text-center">
                  <h3 className="text-lg font-semibold text-white mb-1">{model.name}</h3>
                  <p className="text-dark-400 text-sm mb-2">{model.username}</p>
                  <p className="text-primary-400 text-sm font-medium mb-3">{model.nationality}</p>
                  
                  <div className="flex items-center justify-center space-x-4 text-sm text-dark-300 mb-3">
                    <span className="flex items-center">
                      <Eye className="w-4 h-4 mr-1" />
                      {model.followers}
                    </span>
                    <span className="flex items-center">
                      <MessageCircle className="w-4 h-4 mr-1" />
                      {model.posts}
                    </span>
                  </div>
                  
                  <div className="flex items-center justify-center mb-4">
                    <div className="flex items-center space-x-1">
                      {[...Array(5)].map((_, i) => (
                        <Star
                          key={i}
                          className={`w-4 h-4 ${
                            i < Math.floor(model.rating)
                              ? 'text-yellow-400 fill-current'
                              : 'text-dark-600'
                          }`}
                        />
                      ))}
                    </div>
                    <span className="text-dark-400 text-sm ml-2">{model.rating}</span>
                  </div>
                  
                  <div className="flex flex-wrap justify-center gap-1 mb-4">
                    {model.tags.map((tag, index) => (
                      <span
                        key={index}
                        className="px-2 py-1 bg-dark-700 text-dark-300 text-xs rounded-full"
                      >
                        {tag}
                      </span>
                    ))}
                  </div>
                  
                  <p className="text-dark-400 text-sm mb-4 italic">
                    "{model.description}"
                  </p>
                  
                  <Link
                    to={`/profile/${model.id}`}
                    className="btn-primary w-full"
                  >
                    Ver Perfil
                  </Link>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Featured Content */}
      <section className="px-4 sm:px-6 lg:px-8 mb-16">
        <div className="max-w-7xl mx-auto">
          <h2 className="text-2xl font-bold text-white mb-8">Contenido Eslavo Destacado</h2>
          
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {featuredContent.map((content) => (
              <div key={content.id} className="card group hover:scale-105 transition-transform duration-200">
                <div className="relative mb-4">
                  <img
                    src={content.thumbnail}
                    alt={content.title}
                    className="w-full h-48 object-cover rounded-lg"
                  />
                  <div className="absolute inset-0 bg-black/40 rounded-lg opacity-0 group-hover:opacity-100 transition-opacity duration-200 flex items-center justify-center">
                    <Play className="w-12 h-12 text-white" />
                  </div>
                  <div className="absolute bottom-2 right-2 bg-black/80 text-white px-2 py-1 rounded text-sm">
                    {content.duration}
                  </div>
                  <div className="absolute top-2 left-2 bg-gradient-to-r from-red-500 to-blue-500 text-white px-2 py-1 rounded-full text-xs font-bold">
                    {content.nationality}
                  </div>
                  {content.isPremium && (
                    <div className="absolute top-2 right-2 bg-gradient-to-r from-yellow-400 to-yellow-600 text-black px-2 py-1 rounded-full text-xs font-bold">
                      {content.price}
                    </div>
                  )}
                </div>
                
                <div>
                  <h3 className="text-lg font-semibold text-white mb-2">{content.title}</h3>
                  <p className="text-dark-400 text-sm mb-1">por {content.model}</p>
                  <p className="text-primary-400 text-sm font-medium mb-3">{content.nationality}</p>
                  
                  <div className="flex items-center justify-between text-sm text-dark-300 mb-4">
                    <span className="flex items-center">
                      <Eye className="w-4 h-4 mr-1" />
                      {content.views}
                    </span>
                    <span className="flex items-center">
                      <Heart className="w-4 h-4 mr-1" />
                      {content.likes}
                    </span>
                  </div>
                  
                  <button className="btn-primary w-full">
                    {content.isPremium ? `Comprar ${content.price}` : 'Ver Gratis'}
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="px-4 sm:px-6 lg:px-8 py-16">
        <div className="max-w-4xl mx-auto text-center">
          <div className="card bg-gradient-to-r from-primary-600 to-primary-700">
            <h2 className="text-3xl font-bold text-white mb-4">
              ¿Listo para las Bellezas Eslavas?
            </h2>
            <p className="text-primary-100 text-lg mb-8">
              Únete a miles de usuarios que ya están disfrutando del contenido de modelos virtuales rusas y ucranianas 
              generado por la IA más avanzada del mercado.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <button className="bg-white text-primary-600 font-semibold py-3 px-8 rounded-lg hover:bg-gray-100 transition-colors">
                Crear Cuenta Gratis
              </button>
              <button className="border-2 border-white text-white font-semibold py-3 px-8 rounded-lg hover:bg-white hover:text-primary-600 transition-colors">
                Ver Planes Premium
              </button>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
};

export default Home;
