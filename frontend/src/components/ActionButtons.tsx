import { FC, useState } from 'react'
import { useAppDispatch } from '../hooks'
import { analyzeJob } from '../store/slices/analysisSlice'
import { generatePlan } from '../store/slices/planSlice'
import { fetchMasterkey } from '../store/slices/masterkeySlice'
import { fetchMotivation } from '../store/slices/motivateSlice'
import { Rocket, FileText, KeyRound, MessageCircle, Sparkles } from 'lucide-react'

export const ActionButtons: FC<{ onNavigate: (v: 'landing' | 'chat' | 'dashboard') => void }> = ({ onNavigate }) => {
  const dispatch = useAppDispatch()
  const [role, setRole] = useState('Software Engineer')

  return (
    <div className="grid md:grid-cols-2 lg:grid-cols-5 gap-4 mt-8">
      <input
        className="col-span-full md:col-span-2 lg:col-span-2 card"
        placeholder="Enter job role (e.g., Data Scientist)"
        value={role}
        onChange={(e) => setRole(e.target.value)}
      />
      <button className="btn btn-primary card flex items-center justify-center" onClick={() => { dispatch(analyzeJob({ job_role: role })); onNavigate('dashboard') }}>
        <FileText className="mr-2"/> Analyze Job Role
      </button>
      <button className="btn btn-accent card flex items-center justify-center" onClick={() => { dispatch(generatePlan({ job_role: role, duration_weeks: 8 })); onNavigate('dashboard') }}>
        <Rocket className="mr-2"/> Generate Plan
      </button>
      <button className="btn card flex items-center justify-center" onClick={() => { dispatch(fetchMasterkey({ job_role: role })); onNavigate('dashboard') }}>
        <KeyRound className="mr-2"/> Create Master Key Plan
      </button>
      <button className="btn card flex items-center justify-center" onClick={() => onNavigate('chat')}>
        <MessageCircle className="mr-2"/> Chat with AI Assistant
      </button>
      <button className="btn card flex items-center justify-center" onClick={() => { dispatch(fetchMotivation(undefined)); onNavigate('dashboard') }}>
        <Sparkles className="mr-2"/> Get Motivational Boost
      </button>
    </div>
  )
}
