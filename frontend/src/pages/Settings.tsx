import { useAppStore } from '../store'

export function Settings() {
  const { theme, toggleTheme } = useAppStore()

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold">Paramètres</h1>

      <div className={`p-6 rounded-lg ${theme === 'dark' ? 'bg-gray-800' : 'bg-white'} shadow`}>
        <h2 className="text-lg font-semibold mb-4">Apparence</h2>
        <button
          onClick={toggleTheme}
          className="px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600"
        >
          Basculer vers le mode {theme === 'light' ? 'sombre' : 'clair'}
        </button>
      </div>

      <div className={`p-6 rounded-lg ${theme === 'dark' ? 'bg-gray-800' : 'bg-white'} shadow`}>
        <h2 className="text-lg font-semibold mb-4">Intelligence Artificielle</h2>
        <div className="space-y-4">
          <div>
            <label className="block text-sm font-medium mb-1">Fournisseur IA</label>
            <select
              className={`w-full p-2 rounded ${theme === 'dark' ? 'bg-gray-700' : 'bg-gray-100'}`}
              disabled
            >
              <option>Ollama (local)</option>
              <option>API Mistral</option>
              <option>Désactivé</option>
            </select>
          </div>
          <p className="text-sm text-gray-500">
            La configuration IA sera disponible dans une version future.
            Actuellement, l'assistant est désactivé.
          </p>
        </div>
      </div>

      <div className={`p-6 rounded-lg ${theme === 'dark' ? 'bg-gray-800' : 'bg-white'} shadow`}>
        <h2 className="text-lg font-semibold mb-4">À propos</h2>
        <p className="text-sm">
          <strong>ElecBE Studio</strong> v0.1.0<br />
          Conception électrique résidentielle belge<br />
          © 2024 — Logiciel en développement actif
        </p>
      </div>
    </div>
  )
}
