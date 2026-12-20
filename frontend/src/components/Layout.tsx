import { Outlet, NavLink, useNavigate } from 'react-router-dom'
import { useAppStore } from '../store'
import { useEffect } from 'react'
import { projectService, healthService } from '../services/api'

const navItems = [
  { path: '/', label: 'Tableau de bord', icon: '📊' },
  { path: '/projects', label: 'Projets', icon: '📁' },
  { path: '/diagram', label: 'Schéma unifilaire', icon: '📐' },
  { path: '/rgie', label: 'Vérifications RGIE', icon: '✅' },
  { path: '/calculations', label: 'Notes de calcul', icon: '🧮' },
  { path: '/settings', label: 'Paramètres', icon: '⚙️' },
]

export function Layout() {
  const { sidebarOpen, toggleSidebar, assistantOpen, toggleAssistant, theme, toggleTheme, setProjects } = useAppStore()
  const navigate = useNavigate()

  useEffect(() => {
    projectService.list().then(setProjects).catch(console.error)
    healthService.check().then(console.log).catch(console.error)
  }, [setProjects])

  return (
    <div className={`flex h-screen ${theme === 'dark' ? 'bg-gray-900 text-white' : 'bg-gray-50 text-gray-900'}`}>
      {/* Sidebar */}
      <aside className={`${sidebarOpen ? 'w-64' : 'w-16'} transition-all duration-200 ${theme === 'dark' ? 'bg-gray-800' : 'bg-white'} border-r ${theme === 'dark' ? 'border-gray-700' : 'border-gray-200'} flex flex-col`}>
        <div className="p-4 flex items-center justify-between">
          {sidebarOpen && <h1 className="text-xl font-bold">ElecBE Studio</h1>}
          <button onClick={toggleSidebar} className="p-2 rounded hover:bg-gray-200 dark:hover:bg-gray-700">
            {sidebarOpen ? '◀' : '▶'}
          </button>
        </div>
        <nav className="flex-1 px-2">
          {navItems.map((item) => (
            <NavLink
              key={item.path}
              to={item.path}
              className={({ isActive }) =>
                `flex items-center gap-3 px-3 py-2 my-1 rounded-lg transition-colors ${
                  isActive
                    ? 'bg-blue-500 text-white'
                    : theme === 'dark'
                    ? 'hover:bg-gray-700'
                    : 'hover:bg-gray-100'
                }`
              }
            >
              <span className="text-lg">{item.icon}</span>
              {sidebarOpen && <span>{item.label}</span>}
            </NavLink>
          ))}
        </nav>
        <div className="p-2 border-t ${theme === 'dark' ? 'border-gray-700' : 'border-gray-200'}">
          <button
            onClick={toggleTheme}
            className="w-full p-2 rounded hover:bg-gray-200 dark:hover:bg-gray-700 flex items-center gap-2"
          >
            <span>{theme === 'light' ? '🌙' : '☀️'}</span>
            {sidebarOpen && <span>{theme === 'light' ? 'Sombre' : 'Clair'}</span>}
          </button>
        </div>
      </aside>

      {/* Main content */}
      <main className="flex-1 flex flex-col overflow-hidden">
        <header className={`${theme === 'dark' ? 'bg-gray-800' : 'bg-white'} border-b ${theme === 'dark' ? 'border-gray-700' : 'border-gray-200'} p-4 flex items-center justify-between`}>
          <h2 className="text-lg font-semibold">Espace de travail</h2>
          <button
            onClick={toggleAssistant}
            className="px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600"
          >
            🤖 Assistant IA
          </button>
        </header>
        <div className="flex-1 overflow-auto p-6">
          <Outlet />
        </div>
      </main>

      {/* AI Assistant Panel */}
      {assistantOpen && (
        <aside className="w-80 ${theme === 'dark' ? 'bg-gray-800' : 'bg-white'} border-l ${theme === 'dark' ? 'border-gray-700' : 'border-gray-200'} flex flex-col">
          <div className="p-4 border-b ${theme === 'dark' ? 'border-gray-700' : 'border-gray-200'} flex items-center justify-between">
            <h3 className="font-semibold">Assistant IA</h3>
            <button onClick={toggleAssistant} className="p-1 rounded hover:bg-gray-200 dark:hover:bg-gray-700">✕</button>
          </div>
          <div className="flex-1 p-4 overflow-auto">
            <p className={theme === 'dark' ? 'text-gray-400' : 'text-gray-500'}>
              L'assistant IA sera disponible prochainement. Configurez Ollama ou l'API Mistral dans les paramètres.
            </p>
          </div>
          <div className="p-4 border-t ${theme === 'dark' ? 'border-gray-700' : 'border-gray-200'}">
            <input
              type="text"
              placeholder="Décrivez votre besoin..."
              className={`w-full p-2 rounded ${theme === 'dark' ? 'bg-gray-700' : 'bg-gray-100'}`}
              disabled
            />
          </div>
        </aside>
      )}
    </div>
  )
}
