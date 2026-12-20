import { useEffect, useState } from 'react'
import { rgieService } from '../services/api'
import { useAppStore } from '../store'
import type { RGIRule } from '../types'

export function RGIChecks() {
  const { theme } = useAppStore()
  const [rules, setRules] = useState<RGIRule[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    rgieService.listRules()
      .then((data) => setRules(data.rules))
      .catch(console.error)
      .finally(() => setLoading(false))
  }, [])

  const getStatusBadge = (status: string) => {
    const colors: Record<string, string> = {
      validated: 'bg-green-500',
      non_validated: 'bg-yellow-500',
      implemented: 'bg-blue-500',
      not_implemented: 'bg-gray-500',
    }
    return colors[status] || 'bg-gray-500'
  }

  const getStatusLabel = (status: string) => {
    const labels: Record<string, string> = {
      validated: 'Validée',
      non_validated: 'Non validée',
      implemented: 'Implémentée',
      not_implemented: 'Non implémentée',
    }
    return labels[status] || status
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold">Vérifications RGIE</h1>
        <p className={theme === 'dark' ? 'text-gray-400' : 'text-gray-600'}>
          Moteur réglementaire belge — Règles RGIE
        </p>
      </div>

      <div className={`p-4 rounded-lg ${theme === 'dark' ? 'bg-red-900/30' : 'bg-red-50'} border ${theme === 'dark' ? 'border-red-700' : 'border-red-200'}`}>
        <p className="text-sm">
          ⚠️ <strong>Important :</strong> Les règles marquées "Non validée" sont des placeholders
          demonstrating l'architecture. Elles ne doivent JAMAIS être utilisées pour des décisions
          de conformité. Les sources RGIE officielles doivent être importées et validées.
        </p>
      </div>

      {loading ? (
        <p>Chargement des règles...</p>
      ) : (
        <div className="grid gap-4">
          {rules.map((rule) => (
            <div
              key={rule.id}
              className={`p-4 rounded-lg ${theme === 'dark' ? 'bg-gray-800' : 'bg-white'} shadow`}
            >
              <div className="flex justify-between items-start">
                <div>
                  <h3 className="font-semibold">{rule.id}</h3>
                  <p className="text-sm text-gray-500 mt-1">{rule.description}</p>
                  <p className="text-xs text-gray-400 mt-2">
                    Source: {rule.source.document} — {rule.source.article}
                  </p>
                </div>
                <span className={`px-2 py-1 text-xs text-white rounded ${getStatusBadge(rule.status)}`}>
                  {getStatusLabel(rule.status)}
                </span>
              </div>
              <div className="mt-2 flex gap-4 text-xs text-gray-500">
                <span>Thème: {rule.theme}</span>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
