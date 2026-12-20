import { create } from 'zustand'
import type { Project, ElectricalPanel, Circuit } from '../types'

interface AppState {
  projects: Project[]
  currentProject: Project | null
  currentPanel: ElectricalPanel | null
  circuits: Circuit[]
  sidebarOpen: boolean
  assistantOpen: boolean
  theme: 'light' | 'dark'
  
  setProjects: (projects: Project[]) => void
  setCurrentProject: (project: Project | null) => void
  setCurrentPanel: (panel: ElectricalPanel | null) => void
  setCircuits: (circuits: Circuit[]) => void
  toggleSidebar: () => void
  toggleAssistant: () => void
  toggleTheme: () => void
}

export const useAppStore = create<AppState>((set) => ({
  projects: [],
  currentProject: null,
  currentPanel: null,
  circuits: [],
  sidebarOpen: true,
  assistantOpen: false,
  theme: 'light',
  
  setProjects: (projects) => set({ projects }),
  setCurrentProject: (project) => set({ currentProject: project }),
  setCurrentPanel: (panel) => set({ currentPanel: panel }),
  setCircuits: (circuits) => set({ circuits }),
  toggleSidebar: () => set((state) => ({ sidebarOpen: !state.sidebarOpen })),
  toggleAssistant: () => set((state) => ({ assistantOpen: !state.assistantOpen })),
  toggleTheme: () => set((state) => ({ theme: state.theme === 'light' ? 'dark' : 'light' })),
}))
