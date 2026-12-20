import { useState } from 'react'
import { useAppStore } from '../store'

type View = 'projects' | 'installation' | 'panels' | 'single-line' | 'floor-plans' | 'checks' | 'documents' | 'regulations' | 'settings'

interface NavItem {
  id: View
  label: string
  icon: string
}

const navItems: NavItem[] = [
  { id: 'projects', label: 'Projets', icon: '📁' },
  { id: 'installation', label: 'Installation', icon: '🏠' },
  { id: 'panels', label: 'Tableaux', icon: '📊' },
  { id: 'single-line', label: 'Unifilaire', icon: '📐' },
  { id: 'floor-plans', label: 'Plan de position', icon: '🗺️' },
  { id: 'checks', label: 'Vérifications', icon: '✅' },
  { id: 'documents', label: 'Documents', icon: '📄' },
  { id: 'regulations', label: 'Référentiel', icon: '📚' },
  { id: 'settings', label: 'Paramètres', icon: '⚙️' },
]

export function EditorLayout() {
  const { theme, toggleTheme, assistantOpen, toggleAssistant } = useAppStore()
  const [currentView, setCurrentView] = useState<View>('projects')
  const [selectedProject, setSelectedProject] = useState<string | null>(null)

  const isDark = theme === 'dark'

  return (
    <div className={`flex h-screen ${isDark ? 'bg-dark-bg text-dark-text' : 'bg-light-bg text-light-text'}`}>
      {/* Left Sidebar - Navigation */}
      <aside className={`w-56 ${isDark ? 'bg-dark-panel border-dark-border' : 'bg-light-panel border-light-border'} border-r flex flex-col`}>
        {/* Logo */}
        <div className="p-4 border-b ${isDark ? 'border-dark-border' : 'border-light-border'}">
          <h1 className={`text-lg font-bold ${isDark ? 'text-dark-accent' : 'text-light-accent'}`}>
            ElecBE Studio
          </h1>
          <p className={`text-xs ${isDark ? 'text-dark-secondary' : 'text-light-secondary'} mt-0.5`}>
            Conception électrique belge
          </p>
        </div>

        {/* Project selector */}
        <div className="p-3 border-b ${isDark ? 'border-dark-border' : 'border-light-border'}">
          <select
            value={selectedProject || ''}
            onChange={(e) => setSelectedProject(e.target.value || null)}
            className={`w-full p-2 text-sm rounded-md ${isDark ? 'bg-dark-bg border-dark-border' : 'bg-light-bg border-light-border'} border`}
          >
            <option value="">Sélectionner un projet...</option>
            <option value="demo1">Maison de démonstration</option>
            <option value="demo2">Appartement démo</option>
          </select>
        </div>

        {/* Navigation */}
        <nav className="flex-1 p-2 space-y-0.5 overflow-y-auto">
          {navItems.map((item) => (
            <button
              key={item.id}
              onClick={() => setCurrentView(item.id)}
              className={`w-full flex items-center gap-2 px-3 py-2 rounded-md text-sm transition-colors ${
                currentView === item.id
                  ? isDark
                    ? 'bg-dark-accent text-dark-bg'
                    : 'bg-light-accent text-white'
                  : isDark
                  ? 'hover:bg-dark-bg text-dark-secondary hover:text-dark-text'
                  : 'hover:bg-light-bg text-light-secondary hover:text-light-text'
              }`}
            >
              <span>{item.icon}</span>
              <span>{item.label}</span>
            </button>
          ))}
        </nav>

        {/* Theme toggle */}
        <div className="p-2 border-t ${isDark ? 'border-dark-border' : 'border-light-border'}">
          <button
            onClick={toggleTheme}
            className={`w-full flex items-center justify-center gap-2 px-3 py-2 rounded-md text-sm ${isDark ? 'hover:bg-dark-bg' : 'hover:bg-light-bg'} transition-colors`}
          >
            <span>{isDark ? '☀️' : '🌙'}</span>
            <span>{isDark ? 'Clair' : 'Sombre'}</span>
          </button>
        </div>
      </aside>

      {/* Center - Main workspace */}
      <main className="flex-1 flex flex-col overflow-hidden">
        {/* Top header */}
        <header className={`px-4 py-3 border-b ${isDark ? 'bg-dark-panel border-dark-border' : 'bg-light-panel border-light-border'} flex items-center justify-between`}>
          <div className="flex items-center gap-3">
            <h2 className="font-semibold">
              {navItems.find((n) => n.id === currentView)?.label}
            </h2>
            {selectedProject && (
              <span className={`text-sm ${isDark ? 'text-dark-secondary' : 'text-light-secondary'}`}>
                / {selectedProject}
              </span>
            )}
          </div>
          <div className="flex items-center gap-2">
            <span className={`text-xs ${isDark ? 'text-dark-secondary' : 'text-light-secondary'}`}>
              ● Enregistré
            </span>
            <button className={`p-1.5 rounded ${isDark ? 'hover:bg-dark-bg' : 'hover:bg-light-bg'}`}>
              ⟲
            </button>
            <button className={`p-1.5 rounded ${isDark ? 'hover:bg-dark-bg' : 'hover:bg-light-bg'}`}>
              ⟳
            </button>
            <button className={`px-3 py-1.5 text-sm rounded-md ${isDark ? 'bg-dark-accent text-dark-bg' : 'bg-light-accent text-white'} hover:opacity-90`}>
              Exporter
            </button>
          </div>
        </header>

        {/* Main content area */}
        <div className="flex-1 flex overflow-hidden">
          {/* Canvas area */}
          <div className="flex-1 p-4 overflow-auto">
            {currentView === 'projects' && <ProjectsView isDark={isDark} />}
            {currentView === 'installation' && <InstallationView isDark={isDark} />}
            {currentView === 'panels' && <PanelsView isDark={isDark} />}
            {currentView === 'single-line' && <SingleLineView isDark={isDark} />}
            {currentView === 'floor-plans' && <FloorPlansView isDark={isDark} />}
            {currentView === 'checks' && <ChecksView isDark={isDark} />}
            {currentView === 'documents' && <DocumentsView isDark={isDark} />}
            {currentView === 'regulations' && <RegulationsView isDark={isDark} />}
            {currentView === 'settings' && <SettingsView isDark={isDark} />}
          </div>

          {/* Right Inspector */}
          <aside className={`w-64 ${isDark ? 'bg-dark-panel border-dark-border' : 'bg-light-panel border-light-border'} border-l p-4 overflow-y-auto`}>
            <h3 className="font-semibold mb-3">Propriétés</h3>
            <p className={`text-sm ${isDark ? 'text-dark-secondary' : 'text-light-secondary'}`}>
              Sélectionnez un élément pour voir ses propriétés.
            </p>
          </aside>
        </div>

        {/* Bottom Assistant Panel */}
        {assistantOpen && (
          <div className={`border-t ${isDark ? 'bg-dark-panel border-dark-border' : 'bg-light-panel border-light-border'} p-3`}>
            <div className="flex items-center justify-between mb-2">
              <h3 className="text-sm font-semibold">Assistant</h3>
              <button onClick={toggleAssistant} className="text-gray-500 hover:text-gray-700">✕</button>
            </div>
            <div className="flex gap-2">
              <input
                type="text"
                placeholder="Décrivez une modification..."
                className={`flex-1 px-3 py-2 text-sm rounded-md ${isDark ? 'bg-dark-bg border-dark-border' : 'bg-light-bg border-light-border'} border`}
              />
              <button className={`px-4 py-2 text-sm rounded-md ${isDark ? 'bg-dark-accent text-dark-bg' : 'bg-light-accent text-white'}`}>
                Prévisualiser
              </button>
            </div>
          </div>
        )}

        {/* Status bar */}
        <div className={`px-4 py-2 border-t ${isDark ? 'bg-dark-panel border-dark-border' : 'bg-light-panel border-light-border'} flex items-center justify-between text-xs ${isDark ? 'text-dark-secondary' : 'text-light-secondary'}`}>
          <div className="flex items-center gap-4">
            <span>📋 Données manquantes: 0</span>
            <span>📝 Révision: r1</span>
            <span>⚠️ Dossier provisoire</span>
          </div>
          <button
            onClick={toggleAssistant}
            className={`px-2 py-1 rounded ${isDark ? 'hover:bg-dark-bg' : 'hover:bg-light-bg'}`}
          >
            💬 Assistant
          </button>
        </div>
      </main>
    </div>
  )
}

// Placeholder view components

function ProjectsView({ isDark }: { isDark: boolean }) {
  return (
    <div>
      <h3 className="text-lg font-semibold mb-4">Projets</h3>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        <div className={`p-4 rounded-lg border ${isDark ? 'bg-dark-panel border-dark-border' : 'bg-light-panel border-light-border'} hover:shadow-md transition-shadow cursor-pointer`}>
          <div className="flex items-start justify-between">
            <div>
              <h4 className="font-medium">Maison de démonstration</h4>
              <p className={`text-sm mt-1 ${isDark ? 'text-dark-secondary' : 'text-light-secondary'}`}>
                Monophasé 230V • 3 chambres
              </p>
            </div>
            <span className="text-xs px-2 py-1 rounded bg-green-100 text-green-800">Actif</span>
          </div>
        </div>
        <div className={`p-4 rounded-lg border ${isDark ? 'bg-dark-panel border-dark-border' : 'bg-light-panel border-light-border'} hover:shadow-md transition-shadow cursor-pointer`}>
          <div className="flex items-start justify-between">
            <div>
              <h4 className="font-medium">Appartement démo</h4>
              <p className={`text-sm mt-1 ${isDark ? 'text-dark-secondary' : 'text-light-secondary'}`}>
                Triphasé 3×230V • Rénovation
              </p>
            </div>
            <span className="text-xs px-2 py-1 rounded bg-blue-100 text-blue-800">Brouillon</span>
          </div>
        </div>
        <button className={`p-4 rounded-lg border-2 border-dashed ${isDark ? 'border-dark-border hover:border-dark-accent' : 'border-light-border hover:border-light-accent'} flex items-center justify-center transition-colors`}>
          <span className="text-2xl">+</span>
          <span className="ml-2">Nouveau projet</span>
        </button>
      </div>
    </div>
  )
}

function InstallationView({ isDark }: { isDark: boolean }) {
  return (
    <div>
      <h3 className="text-lg font-semibold mb-4">Installation</h3>
      <div className={`p-4 rounded-lg ${isDark ? 'bg-dark-panel' : 'bg-light-panel'}`}>
        <p className={isDark ? 'text-dark-secondary' : 'text-light-secondary'}>
          Informations de l'installation à venir...
        </p>
      </div>
    </div>
  )
}

function PanelsView({ isDark }: { isDark: boolean }) {
  return (
    <div>
      <h3 className="text-lg font-semibold mb-4">Tableaux électriques</h3>
      <div className={`p-4 rounded-lg ${isDark ? 'bg-dark-panel' : 'bg-light-panel'}`}>
        <p className={isDark ? 'text-dark-secondary' : 'text-light-secondary'}>
          Éditeur de tableaux à venir...
        </p>
      </div>
    </div>
  )
}

function SingleLineView({ isDark }: { isDark: boolean }) {
  return (
    <div>
      <h3 className="text-lg font-semibold mb-4">Schéma unifilaire</h3>
      <div className={`p-4 rounded-lg ${isDark ? 'bg-dark-panel' : 'bg-light-panel'}`}>
        <p className={isDark ? 'text-dark-secondary' : 'text-light-secondary'}>
          Canvas vectoriel à venir...
        </p>
      </div>
    </div>
  )
}

function FloorPlansView({ isDark }: { isDark: boolean }) {
  return (
    <div>
      <h3 className="text-lg font-semibold mb-4">Plan de position</h3>
      <div className={`p-4 rounded-lg ${isDark ? 'bg-dark-panel' : 'bg-light-panel'}`}>
        <p className={isDark ? 'text-dark-secondary' : 'text-light-secondary'}>
          Éditeur de plans à venir...
        </p>
      </div>
    </div>
  )
}

function ChecksView({ isDark }: { isDark: boolean }) {
  return (
    <div>
      <h3 className="text-lg font-semibold mb-4">Vérifications RGIE</h3>
      <div className={`p-4 rounded-lg ${isDark ? 'bg-dark-panel' : 'bg-light-panel'}`}>
        <p className={isDark ? 'text-dark-secondary' : 'text-light-secondary'}>
          Contrôles réglementaires à venir...
        </p>
      </div>
    </div>
  )
}

function DocumentsView({ isDark }: { isDark: boolean }) {
  return (
    <div>
      <h3 className="text-lg font-semibold mb-4">Documents</h3>
      <div className={`p-4 rounded-lg ${isDark ? 'bg-dark-panel' : 'bg-light-panel'}`}>
        <p className={isDark ? 'text-dark-secondary' : 'text-light-secondary'}>
          Génération de documents à venir...
        </p>
      </div>
    </div>
  )
}

function RegulationsView({ isDark }: { isDark: boolean }) {
  return (
    <div>
      <h3 className="text-lg font-semibold mb-4">Référentiel RGIE</h3>
      <div className={`p-4 rounded-lg ${isDark ? 'bg-dark-panel' : 'bg-light-panel'}`}>
        <p className={isDark ? 'text-dark-secondary' : 'text-light-secondary'}>
          Sources réglementaires à venir...
        </p>
      </div>
    </div>
  )
}

function SettingsView({ isDark }: { isDark: boolean }) {
  return (
    <div>
      <h3 className="text-lg font-semibold mb-4">Paramètres</h3>
      <div className={`p-4 rounded-lg ${isDark ? 'bg-dark-panel' : 'bg-light-panel'}`}>
        <p className={isDark ? 'text-dark-secondary' : 'text-light-secondary'}>
          Configuration à venir...
        </p>
      </div>
    </div>
  )
}
