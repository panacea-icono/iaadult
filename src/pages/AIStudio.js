import React, { useState } from 'react';
import { Wand2, Download, Share2, Heart, Eye, Settings, Sparkles, Camera, Video, Image, Palette, Zap } from 'lucide-react';

const AIStudio = () => {
  const [selectedModel, setSelectedModel] = useState('anastasia');
  const [prompt, setPrompt] = useState('');
  const [isGenerating, setIsGenerating] = useState(false);
  const [generatedContent, setGeneratedContent] = useState(null);
  const [selectedStyle, setSelectedStyle] = useState('realistic');

  // Modelos de IA disponibles - Rusas y Ucranianas
  const aiModels = [
    {
      id: 'anastasia',
      name: 'Anastasia Petrova',
      nationality: 'Rusa',
      avatar: 'https://images.unsplash.com/photo-1494790108755-2616b612b786?w=100&h=100&fit=crop&crop=face',
      description: 'Modelo virtual rusa especializada en retratos sensuales y elegantes',
      specialties: ['Retratos', 'Elegante', 'Sensual', 'Rubia'],
      isPremium: true,
      accent: 'Ruso suave y seductor'
    },
    {
      id: 'kateryna',
      name: 'Kateryna Shevchenko',
      nationality: 'Ucraniana',
      avatar: 'https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=100&h=100&fit=crop&crop=face',
      description: 'Modelo virtual ucraniana experta en escenas íntimas y románticas',
      specialties: ['Íntimo', 'Romántico', 'Fantasía', 'Pelirroja'],
      isPremium: true,
      accent: 'Ucraniano dulce y apasionado'
    },
    {
      id: 'svetlana',
      name: 'Svetlana Volkova',
      nationality: 'Rusa',
      avatar: 'https://images.unsplash.com/photo-1544005313-94ddf0286df2?w=100&h=100&fit=crop&crop=face',
      description: 'Modelo virtual rusa con estilo único y contenido auténtico',
      specialties: ['Auténtico', 'Único', 'Natural', 'Morena'],
      isPremium: false,
      accent: 'Ruso natural y espontáneo'
    },
    {
      id: 'olena',
      name: 'Olena Kovalenko',
      nationality: 'Ucraniana',
      avatar: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=100&h=100&fit=crop&crop=face',
      description: 'Modelo virtual ucraniana número 1 en contenido premium',
      specialties: ['Premium', 'Exclusivo', 'Lujoso', 'Rubia'],
      isPremium: true,
      accent: 'Ucraniano refinado y sofisticado'
    },
    {
      id: 'maria',
      name: 'Maria Romanova',
      nationality: 'Rusa',
      avatar: 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=100&h=100&fit=crop&crop=face',
      description: 'Modelo virtual rusa especialista en fantasías eróticas',
      specialties: ['Fantasía', 'Erótico', 'Intenso', 'Pelirroja'],
      isPremium: true,
      accent: 'Ruso apasionado y misterioso'
    }
  ];

  // Estilos disponibles
  const styles = [
    { id: 'realistic', name: 'Realista', icon: '🎭', description: 'Fotografía realista de alta calidad' },
    { id: 'anime', name: 'Anime', icon: '🎌', description: 'Estilo manga japonés' },
    { id: 'artistic', name: 'Artístico', icon: '🎨', description: 'Pintura artística y creativa' },
    { id: 'fantasy', name: 'Fantasía', icon: '🧚', description: 'Mundo mágico y onírico' },
    { id: 'vintage', name: 'Vintage', icon: '📷', description: 'Estilo retro y clásico' },
    { id: 'modern', name: 'Moderno', icon: '💎', description: 'Contemporáneo y elegante' }
  ];

  // Prompts sugeridos para belleza eslava
  const suggestedPrompts = [
    'Mujer rusa sensual en la playa de Crimea',
    'Ucraniana elegante en lencería de seda',
    'Belleza eslava en el dormitorio de Moscú',
    'Modelo rusa en traje tradicional',
    'Ucraniana en el baño de mármol',
    'Rusa rubia en la cocina de campo',
    'Belleza eslava en el bosque de abedules',
    'Ucraniana pelirroja en el balcón de Kiev'
  ];

  const handleGenerate = async () => {
    if (!prompt.trim()) return;
    
    setIsGenerating(true);
    
    // Simulación de generación de IA
    setTimeout(() => {
      setGeneratedContent({
        id: Date.now(),
        image: 'https://images.unsplash.com/photo-1517841905240-472988babdf9?w=400&h=600&fit=crop',
        prompt: prompt,
        model: aiModels.find(m => m.id === selectedModel)?.name,
        nationality: aiModels.find(m => m.id === selectedModel)?.nationality,
        style: styles.find(s => s.id === selectedStyle)?.name,
        timestamp: new Date().toLocaleString(),
        likes: 0,
        views: 0
      });
      setIsGenerating(false);
    }, 3000);
  };

  const selectedModelData = aiModels.find(m => m.id === selectedModel);

  return (
    <div className="min-h-screen bg-gradient-to-br from-dark-900 via-dark-800 to-dark-900 py-8">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Header */}
        <div className="text-center mb-12">
          <h1 className="text-4xl md:text-5xl font-bold text-white mb-4">
            <Sparkles className="inline-block w-12 h-12 text-primary-500 mr-4" />
            Estudio de IA Eslava
          </h1>
          <p className="text-xl text-dark-300 max-w-3xl mx-auto">
            Crea contenido personalizado con las bellezas eslavas virtuales más auténticas. 
            Genera imágenes, videos y experiencias únicas con modelos rusas y ucranianas de IA.
          </p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Panel de Control */}
          <div className="lg:col-span-1">
            <div className="card sticky top-24">
              <h2 className="text-xl font-bold text-white mb-6 flex items-center">
                <Settings className="w-5 h-5 mr-2" />
                Configuración
              </h2>

              {/* Selección de Modelo */}
              <div className="mb-6">
                <label className="block text-white font-medium mb-3">Modelo Eslavo de IA</label>
                <div className="space-y-3">
                  {aiModels.map((model) => (
                    <div
                      key={model.id}
                      onClick={() => setSelectedModel(model.id)}
                      className={`p-3 rounded-lg border-2 cursor-pointer transition-all duration-200 ${
                        selectedModel === model.id
                          ? 'border-primary-500 bg-primary-500/10'
                          : 'border-dark-600 hover:border-dark-500'
                      }`}
                    >
                      <div className="flex items-center space-x-3">
                        <img
                          src={model.avatar}
                          alt={model.name}
                          className="w-10 h-10 rounded-full object-cover"
                        />
                        <div className="flex-1">
                          <div className="flex items-center space-x-2">
                            <h3 className="font-medium text-white">{model.name}</h3>
                            <span className={`px-2 py-1 rounded-full text-xs font-bold ${
                              model.nationality === 'Rusa' 
                                ? 'bg-gradient-to-r from-red-500 to-blue-500 text-white'
                                : 'bg-gradient-to-r from-yellow-400 to-blue-500 text-white'
                            }`}>
                              {model.nationality}
                            </span>
                            {model.isPremium && (
                              <span className="bg-yellow-500 text-black text-xs px-2 py-1 rounded-full font-bold">
                                Premium
                              </span>
                            )}
                          </div>
                          <p className="text-sm text-dark-400">{model.description}</p>
                          <p className="text-xs text-primary-400 italic mt-1">{model.accent}</p>
                          <div className="flex flex-wrap gap-1 mt-2">
                            {model.specialties.map((specialty, index) => (
                              <span
                                key={index}
                                className="px-2 py-1 bg-dark-700 text-dark-300 text-xs rounded-full"
                              >
                                {specialty}
                              </span>
                            ))}
                          </div>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Estilo */}
              <div className="mb-6">
                <label className="block text-white font-medium mb-3">Estilo Visual</label>
                <div className="grid grid-cols-2 gap-2">
                  {styles.map((style) => (
                    <button
                      key={style.id}
                      onClick={() => setSelectedStyle(style.id)}
                      className={`p-3 rounded-lg border-2 transition-all duration-200 ${
                        selectedStyle === style.id
                          ? 'border-primary-500 bg-primary-500/10 text-primary-400'
                          : 'border-dark-600 hover:border-dark-500 text-dark-300 hover:text-white'
                      }`}
                      title={style.description}
                    >
                      <div className="text-center">
                        <div className="text-2xl mb-1">{style.icon}</div>
                        <div className="text-sm font-medium">{style.name}</div>
                      </div>
                    </button>
                  ))}
                </div>
              </div>

              {/* Prompt */}
              <div className="mb-6">
                <label className="block text-white font-medium mb-3">Descripción del Contenido</label>
                <textarea
                  value={prompt}
                  onChange={(e) => setPrompt(e.target.value)}
                  placeholder="Describe el contenido que quieres generar con tu modelo eslavo..."
                  className="input-field w-full h-32 resize-none"
                  rows="4"
                />
                
                {/* Prompts Sugeridos */}
                <div className="mt-3">
                  <p className="text-sm text-dark-400 mb-2">Sugerencias eslavas:</p>
                  <div className="flex flex-wrap gap-2">
                    {suggestedPrompts.map((suggestion, index) => (
                      <button
                        key={index}
                        onClick={() => setPrompt(suggestion)}
                        className="px-3 py-1 bg-dark-700 text-dark-300 text-xs rounded-full hover:bg-dark-600 hover:text-white transition-colors"
                      >
                        {suggestion}
                      </button>
                    ))}
                  </div>
                </div>
              </div>

              {/* Botón de Generación */}
              <button
                onClick={handleGenerate}
                disabled={isGenerating || !prompt.trim()}
                className="w-full btn-primary text-lg py-3 disabled:opacity-50 disabled:cursor-not-allowed"
              >
                {isGenerating ? (
                  <>
                    <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white mr-2"></div>
                    Generando Belleza Eslava...
                  </>
                ) : (
                  <>
                    <Wand2 className="w-5 h-5 mr-2" />
                    Generar Contenido Eslavo
                  </>
                )}
              </button>

              {/* Información del Modelo Seleccionado */}
              {selectedModelData && (
                <div className="mt-6 p-4 bg-dark-700 rounded-lg">
                  <h3 className="font-medium text-white mb-2">Modelo Seleccionado</h3>
                  <div className="flex items-center space-x-3">
                    <img
                      src={selectedModelData.avatar}
                      alt={selectedModelData.name}
                      className="w-12 h-12 rounded-full object-cover"
                    />
                    <div>
                      <p className="font-medium text-white">{selectedModelData.name}</p>
                      <p className="text-sm text-primary-400">{selectedModelData.nationality}</p>
                      <p className="text-xs text-dark-400">{selectedModelData.description}</p>
                    </div>
                  </div>
                </div>
              )}
            </div>
          </div>

          {/* Área de Generación */}
          <div className="lg:col-span-2">
            {!generatedContent ? (
              <div className="card text-center py-20">
                <div className="w-24 h-24 mx-auto mb-6 bg-gradient-to-r from-primary-500 to-primary-600 rounded-full flex items-center justify-center">
                  <Wand2 className="w-12 h-12 text-white" />
                </div>
                <h3 className="text-2xl font-bold text-white mb-4">
                  Tu Estudio de IA Eslava Personal
                </h3>
                <p className="text-dark-300 max-w-md mx-auto mb-8">
                  Configura los parámetros en el panel izquierdo y genera contenido único 
                  con la ayuda de nuestros modelos eslavos de IA especializados.
                </p>
                <div className="flex justify-center space-x-4">
                  <div className="text-center">
                    <div className="w-16 h-16 bg-dark-700 rounded-lg flex items-center justify-center mb-2">
                      <Camera className="w-8 h-8 text-primary-400" />
                    </div>
                    <p className="text-sm text-dark-400">Imágenes</p>
                  </div>
                  <div className="text-center">
                    <div className="w-16 h-16 bg-dark-700 rounded-lg flex items-center justify-center mb-2">
                      <Video className="w-8 h-8 text-primary-400" />
                    </div>
                    <p className="text-sm text-dark-400">Videos</p>
                  </div>
                  <div className="text-center">
                    <div className="w-16 h-16 bg-dark-700 rounded-lg flex items-center justify-center mb-2">
                      <Palette className="w-8 h-8 text-primary-400" />
                    </div>
                    <p className="text-sm text-dark-400">Estilos</p>
                  </div>
                </div>
              </div>
            ) : (
              <div className="space-y-6">
                {/* Contenido Generado */}
                <div className="card">
                  <div className="relative mb-4">
                    <img
                      src={generatedContent.image}
                      alt="Contenido eslavo generado por IA"
                      className="w-full rounded-lg"
                    />
                    <div className="absolute top-4 right-4 flex space-x-2">
                      <button className="p-2 bg-black/50 rounded-full text-white hover:bg-black/70 transition-colors">
                        <Heart className="w-5 h-5" />
                      </button>
                      <button className="p-2 bg-black/50 rounded-full text-white hover:bg-black/70 transition-colors">
                        <Share2 className="w-5 h-5" />
                      </button>
                    </div>
                    <div className="absolute top-4 left-4 bg-gradient-to-r from-red-500 to-blue-500 text-white px-2 py-1 rounded-full text-xs font-bold">
                      {generatedContent.nationality}
                    </div>
                  </div>
                  
                  <div className="space-y-4">
                    <div>
                      <h3 className="text-lg font-semibold text-white mb-2">Contenido Eslavo Generado</h3>
                      <p className="text-dark-300">{generatedContent.prompt}</p>
                    </div>
                    
                    <div className="grid grid-cols-2 gap-4 text-sm">
                      <div>
                        <span className="text-dark-400">Modelo:</span>
                        <p className="text-white">{generatedContent.model}</p>
                      </div>
                      <div>
                        <span className="text-dark-400">Nacionalidad:</span>
                        <p className="text-primary-400">{generatedContent.nationality}</p>
                      </div>
                      <div>
                        <span className="text-dark-400">Estilo:</span>
                        <p className="text-white">{generatedContent.style}</p>
                      </div>
                      <div>
                        <span className="text-dark-400">Generado:</span>
                        <p className="text-white">{generatedContent.timestamp}</p>
                      </div>
                    </div>
                    
                    <div className="flex space-x-3">
                      <button className="btn-primary flex-1">
                        <Download className="w-4 h-4 mr-2" />
                        Descargar
                      </button>
                      <button className="btn-secondary flex-1">
                        <Share2 className="w-4 h-4 mr-2" />
                        Compartir
                      </button>
                    </div>
                  </div>
                </div>

                {/* Generar Nuevo */}
                <div className="card bg-gradient-to-r from-primary-600/20 to-primary-700/20 border-primary-500/30">
                  <h3 className="text-lg font-semibold text-white mb-4">¿Quieres generar más contenido eslavo?</h3>
                  <button
                    onClick={() => setGeneratedContent(null)}
                    className="btn-primary"
                  >
                    <Zap className="w-4 h-4 mr-2" />
                    Generar Nuevo
                  </button>
                </div>
              </div>
            )}
          </div>
        </div>

        {/* Características del Estudio */}
        <div className="mt-20">
          <h2 className="text-3xl font-bold text-white text-center mb-12">
            Características del Estudio de IA Eslava
          </h2>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div className="card text-center">
              <div className="w-16 h-16 bg-primary-500/20 rounded-full flex items-center justify-center mx-auto mb-4">
                <Sparkles className="w-8 h-8 text-primary-400" />
              </div>
              <h3 className="text-xl font-semibold text-white mb-3">Belleza Eslava Auténtica</h3>
              <p className="text-dark-300">
                Modelos virtuales rusas y ucranianas con características faciales y corporales auténticas.
              </p>
            </div>
            
            <div className="card text-center">
              <div className="w-16 h-16 bg-primary-500/20 rounded-full flex items-center justify-center mx-auto mb-4">
                <Palette className="w-8 h-8 text-primary-400" />
              </div>
              <h3 className="text-xl font-semibold text-white mb-3">Estilos Eslavos</h3>
              <p className="text-dark-300">
                Desde el realismo ruso hasta la fantasía ucraniana, múltiples estilos visuales auténticos.
              </p>
            </div>
            
            <div className="card text-center">
              <div className="w-16 h-16 bg-primary-500/20 rounded-full flex items-center justify-center mx-auto mb-4">
                <Settings className="w-8 h-8 text-primary-400" />
              </div>
              <h3 className="text-xl font-semibold text-white mb-3">Personalización Total</h3>
              <p className="text-dark-300">
                Controla cada aspecto de tu contenido eslavo con opciones avanzadas y precisas.
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default AIStudio;
