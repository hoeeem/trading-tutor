import { useState } from 'react'
import { HashRouter, Route, Routes } from 'react-router-dom'
import { Footer } from './components/Footer'
import { Header } from './components/Header'
import { TutorModal } from './components/TutorModal'
import { useProgress } from './hooks/useProgress'
import { HomePage } from './pages/HomePage'
import { ModulePage } from './pages/ModulePage'

export default function App() {
  const [tutorOpen, setTutorOpen] = useState(false)
  const { completed, isComplete, toggleComplete } = useProgress()

  return (
    <HashRouter>
      <div className="page">
        <Header onOpenTutor={() => setTutorOpen(true)} />
        <main className="main">
          <Routes>
            <Route
              path="/"
              element={<HomePage completed={completed} onOpenTutor={() => setTutorOpen(true)} />}
            />
            <Route
              path="/module/:slug"
              element={<ModulePage isComplete={isComplete} toggleComplete={toggleComplete} />}
            />
            <Route
              path="/module/:slug/:tab"
              element={<ModulePage isComplete={isComplete} toggleComplete={toggleComplete} />}
            />
          </Routes>
        </main>
        <Footer />
        <TutorModal open={tutorOpen} onClose={() => setTutorOpen(false)} />
      </div>
    </HashRouter>
  )
}
