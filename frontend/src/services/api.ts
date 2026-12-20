import axios from 'axios'
import type {
  Project,
  Installation,
  ElectricalPanel,
  Circuit,
  CalculationResult,
  VoltageDropResult,
  RGIRule,
  SymbolInfo,
} from '../types'

const api = axios.create({
  baseURL: '/api',
  headers: { 'Content-Type': 'application/json' },
})

export const projectService = {
  list: async (): Promise<Project[]> => (await api.get('/projects')).data,
  get: async (id: string): Promise<Project> => (await api.get(`/projects/${id}`)).data,
  create: async (data: Partial<Project>): Promise<Project> => (await api.post('/projects', data)).data,
  delete: async (id: string): Promise<void> => (await api.delete(`/projects/${id}`)).data,
}

export const installationService = {
  create: async (projectId: string, data: Partial<Installation>): Promise<Installation> =>
    (await api.post(`/projects/${projectId}/installation`, data)).data,
}

export const panelService = {
  list: async (installationId: string): Promise<ElectricalPanel[]> =>
    (await api.get(`/installations/${installationId}/panels`)).data,
  create: async (installationId: string, data: Partial<ElectricalPanel>): Promise<ElectricalPanel> =>
    (await api.post(`/installations/${installationId}/panels`, data)).data,
}

export const circuitService = {
  list: async (panelId: string): Promise<Circuit[]> =>
    (await api.get(`/panels/${panelId}/circuits`)).data,
  create: async (panelId: string, data: Partial<Circuit>): Promise<Circuit> =>
    (await api.post(`/panels/${panelId}/circuits`, data)).data,
}

export const calculationService = {
  current: async (data: {
    power_watts: number
    voltage?: number
    power_factor?: number
    phases?: number
  }): Promise<CalculationResult> => (await api.post('/calculations/current', data)).data,
  voltageDrop: async (data: {
    current: number
    length: number
    cross_section: number
    voltage?: number
    phases?: number
  }): Promise<VoltageDropResult> => (await api.post('/calculations/voltage-drop', data)).data,
  recommendCrossSection: async (data: {
    current: number
    length: number
    cross_section: number
    voltage?: number
    phases?: number
  }): Promise<unknown> => (await api.post('/calculations/recommend-cross-section', data)).data,
}

export const rgieService = {
  listRules: async (): Promise<{ rules: RGIRule[]; total_rules: number; validated_rules: number }> =>
    (await api.get('/rgie/rules')).data,
  check: async (installationData: Record<string, unknown>): Promise<unknown> =>
    (await api.post('/rgie/check', installationData)).data,
}

export const drawingService = {
  listSymbols: async (): Promise<SymbolInfo[]> => (await api.get('/drawing/symbols')).data,
  generateSingleLine: async (data: Record<string, unknown>): Promise<{ svg: string }> =>
    (await api.post('/drawing/single-line', data)).data,
  generatePanelLayout: async (data: Record<string, unknown>): Promise<{ svg: string }> =>
    (await api.post('/drawing/panel-layout', data)).data,
}

export const healthService = {
  check: async (): Promise<{ status: string; service: string; version: string }> =>
    (await api.get('/health')).data,
}
