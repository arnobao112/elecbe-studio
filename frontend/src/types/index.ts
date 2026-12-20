export interface Project {
  id: string
  name: string
  address?: string
  client?: string
  installer?: string
  building_type?: string
  year?: number
  is_renovation: boolean
  created_at: string
  updated_at: string
}

export interface Installation {
  id: string
  project_id: string
  connection_type: string
  network_operator?: string
  earth_connection?: string
  regulation_version: string
}

export interface Supply {
  id: string
  installation_id: string
  voltage: number
  phases: number
  has_neutral: boolean
  frequency: number
  max_current?: number
  contracted_power?: number
}

export interface ElectricalPanel {
  id: string
  installation_id: string
  name: string
  panel_type: string
  location?: string
  rows: number
  modules_per_row: number
}

export interface Circuit {
  id: string
  panel_id: string
  differential_id?: string
  name: string
  usage: string
  location?: string
  position: number
  phases: string
  is_dedicated: boolean
}

export interface Differential {
  id: string
  panel_id: string
  name?: string
  rating: number
  type: string
  phases: number
  position?: number
}

export interface Protection {
  id: string
  circuit_id: string
  protection_type: string
  rating: number
  breaking_capacity?: number
  curve: string
  poles: number
}

export interface Cable {
  id: string
  circuit_id: string
  cross_section: number
  conductors: number
  length?: number
  cable_type: string
  installation_method: string
}

export interface Equipment {
  id: string
  circuit_id: string
  name: string
  equipment_type?: string
  power?: number
  location?: string
  manufacturer?: string
  reference?: string
}

export interface ElectricalPoint {
  id: string
  circuit_id: string
  point_type: string
  location?: string
  room?: string
  x: number
  y: number
  floor: number
  label?: string
}

export interface CalculationResult {
  formula: string
  inputs: Record<string, unknown>
  result: number
  unit: string
  hypotheses: string[]
  limits: string[]
  missing_data: string[]
  is_definitive: boolean
}

export interface VoltageDropResult {
  voltage_drop_percent: number
  voltage_drop_volts: number
  is_acceptable: boolean
  min_cross_section: number
}

export interface RGIRule {
  id: string
  theme: string
  description: string
  source: {
    document: string
    article: string
    version: string
    effective_date: string
    url?: string
  }
  status: string
  conditions: string[]
  exceptions: string[]
}

export interface SymbolInfo {
  name: string
  validated: boolean
  width: number
  height: number
}
