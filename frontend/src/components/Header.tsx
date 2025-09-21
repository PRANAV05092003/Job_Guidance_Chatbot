import { FC } from 'react'
import { BrainCircuit, MessageCircle, LayoutGrid } from 'lucide-react'

export const Header: FC<{ onNavigate: (v: 'landing' | 'chat' | 'dashboard') => void }> = ({ onNavigate }) => {
  return (
    <header className="sticky top-0 z-20 backdrop-blur bg-white/60 border-b">
      <div className="max-w-7xl mx-auto px-4 py-4 flex items-center justify-between">
        <div className="flex items-center gap-2">
          <BrainCircuit className="text-primary" />
          <span className="font-bold text-lg">Job Guidance</span>
        </div>
        <nav className="flex gap-4">
          <button className="btn" onClick={() => onNavigate('landing')}>Home</button>
          <button className="btn" onClick={() => onNavigate('chat')}><MessageCircle className="inline mr-2" size={18}/>Chat</button>
          <button className="btn btn-primary" onClick={() => onNavigate('dashboard')}><LayoutGrid className="inline mr-2" size={18}/>Dashboard</button>
        </nav>
      </div>
    </header>
  )
}
