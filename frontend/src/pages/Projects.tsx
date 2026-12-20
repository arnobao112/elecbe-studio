import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { projectService } from '../services/api'
import { useAppStore } from '../store'
import type { Project } from '../types'

export function Projects() {
  const { projects, setProjects, theme } = useAppStore()
  const [showForm, setShowForm] = useState(false)
  const [formData, setFormData] = useState({ name: '', address: '', client: '', building_type: 'house' })
  const navigate = useNavigate()

  useEffect(() => {
    projectService.list().then(setProjects).catch(console.error)
  }, [setProjects])

  const handleCreate = async (e: React.FormEvent) => {
    e.preventDefault()
    try {
      const project = await projectService.create(formData)
      setProjects([...projects, project])
      setShowForm(false)
      setFormData({ name: '', address: '', client: '', building_type: 'house' })
      navigate(`/projects/${project.id}`)
    } catch (err) {
      console.error(err)
    }
  }

  const handleDelete = async (id: string) => {
    if (confirm('Supprimer ce projet ?')) {
      await projectService.delete(id)
      setProjects(projects.filter((p) => p.id !== id))
    }
  }

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-2xl font-bold">Projets</h1>
        <button
          onClick={() => setShowForm(!showForm)}
          className="px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600"
        >
          + Nouveau projet
        </button>
      </div>

      {showForm && (
        <form onSubmit={handleCreate} className={`p-6 rounded-lg ${theme === 'dark' ? 'bg-gray-800' : 'bg-white'} shadow space-y-4`}>
          <h2 className="text-lg font-semibold">Nouveau projet</h2>
          <input
            type="text"
            placeholder="Nom du projet"
            value={formData.name}
            onChange={(e) => setFormData({ ...formData, name: e.target.value })}
            className={`w-full p-2 rounded ${theme === 'dark' ? 'bg-gray-700' : 'bg-gray-100'}`}
            required
          />
          <input
            type="text"
            placeholder="Adresse"
            value={formData.address}
            onChange={(e) => setFormData({ ...formData, address: e.target.value })}
            className={`w-full p-2 rounded ${theme === 'dark' ? 'bg-gray-700' : 'bg-gray-100'}`}
          />
          <input
            type="text"
            placeholder="Client"
            value={formData.client}
            onChange={(e) => setFormData({ ...formData, client: e.target.value })}
            className={`w-full p-2 rounded ${theme === 'dark' ? 'bg-gray-700' : 'bg-gray-100'}`}
          />
          <select
            value={formData.building_type}
            onChange={(e) => setFormData({ ...formData, building_type: e.target.value })}
            className={`w-full p-2 rounded ${theme === 'dark' ? 'bg-gray-700' : 'bg-gray-100'}`}
          >
            <option value="house">Maison unifamiliale</option>
            <option value="apartment">Appartement</option>
            <option value="new_build">Construction neuve</option>
            <option value="renovation">Rénovation</option>
          </select>
          <div className="flex gap-2">
            <button type="submit" className="px-4 py-2 bg-green-500 text-white rounded hover:bg-green-600">
              Créer
            </button>
            <button
              type="button"
              onClick={() => setShowForm(false)}
              className="px-4 py-2 bg-gray-500 text-white rounded hover:bg-gray-600"
            >
              Annuler
            </button>
          </div>
        </form>
      )}

      <div className="grid gap-4">
        {projects.map((project) => (
          <div
            key={project.id}
            className={`p-4 rounded-lg ${theme === 'dark' ? 'bg-gray-800' : 'bg-white'} shadow flex justify-between items-center`}
          >
            <div>
              <h3 className="font-semibold">{project.name}</h3>
              <p className="text-sm text-gray-500">{project.address || 'Adresse non spécifiée'}</p>
              <p className="text-sm text-gray-500">{project.building_type} • {project.year || 'Année non spécifiée'}</p>
            </div>
            <div className="flex gap-2">
              <button
                onClick={() => navigate(`/projects/${project.id}`)}
                className="px-3 py-1 bg-blue-500 text-white rounded hover:bg-blue-600"
              >
                Ouvrir
              </button>
              <button
                onClick={() => handleDelete(project.id)}
                className="px-3 py-1 bg-red-500 text-white rounded hover:bg-red-600"
              >
                Supprimer
              </button>
            </div>
          </div>
        ))}
        {projects.length === 0 && (
          <p className={theme === 'dark' ? 'text-gray-400' : 'text-gray-500'}>
            Aucun projet. Créez votre premier projet avec le bouton ci-dessus.
          </p>
        )}
      </div>
    </div>
  )
}
