import { useParams } from 'react-router-dom'
import { useAppStore } from '../store'

export function ProjectDetail() {
  const { id } = useParams()
  const { currentProject, theme } = useAppStore()

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold">Détail du projet</h1>
      <div className={`p-6 rounded-lg ${theme === 'dark' ? 'bg-gray-800' : 'bg-white'} shadow`}>
        <p className="text-gray-500">Projet ID: {id}</p>
        <p className="mt-4">
          Cette page affichera les détails complets du projet, l'installation électrique,
          les tableaux, circuits et équipements.
        </p>
        <p className="mt-2 text-sm text-gray-400">
          Fonctionnalité en cours de développement.
        </p>
      </div>
    </div>
  )
}
