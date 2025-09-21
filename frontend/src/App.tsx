import { useState } from 'react'
import { Header } from './components/Header'
import { Hero } from './components/Hero'
import { ActionButtons } from './components/ActionButtons'
import { ChatWindow } from './components/ChatWindow'
import { Dashboard } from './components/Dashboard'
import { AnimatePresence, motion } from 'framer-motion'

function App() {
  const [view, setView] = useState<'landing' | 'chat' | 'dashboard'>('landing')

  return (
    <div className="min-h-screen text-gray-800">
      <Header onNavigate={setView} />
      <AnimatePresence mode="wait">
        {view === 'landing' && (
          <motion.main
            key="landing"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -20 }}
            className="max-w-7xl mx-auto px-4 py-12"
          >
            <Hero />
            <ActionButtons onNavigate={setView} />
          </motion.main>
        )}
        {view === 'chat' && (
          <motion.section
            key="chat"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -20 }}
            className="max-w-5xl mx-auto px-4 py-8"
          >
            <ChatWindow />
          </motion.section>
        )}
        {view === 'dashboard' && (
          <motion.section
            key="dashboard"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -20 }}
            className="max-w-7xl mx-auto px-4 py-10 space-y-8"
          >
            <Dashboard />
          </motion.section>
        )}
      </AnimatePresence>
    </div>
  )
}

export default App
