import { useParams } from 'react-router-dom'
import { useAppStore } from '../store'

export function PanelEditor() {
  const { panelId } = useParams()
  const { theme } = useAppStore()

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold">Éditeur de tableau électrique</h1>
      <div className={`p-6 rounded-lg ${theme === 'dark' ? 'bg-gray-800' : 'bg-white'} shadow`}>
        <p className="text-gray-500">Tableau ID: {panelId}</p>
        <p className="mt-4">
          Cet éditeur permettra de gérer les différentiels, disjoncteurs, circuits,
          et la disposition modulaire du tableau électrique.
        </p>
        <p className="mt-2 text-sm text-gray-400">
          Fonctionnalité en cours de développement.
        </p>
      </div>
    </div>
  )
}
