import { useState } from 'react'
import { calculationService } from '../services/api'
import { useAppStore } from '../store'
import type { CalculationResult, VoltageDropResult } from '../types'

export function Calculations() {
  const { theme } = useAppStore()
  const [currentResult, setCurrentResult] = useState<CalculationResult | null>(null)
  const [dropResult, setDropResult] = useState<VoltageDropResult | null>(null)
  const [loading, setLoading] = useState(false)

  const [currentForm, setCurrentForm] = useState({
    power_watts: 2000,
    voltage: 230,
    power_factor: 1.0,
    phases: 1,
  })

  const [dropForm, setDropForm] = useState({
    current: 16,
    length: 20,
    cross_section: 2.5,
    voltage: 230,
    phases: 1,
  })

  const calculateCurrent = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)
    try {
      const result = await calculationService.current(currentForm)
      setCurrentResult(result)
    } catch (err) {
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const calculateDrop = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)
    try {
      const result = await calculationService.voltageDrop(dropForm)
      setDropResult(result)
    } catch (err) {
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const inputClass = `w-full p-2 rounded ${theme === 'dark' ? 'bg-gray-700' : 'bg-gray-100'}`
  const labelClass = `block text-sm font-medium mb-1 ${theme === 'dark' ? 'text-gray-300' : 'text-gray-700'}`

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold">Notes de calcul</h1>

      <div className="grid md:grid-cols-2 gap-6">
        {/* Current calculation */}
        <div className={`p-6 rounded-lg ${theme === 'dark' ? 'bg-gray-800' : 'bg-white'} shadow`}>
          <h2 className="text-lg font-semibold mb-4">Calcul de courant</h2>
          <form onSubmit={calculateCurrent} className="space-y-4">
            <div>
              <label className={labelClass}>Puissance (W)</label>
              <input
                type="number"
                value={currentForm.power_watts}
                onChange={(e) => setCurrentForm({ ...currentForm, power_watts: Number(e.target.value) })}
                className={inputClass}
              />
            </div>
            <div>
              <label className={labelClass}>Tension (V)</label>
              <input
                type="number"
                value={currentForm.voltage}
                onChange={(e) => setCurrentForm({ ...currentForm, voltage: Number(e.target.value) })}
                className={inputClass}
              />
            </div>
            <div>
              <label className={labelClass}>Facteur de puissance</label>
              <input
                type="number"
                step="0.01"
                value={currentForm.power_factor}
                onChange={(e) => setCurrentForm({ ...currentForm, power_factor: Number(e.target.value) })}
                className={inputClass}
              />
            </div>
            <div>
              <label className={labelClass}>Phases</label>
              <select
                value={currentForm.phases}
                onChange={(e) => setCurrentForm({ ...currentForm, phases: Number(e.target.value) })}
                className={inputClass}
              >
                <option value={1}>Monophasé</option>
                <option value={3}>Triphasé</option>
              </select>
            </div>
            <button
              type="submit"
              disabled={loading}
              className="w-full px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600 disabled:opacity-50"
            >
              Calculer
            </button>
          </form>

          {currentResult && (
            <div className={`mt-4 p-4 rounded ${theme === 'dark' ? 'bg-gray-700' : 'bg-gray-50'}`}>
              <h3 className="font-semibold">Résultat</h3>
              <p className="text-2xl font-bold text-blue-500 mt-2">
                {currentResult.result} {currentResult.unit}
              </p>
              <p className="text-sm mt-2">Formule: {currentResult.formula}</p>
              {currentResult.hypotheses.length > 0 && (
                <div className="mt-2">
                  <p className="text-xs font-semibold">Hypothèses:</p>
                  <ul className="text-xs list-disc list-inside">
                    {currentResult.hypotheses.map((h, i) => <li key={i}>{h}</li>)}
                  </ul>
                </div>
              )}
            </div>
          )}
        </div>

        {/* Voltage drop calculation */}
        <div className={`p-6 rounded-lg ${theme === 'dark' ? 'bg-gray-800' : 'bg-white'} shadow`}>
          <h2 className="text-lg font-semibold mb-4">Chute de tension</h2>
          <form onSubmit={calculateDrop} className="space-y-4">
            <div>
              <label className={labelClass}>Courant (A)</label>
              <input
                type="number"
                value={dropForm.current}
                onChange={(e) => setDropForm({ ...dropForm, current: Number(e.target.value) })}
                className={inputClass}
              />
            </div>
            <div>
              <label className={labelClass}>Longueur (m)</label>
              <input
                type="number"
                value={dropForm.length}
                onChange={(e) => setDropForm({ ...dropForm, length: Number(e.target.value) })}
                className={inputClass}
              />
            </div>
            <div>
              <label className={labelClass}>Section (mm²)</label>
              <select
                value={dropForm.cross_section}
                onChange={(e) => setDropForm({ ...dropForm, cross_section: Number(e.target.value) })}
                className={inputClass}
              >
                {[1.5, 2.5, 4, 6, 10, 16, 25].map((s) => (
                  <option key={s} value={s}>{s} mm²</option>
                ))}
              </select>
            </div>
            <button
              type="submit"
              disabled={loading}
              className="w-full px-4 py-2 bg-green-500 text-white rounded hover:bg-green-600 disabled:opacity-50"
            >
              Calculer
            </button>
          </form>

          {dropResult && (
            <div className={`mt-4 p-4 rounded ${theme === 'dark' ? 'bg-gray-700' : 'bg-gray-50'}`}>
              <h3 className="font-semibold">Résultat</h3>
              <p className="text-2xl font-bold mt-2">
                <span className={dropResult.is_acceptable ? 'text-green-500' : 'text-red-500'}>
                  {dropResult.voltage_drop_percent}%
                </span>
              </p>
              <p className="text-sm mt-1">{dropResult.voltage_drop_volts} V de chute</p>
              <p className={`text-sm mt-2 font-semibold ${dropResult.is_acceptable ? 'text-green-500' : 'text-red-500'}`}>
                {dropResult.is_acceptable ? '✓ Acceptable (< 5%)' : '✗ Non acceptable (> 5%)'}
              </p>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
