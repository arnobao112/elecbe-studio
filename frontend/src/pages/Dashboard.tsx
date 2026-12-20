import { useAppStore } from '../store'
import { useEffect, useState } from 'react'
import { healthService } from '../services/api'

export function Dashboard() {
  const { projects, theme } = useAppStore()
  const [health, setHealth] = useState<{ status: string; version: string } | null>(null)

  useEffect(() => {
    healthService.check().then(setHealth).catch(console.error)
  }, [])

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold mb-2">Tableau de bord</h1>
        <p className={theme === 'dark' ? 'text-gray-400' : 'text-gray-600'}>
          Bienvenue dans ElecBE Studio — Conception électrique résidentielle belge
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className={`p-6 rounded-lg ${theme === 'dark' ? 'bg-gray-800' : 'bg-white'} shadow`}>
          <div className="text-3xl font-bold text-blue-500">{projects.length}</div>
          <div className={theme === 'dark' ? 'text-gray-400' : 'text-gray-600'}>Projets</div>
        </div>
        <div className={`p-6 rounded-lg ${theme === 'dark' ? 'bg-gray-800' : 'bg-white'} shadow`}>
          <div className="text-3xl font-bold text-green-500">{health?.status === 'ok' ? '✓' : '✗'}</div>
          <div className={theme === 'dark' ? 'text-gray-400' : 'text-gray-600'}>API {health?.version || '...'}</div>
        </div>
        <div className={`p-6 rounded-lg ${theme === 'dark' ? 'bg-gray-800' : 'bg-white'} shadow`}>
          <div className="text-3xl font-bold text-purple-500">RGIE</div>
          <div className={theme === 'dark' ? 'text-gray-400' : 'text-gray-600'}>Moteur réglementaire</div>
        </div>
      </div>

      <div className={`p-6 rounded-lg ${theme === 'dark' ? 'bg-gray-800' : 'bg-white'} shadow`}>
        <h2 className="text-lg font-semibold mb-4">Projets récents</h2>
        {projects.length === 0 ? (
          <p className={theme === 'dark' ? 'text-gray-400' : 'text-gray-500'}>
            Aucun projet. Créez votre premier projet dans la section Projets.
          </p>
        ) : (
          <ul className="space-y-2">
            {projects.slice(0, 5).map((p) => (
              <li key={p.id} className="flex justify-between items-center p-2 rounded hover:bg-gray-100 dark:hover:bg-gray-700">
                <span>{p.name}</span>
                <span className="text-sm text-gray-500">{p.building_type || 'Non spécifié'}</span>
              </li>
            ))}
          </ul>
        )}
      </div>
    </div>
  )
}
