import { useState } from 'react'
import { ChatInterface } from './ChatInterface'
import { useAppStore } from '../store'

type View = 'chat' | 'dashboard' | 'projects' | 'diagram' | 'settings'

export function MainLayout() {
  const { theme, toggleTheme } = useAppStore()
  const [currentView, setCurrentView] = useState<View>('chat')

  const navItems: { id: View; label: string; icon: string }[] = [
    { id: 'chat', label: 'Assistant', icon: '💬' },
    { id: 'dashboard', label: 'Tableau de bord', icon: '📊' },
    { id: 'projects', label: 'Projets', icon: '📁' },
    { id: 'diagram', label: 'Schéma', icon: '📐' },
    { id: 'settings', label: 'Paramètres', icon: '⚙️' },
  ]

  return (
    <div className={`flex h-screen ${theme === 'dark' ? 'bg-gray-950 text-gray-100' : 'bg-white text-gray-900'}`}>
      {/* Sidebar */}
      <aside className={`w-64 ${theme === 'dark' ? 'bg-gray-900 border-gray-800' : 'bg-gray-50 border-gray-200'} border-r flex flex-col`}>
        {/* Logo */}
        <div className="p-6 border-b ${theme === 'dark' ? 'border-gray-800' : 'border-gray-200'}">
          <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-500 to-purple-500 bg-clip-text text-transparent">
            ElecBE Studio
          </h1>
          <p className="text-xs text-gray-500 mt-1">Conception électrique belge</p>
        </div>

        {/* Navigation */}
        <nav className="flex-1 p-4 space-y-1">
          {navItems.map((item) => (
            <button
              key={item.id}
              onClick={() => setCurrentView(item.id)}
              className={`w-full flex items-center gap-3 px-4 py-3 rounded-xl transition-all ${
                currentView === item.id
                  ? 'bg-blue-500 text-white shadow-lg shadow-blue-500/25'
                  : theme === 'dark'
                  ? 'hover:bg-gray-800 text-gray-400 hover:text-gray-100'
                  : 'hover:bg-gray-200 text-gray-600 hover:text-gray-900'
              }`}
            >
              <span className="text-xl">{item.icon}</span>
              <span className="font-medium">{item.label}</span>
            </button>
          ))}
        </nav>

        {/* Theme toggle */}
        <div className="p-4 border-t ${theme === 'dark' ? 'border-gray-800' : 'border-gray-200'}">
          <button
            onClick={toggleTheme}
            className="w-full flex items-center justify-center gap-2 px-4 py-2 rounded-xl ${theme === 'dark' ? 'hover:bg-gray-800' : 'hover:bg-gray-200'} transition-colors"
          >
            <span>{theme === 'light' ? '🌙' : '☀️'}</span>
            <span className="text-sm">{theme === 'light' ? 'Mode sombre' : 'Mode clair'}</span>
          </button>
        </div>
      </aside>

      {/* Main content */}
      <main className="flex-1 flex flex-col overflow-hidden">
        {/* Header */}
        <header className={`px-6 py-4 border-b ${theme === 'dark' ? 'border-gray-800 bg-gray-900' : 'border-gray-200 bg-white'}`}>
          <div className="flex items-center justify-between">
            <h2 className="text-xl font-semibold">
              {navItems.find((n) => n.id === currentView)?.label}
            </h2>
            <div className="flex items-center gap-2 text-sm text-gray-500">
              <span className="w-2 h-2 bg-green-500 rounded-full"></span>
              <span>En ligne</span>
            </div>
          </div>
        </header>

        {/* Content */}
        <div className="flex-1 overflow-hidden">
          {currentView === 'chat' && <ChatInterface />}
          {currentView === 'dashboard' && (
            <div className="p-6">
              <h3 className="text-lg font-semibold mb-4">Tableau de bord</h3>
              <p className="text-gray-500">Contenu à venir...</p>
            </div>
          )}
          {currentView === 'projects' && (
            <div className="p-6">
              <h3 className="text-lg font-semibold mb-4">Projets</h3>
              <p className="text-gray-500">Contenu à venir...</p>
            </div>
          )}
          {currentView === 'diagram' && (
            <div className="p-6">
              <h3 className="text-lg font-semibold mb-4">Schéma unifilaire</h3>
              <p className="text-gray-500">Contenu à venir...</p>
            </div>
          )}
          {currentView === 'settings' && (
            <div className="p-6">
              <h3 className="text-lg font-semibold mb-4">Paramètres</h3>
              <p className="text-gray-500">Contenu à venir...</p>
            </div>
          )}
        </div>
      </main>
    </div>
  )
}
