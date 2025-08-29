import React, { useState } from 'react';
import { Heart, Eye, Download, Share2, Filter, Grid, List, Search, Star } from 'lucide-react';

const Gallery = () => {
  const [viewMode, setViewMode] = useState('grid');
  const [selectedCategory, setSelectedCategory] = useState('all');
  const [searchQuery, setSearchQuery] = useState('');

  // Categorías de contenido
  const categories = [
    { id: 'all', name: 'Todo', icon: '🌟', count: 1247 },
    { id: 'russian', name: 'Rusas', icon: '🇷🇺', count: 589 },
    { id: 'ukrainian', name: 'Ucranianas', icon: '🇺🇦', count: 458 },
    { id: 'photos', name: 'Fotos', icon: '📸', count: 892 },
    { id: 'videos', name: 'Videos', icon: '🎥', count: 355 },
    { id: 'premium', name: 'Premium', icon: '👑', count: 234 }
  ];

  // Contenido de la galería
  const galleryContent = [
    {
      id: 1,
      title: 'Anastasia en la Playa de Crimea',
      model: 'Anastasia Petrova',
      nationality: 'Rusa',
      category: 'russian',
      type: 'photos',
      isPremium: true,
      price: '$4.99',
      image: 'https://images.unsplash.com/photo-1517841905240-472988babdf9?w=400&h=600&fit=crop',
      likes: 234,
      views: 1247,
      rating: 4.9,
      tags: ['Playa', 'Crimea', 'Rubia', 'Sensual']
    },
    {
      id: 2,
      title: 'Kateryna en Lencería de Seda',
      model: 'Kateryna Shevchenko',
      nationality: 'Ucraniana',
      category: 'ukrainian',
      type: 'photos',
      isPremium: true,
      price: '$3.99',
      image: 'https://images.unsplash.com/photo-1524504388940-b1c1722653e1?w=400&h=600&fit=crop',
      likes: 189,
      views: 892,
      rating: 4.8,
      tags: ['Lencería', 'Seda', 'Pelirroja', 'Elegante']
    },
    {
      id: 3,
      title: 'Svetlana en el Dormitorio de Moscú',
      model: 'Svetlana Volkova',
      nationality: 'Rusa',
      category: 'russian',
      type: 'photos',
      isPremium: false,
      price: 'Gratis',
      image: 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&h=600&fit=crop',
      likes: 156,
      views: 567,
      rating: 4.7,
      tags: ['Dormitorio', 'Moscú', 'Morena', 'Íntimo']
    },
    {
      id: 4,
      title: 'Olena en Traje Tradicional Ucraniano',
      model: 'Olena Kovalenko',
      nationality: 'Ucraniana',
      category: 'ukrainian',
      type: 'photos',
      isPremium: true,
      price: '$5.99',
      image: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=400&h=600&fit=crop',
      likes: 298,
      views: 1456,
      rating: 4.9,
      tags: ['Tradicional', 'Ucrania', 'Rubia', 'Cultural']
    },
    {
      id: 5,
      title: 'Maria en Fantasía Erótica',
      model: 'Maria Romanova',
      nationality: 'Rusa',
      category: 'russian',
      type: 'videos',
      isPremium: true,
      price: '$7.99',
      image: 'https://images.unsplash.com/photo-1494790108755-2616b612b786?w=400&h=600&fit=crop',
      likes: 345,
      views: 2341,
      rating: 4.9,
      tags: ['Fantasía', 'Erótico', 'Pelirroja', 'Intenso'],
      duration: '18:45'
    },
    {
      id: 6,
      title: 'Yulia en el Baño de Mármol',
      model: 'Yulia Melnyk',
      nationality: 'Ucraniana',
      category: 'ukrainian',
      type: 'photos',
      isPremium: false,
      price: 'Gratis',
      image: 'https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=400&h=600&fit=crop',
      likes: 123,
      views: 634,
      rating: 4.6,
      tags: ['Baño', 'Mármol', 'Morena', 'Sugerente']
    }
  ];

  // Filtrar contenido
  const filteredContent = galleryContent.filter(item => {
    const matchesCategory = selectedCategory === 'all' || item.category === selectedCategory;
    const matchesSearch = item.title.toLowerCase().includes(searchQuery.toLowerCase()) ||
                         item.model.toLowerCase().includes(searchQuery.toLowerCase()) ||
                         item.tags.some(tag => tag.toLowerCase().includes(searchQuery.toLowerCase()));
    return matchesCategory && matchesSearch;
  });

  return (
    <div className="min-h-screen bg-gradient-to-br from-dark-900 via-dark-800 to-dark-900 py-8">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Header */}
        <div className="text-center mb-12">
          <h1 className="text-4xl md:text-5xl font-bold text-white mb-4">
            Galería de Bellezas Eslavas
          </h1>
          <p className="text-xl text-dark-300 max-w-3xl mx-auto">
            Explora nuestra extensa colección de contenido generado por IA con las modelos virtuales 
            rusas y ucranianas más hermosas y auténticas.
          </p>
        </div>

        {/* Filtros y Búsqueda */}
        <div className="card mb-8">
          <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-4">
            {/* Búsqueda */}
            <div className="relative flex-1 max-w-md">
              <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 w-5 h-5 text-dark-400" />
              <input
                type="text"
                placeholder="Buscar en la galería..."
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className="w-full pl-10 pr-4 py-2 bg-dark-700 border border-dark-600 rounded-lg text-white placeholder-dark-400 focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
              />
            </div>

            {/* Categorías */}
            <div className="flex flex-wrap gap-2">
              {categories.map((category) => (
                <button
                  key={category.id}
                  onClick={() => setSelectedCategory(category.id)}
                  className={`flex items-center space-x-2 px-3 py-2 rounded-full transition-all duration-200 ${
                    selectedCategory === category.id
                      ? 'bg-primary-600 text-white'
                      : 'bg-dark-700 text-dark-300 hover:bg-dark-600 hover:text-white'
                  }`}
                >
                  <span>{category.icon}</span>
                  <span>{category.name}</span>
                  <span className="text-xs bg-dark-800/50 px-2 py-1 rounded-full">
                    {category.count}
                  </span>
                </button>
              ))}
            </div>

            {/* Modo de Vista */}
            <div className="flex items-center space-x-2">
              <button
                onClick={() => setViewMode('grid')}
                className={`p-2 rounded-lg transition-colors ${
                  viewMode === 'grid' ? 'bg-primary-600 text-white' : 'bg-dark-700 text-dark-300 hover:bg-dark-600'
                }`}
              >
                <Grid className="w-5 h-5" />
              </button>
              <button
                onClick={() => setViewMode('list')}
                className={`p-2 rounded-lg transition-colors ${
                  viewMode === 'list' ? 'bg-primary-600 text-white' : 'bg-dark-700 text-dark-300 hover:bg-dark-600'
                }`}
              >
                <List className="w-5 h-5" />
              </button>
            </div>
          </div>
        </div>

        {/* Contenido de la Galería */}
        <div className="mb-8">
          <div className="flex items-center justify-between mb-6">
            <h2 className="text-2xl font-bold text-white">
              {selectedCategory === 'all' ? 'Todo el Contenido' : `${categories.find(c => c.id === selectedCategory)?.name}`}
            </h2>
            <p className="text-dark-400">
              {filteredContent.length} resultados encontrados
            </p>
          </div>

          {viewMode === 'grid' ? (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
              {filteredContent.map((item) => (
                <div key={item.id} className="card group hover:scale-105 transition-transform duration-200">
                  <div className="relative mb-4">
                    <img
                      src={item.image}
                      alt={item.title}
                      className="w-full h-64 object-cover rounded-lg"
                    />
                    <div className="absolute top-2 left-2 bg-gradient-to-r from-red-500 to-blue-500 text-white px-2 py-1 rounded-full text-xs font-bold">
                      {item.nationality}
                    </div>
                    {item.isPremium && (
                      <div className="absolute top-2 right-2 bg-gradient-to-r from-yellow-400 to-yellow-600 text-black px-2 py-1 rounded-full text-xs font-bold">
                        {item.price}
                      </div>
                    )}
                    {item.type === 'videos' && (
                      <div className="absolute bottom-2 right-2 bg-black/80 text-white px-2 py-1 rounded text-sm">
                        {item.duration}
                      </div>
                    )}
                    <div className="absolute inset-0 bg-black/40 rounded-lg opacity-0 group-hover:opacity-100 transition-opacity duration-200 flex items-center justify-center">
                      <div className="flex space-x-2">
                        <button className="p-2 bg-black/50 rounded-full text-white hover:bg-black/70 transition-colors">
                          <Heart className="w-5 h-5" />
                        </button>
                        <button className="p-2 bg-black/50 rounded-full text-white hover:bg-black/70 transition-colors">
                          <Download className="w-5 h-5" />
                        </button>
                        <button className="p-2 bg-black/50 rounded-full text-white hover:bg-black/70 transition-colors">
                          <Share2 className="w-5 h-5" />
                        </button>
                      </div>
                    </div>
                  </div>
                  
                  <div>
                    <h3 className="text-lg font-semibold text-white mb-2">{item.title}</h3>
                    <p className="text-dark-400 text-sm mb-1">por {item.model}</p>
                    <p className="text-primary-400 text-sm font-medium mb-3">{item.nationality}</p>
                    
                    <div className="flex items-center justify-between text-sm text-dark-300 mb-3">
                      <span className="flex items-center">
                        <Eye className="w-4 h-4 mr-1" />
                        {item.views}
                      </span>
                      <span className="flex items-center">
                        <Heart className="w-4 h-4 mr-1" />
                        {item.likes}
                      </span>
                      <span className="flex items-center">
                        <Star className="w-4 h-4 mr-1" />
                        {item.rating}
                      </span>
                    </div>
                    
                    <div className="flex flex-wrap gap-1 mb-4">
                      {item.tags.map((tag, index) => (
                        <span
                          key={index}
                          className="px-2 py-1 bg-dark-700 text-dark-300 text-xs rounded-full"
                        >
                          {tag}
                        </span>
                      ))}
                    </div>
                    
                    <button className="btn-primary w-full">
                      {item.isPremium ? `Comprar ${item.price}` : 'Ver Gratis'}
                    </button>
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <div className="space-y-4">
              {filteredContent.map((item) => (
                <div key={item.id} className="card">
                  <div className="flex flex-col md:flex-row gap-4">
                    <div className="relative md:w-48 md:flex-shrink-0">
                      <img
                        src={item.image}
                        alt={item.title}
                        className="w-full h-48 md:h-full object-cover rounded-lg"
                      />
                      <div className="absolute top-2 left-2 bg-gradient-to-r from-red-500 to-blue-500 text-white px-2 py-1 rounded-full text-xs font-bold">
                        {item.nationality}
                      </div>
                      {item.isPremium && (
                        <div className="absolute top-2 right-2 bg-gradient-to-r from-yellow-400 to-yellow-600 text-black px-2 py-1 rounded-full text-xs font-bold">
                          {item.price}
                        </div>
                      )}
                    </div>
                    
                    <div className="flex-1">
                      <div className="flex items-start justify-between mb-3">
                        <div>
                          <h3 className="text-xl font-semibold text-white mb-1">{item.title}</h3>
                          <p className="text-dark-400 mb-1">por {item.model}</p>
                          <p className="text-primary-400 font-medium">{item.nationality}</p>
                        </div>
                        <div className="text-right">
                          <div className="flex items-center space-x-1 mb-2">
                            {[...Array(5)].map((_, i) => (
                              <Star
                                key={i}
                                className={`w-4 h-4 ${
                                  i < Math.floor(item.rating)
                                    ? 'text-yellow-400 fill-current'
                                    : 'text-dark-600'
                                }`}
                              />
                            ))}
                            <span className="text-dark-400 text-sm ml-2">{item.rating}</span>
                          </div>
                          <p className="text-sm text-dark-400">
                            {item.views} vistas • {item.likes} likes
                          </p>
                        </div>
                      </div>
                      
                      <div className="flex flex-wrap gap-1 mb-4">
                        {item.tags.map((tag, index) => (
                          <span
                            key={index}
                            className="px-2 py-1 bg-dark-700 text-dark-300 text-xs rounded-full"
                          >
                            {tag}
                          </span>
                        ))}
                      </div>
                      
                      <div className="flex space-x-3">
                        <button className="btn-primary">
                          {item.isPremium ? `Comprar ${item.price}` : 'Ver Gratis'}
                        </button>
                        <button className="btn-secondary">
                          <Heart className="w-4 h-4 mr-2" />
                          Me Gusta
                        </button>
                        <button className="btn-secondary">
                          <Download className="w-4 h-4 mr-2" />
                          Descargar
                        </button>
                      </div>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Paginación */}
        <div className="flex justify-center">
          <div className="flex items-center space-x-2">
            <button className="px-3 py-2 bg-dark-700 text-dark-300 rounded-lg hover:bg-dark-600 hover:text-white transition-colors">
              Anterior
            </button>
            <button className="px-3 py-2 bg-primary-600 text-white rounded-lg">1</button>
            <button className="px-3 py-2 bg-dark-700 text-dark-300 rounded-lg hover:bg-dark-600 hover:text-white transition-colors">2</button>
            <button className="px-3 py-2 bg-dark-700 text-dark-300 rounded-lg hover:bg-dark-600 hover:text-white transition-colors">3</button>
            <button className="px-3 py-2 bg-dark-700 text-dark-300 rounded-lg hover:bg-dark-600 hover:text-white transition-colors">
              Siguiente
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Gallery;
