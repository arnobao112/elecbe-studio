import { Routes, Route } from 'react-router-dom'
import { Layout } from './components/Layout'
import { Dashboard } from './pages/Dashboard'
import { Projects } from './pages/Projects'
import { ProjectDetail } from './pages/ProjectDetail'
import { PanelEditor } from './pages/PanelEditor'
import { SingleLineDiagram } from './pages/SingleLineDiagram'
import { RGIChecks } from './pages/RGIChecks'
import { Calculations } from './pages/Calculations'
import { Settings } from './pages/Settings'

function App() {
  return (
    <Routes>
      <Route path="/" element={<Layout />}>
        <Route index element={<Dashboard />} />
        <Route path="projects" element={<Projects />} />
        <Route path="projects/:id" element={<ProjectDetail />} />
        <Route path="panels/:panelId" element={<PanelEditor />} />
        <Route path="diagram" element={<SingleLineDiagram />} />
        <Route path="rgie" element={<RGIChecks />} />
        <Route path="calculations" element={<Calculations />} />
        <Route path="settings" element={<Settings />} />
      </Route>
    </Routes>
  )
}

export default App
