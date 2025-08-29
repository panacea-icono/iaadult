import React from 'react';
import { Link } from 'react-router-dom';
import { Heart, Shield, Users, Sparkles, Mail, Twitter, Instagram, Youtube } from 'lucide-react';

const Footer = () => {
  const currentYear = new Date().getFullYear();

  const footerSections = [
    {
      title: 'Plataforma',
      links: [
        { name: 'Inicio', path: '/' },
        { name: 'Galería', path: '/gallery' },
        { name: 'Estudio IA', path: '/ai-studio' },
        { name: 'Modelos', path: '/models' }
      ]
    },
    {
      title: 'Modelos IA',
      links: [
        { name: 'Rusas', path: '/models/russian' },
        { name: 'Ucranianas', path: '/models/ukrainian' },
        { name: 'Premium', path: '/models/premium' },
        { name: 'Nuevas', path: '/models/new' }
      ]
    },
    {
      title: 'Soporte',
      links: [
        { name: 'Centro de Ayuda', path: '/help' },
        { name: 'Contacto', path: '/contact' },
        { name: 'FAQ', path: '/faq' },
        { name: 'Reportar Problema', path: '/report' }
      ]
    },
    {
      title: 'Legal',
      links: [
        { name: 'Términos de Servicio', path: '/terms' },
        { name: 'Política de Privacidad', path: '/privacy' },
        { name: 'Política de Cookies', path: '/cookies' },
        { name: 'DMCA', path: '/dmca' }
      ]
    }
  ];

  const socialLinks = [
    { name: 'Twitter', icon: Twitter, url: 'https://twitter.com' },
    { name: 'Instagram', icon: Instagram, url: 'https://instagram.com' },
    { name: 'YouTube', icon: Youtube, url: 'https://youtube.com' },
    { name: 'Email', icon: Mail, url: 'mailto:contact@aiadult.com' }
  ];

  return (
    <footer className="bg-dark-800 border-t border-dark-700">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        {/* Sección Principal */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-6 gap-8 mb-8">
          {/* Logo y Descripción */}
          <div className="lg:col-span-2">
            <div className="flex items-center space-x-2 mb-4">
              <div className="w-8 h-8 bg-gradient-to-r from-primary-500 to-primary-600 rounded-lg flex items-center justify-center">
                <Sparkles className="w-5 h-5 text-white" />
              </div>
              <span className="text-xl font-bold text-white">AIAdult</span>
            </div>
            <p className="text-dark-300 mb-4 max-w-md">
              La plataforma líder en contenido de adultos generado por IA, 
              especializada en modelos virtuales rusas y ucranianas de alta calidad.
            </p>
            <div className="flex space-x-4">
              {socialLinks.map((social) => {
                const Icon = social.icon;
                return (
                  <a
                    key={social.name}
                    href={social.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="p-2 bg-dark-700 text-dark-300 rounded-lg hover:bg-primary-600 hover:text-white transition-colors"
                  >
                    <Icon className="w-5 h-5" />
                  </a>
                );
              })}
            </div>
          </div>

          {/* Enlaces de Navegación */}
          {footerSections.map((section) => (
            <div key={section.title}>
              <h3 className="text-white font-semibold mb-4">{section.title}</h3>
              <ul className="space-y-2">
                {section.links.map((link) => (
                  <li key={link.name}>
                    <Link
                      to={link.path}
                      className="text-dark-300 hover:text-white transition-colors text-sm"
                    >
                      {link.name}
                    </Link>
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>

        {/* Sección de Características */}
        <div className="border-t border-dark-700 pt-8 mb-8">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="flex items-center space-x-3">
              <div className="w-10 h-10 bg-primary-500/20 rounded-lg flex items-center justify-center">
                <Sparkles className="w-5 h-5 text-primary-400" />
              </div>
              <div>
                <h4 className="text-white font-medium">IA Avanzada</h4>
                <p className="text-dark-400 text-sm">Tecnología de última generación</p>
              </div>
            </div>
            
            <div className="flex items-center space-x-3">
              <div className="w-10 h-10 bg-primary-500/20 rounded-lg flex items-center justify-center">
                <Shield className="w-5 h-5 text-primary-400" />
              </div>
              <div>
                <h4 className="text-white font-medium">100% Seguro</h4>
                <p className="text-dark-400 text-sm">Privacidad garantizada</p>
              </div>
            </div>
            
            <div className="flex items-center space-x-3">
              <div className="w-10 h-10 bg-primary-500/20 rounded-lg flex items-center justify-center">
                <Users className="w-5 h-5 text-primary-400" />
              </div>
              <div>
                <h4 className="text-white font-medium">Comunidad</h4>
                <p className="text-dark-400 text-sm">Miles de usuarios satisfechos</p>
              </div>
            </div>
          </div>
        </div>

        {/* Sección de Newsletter */}
        <div className="border-t border-dark-700 pt-8 mb-8">
          <div className="text-center">
            <h3 className="text-xl font-semibold text-white mb-2">
              Mantente Actualizado
            </h3>
            <p className="text-dark-300 mb-4">
              Recibe las últimas noticias sobre nuevos modelos y contenido exclusivo
            </p>
            <div className="flex flex-col sm:flex-row gap-3 max-w-md mx-auto">
              <input
                type="email"
                placeholder="Tu email"
                className="flex-1 px-4 py-2 bg-dark-700 border border-dark-600 rounded-lg text-white placeholder-dark-400 focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
              />
              <button className="btn-primary whitespace-nowrap">
                Suscribirse
              </button>
            </div>
          </div>
        </div>

        {/* Línea de Separación y Copyright */}
        <div className="border-t border-dark-700 pt-8">
          <div className="flex flex-col md:flex-row items-center justify-between">
            <div className="flex items-center space-x-2 text-dark-400 text-sm mb-4 md:mb-0">
              <span>© {currentYear} AIAdult. Todos los derechos reservados.</span>
              <span>•</span>
              <span>Hecho con <Heart className="w-4 h-4 text-red-400 inline" /> en España</span>
            </div>
            
            <div className="flex items-center space-x-6 text-sm">
              <span className="text-dark-400">Modelos de IA verificados</span>
              <span className="text-dark-400">Contenido para adultos</span>
              <span className="text-dark-400">18+ solo</span>
            </div>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
