import { useEffect, useState } from 'react'
import { drawingService } from '../services/api'
import { useAppStore } from '../store'

export function SingleLineDiagram() {
  const { theme } = useAppStore()
  const [svg, setSvg] = useState<string>('')
  const [loading, setLoading] = useState(false)

  const generateDemo = async () => {
    setLoading(true)
    try {
      const demoData = {
        project_name: "Maison démo",
        panel_name: "Tableau principal",
        circuits: [
          { name: "Éclairage RDC", usage: "lighting" },
          { name: "Prises RDC", usage: "sockets" },
          { name: "Éclairage étage", usage: "lighting" },
          { name: "Prises étage", usage: "sockets" },
          { name: "Four", usage: "oven" },
          { name: "Chauffe-eau", usage: "water_heater" },
        ],
      }
      const result = await drawingService.generateSingleLine(demoData)
      setSvg(result.svg)
    } catch (err) {
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    generateDemo()
  }, [])

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-2xl font-bold">Schéma unifilaire</h1>
        <button
          onClick={generateDemo}
          disabled={loading}
          className="px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600 disabled:opacity-50"
        >
          {loading ? 'Génération...' : 'Régénérer démo'}
        </button>
      </div>

      <div className={`p-6 rounded-lg ${theme === 'dark' ? 'bg-gray-800' : 'bg-white'} shadow`}>
        {svg ? (
          <div dangerouslySetInnerHTML={{ __html: svg }} className="overflow-auto" />
        ) : (
          <p className="text-gray-500">Génération du schéma...</p>
        )}
      </div>

      <div className={`p-4 rounded-lg ${theme === 'dark' ? 'bg-yellow-900/30' : 'bg-yellow-50'} border ${theme === 'dark' ? 'border-yellow-700' : 'border-yellow-200'}`}>
        <p className="text-sm">
          ⚠️ <strong>Avertissement :</strong> Les symboles utilisés sont des représentations de base.
          Ils n'ont pas été validés contre les normes NBN officielles. Pour un usage professionnel,
          faites valider les symboles par un organisme compétent.
        </p>
      </div>
    </div>
  )
}
