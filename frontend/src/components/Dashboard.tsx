import { useState, useEffect } from 'react'
import type React from 'react'
import { useAppSelector, useAppDispatch } from '../hooks'
import { setTab, setJobRole } from '../store/slices/uiSlice'
import { analyzeJob } from '../store/slices/analysisSlice'
import { generatePlan } from '../store/slices/planSlice'
import { fetchMasterkey } from '../store/slices/masterkeySlice'
import { fetchMotivation } from '../store/slices/motivateSlice'
import { Brain, ListChecks, Sparkles, BookOpen, Target, Calendar, CheckCircle } from 'lucide-react'
import { motion, AnimatePresence } from 'framer-motion'
import type { RootState } from '../store'

const jobRoles = [
  'Software Engineer', 
  'Data Scientist',
  'Product Manager',
  'UX Designer',
  'DevOps Engineer',
  'Machine Learning Engineer'
]

export const Dashboard = () => {
  const dispatch = useAppDispatch()
  const { tab, jobRole } = useAppSelector((s: RootState) => s.ui)
  const [selectedRole, setSelectedRole] = useState(jobRole || 'Software Engineer')
  const [isAnalyzing, setIsAnalyzing] = useState(false)
  
  const analysis = useAppSelector((s: RootState) => s.analysis.data)
  const plan = useAppSelector((s: RootState) => s.plan.data)
  const strategies = useAppSelector((s: RootState) => s.masterkey.strategies)
  const motivate = useAppSelector((s: RootState) => s.motivate)

  useEffect(() => {
    if (jobRole) {
      setSelectedRole(jobRole)
    }
  }, [jobRole])

  const handleAnalyze = async () => {
    if (!selectedRole) return
    setIsAnalyzing(true)
    dispatch(setJobRole(selectedRole))
    await dispatch(analyzeJob({ job_role: selectedRole }))
    await dispatch(generatePlan({ job_role: selectedRole, duration_weeks: 8 }))
    await dispatch(fetchMasterkey({ job_role: selectedRole }))
    await dispatch(fetchMotivation(undefined))
    setIsAnalyzing(false)
  }

  return (
    <div className="space-y-8">
      {/* Job Role Selection */}
      <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-100">
        <h2 className="text-2xl font-bold text-gray-800 mb-4">Job Role Analysis</h2>
        <div className="flex flex-col md:flex-row gap-4 items-start md:items-end">
          <div className="flex-1">
            <label className="block text-sm font-medium text-gray-700 mb-1">Select Job Role</label>
            <select 
              value={selectedRole}
              onChange={(e: React.ChangeEvent<HTMLSelectElement>) => setSelectedRole(e.target.value)}
              className="w-full p-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500"
            >
              {jobRoles.map(role => (
                <option key={role} value={role}>{role}</option>
              ))}
            </select>
          </div>
          <button 
            onClick={handleAnalyze}
            disabled={isAnalyzing}
            className={`px-6 py-2 rounded-lg font-medium text-white bg-gradient-to-r from-indigo-600 to-purple-600 hover:from-indigo-700 hover:to-purple-700 transition-all duration-200 ${isAnalyzing ? 'opacity-70 cursor-not-allowed' : ''}`}
          >
            {isAnalyzing ? 'Analyzing...' : 'Analyze Role'}
          </button>
        </div>
      </div>

      {/* Navigation Tabs */}
      <div className="border-b border-gray-200">
        <nav className="flex space-x-8">
          {['analysis', 'plan', 'masterkey', 'motivation'].map((item) => (
            <button
              key={item}
              onClick={() => dispatch(setTab(item as any))}
              className={`py-4 px-1 border-b-2 font-medium text-sm ${tab === item 
                ? 'border-indigo-500 text-indigo-600' 
                : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'}`}
            >
              {item.charAt(0).toUpperCase() + item.slice(1)}
            </button>
          ))}
        </nav>
      </div>

      <AnimatePresence mode="wait">
        {tab === 'analysis' && (
          <motion.div 
            key="analysis"
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -10 }}
            className="space-y-6"
          >
            {analysis ? (
              <>
                <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-100">
                  <div className="flex items-center gap-3 mb-4">
                    <div className="p-2 bg-indigo-100 rounded-lg">
                      <Brain className="w-6 h-6 text-indigo-600" />
                    </div>
                    <h3 className="text-xl font-semibold text-gray-800">Role Overview</h3>
                  </div>
                  <p className="text-gray-600 leading-relaxed">
                    {analysis.overview || 'No overview available.'}
                  </p>
                </div>

                <div className="grid md:grid-cols-2 gap-6">
                  <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-100">
                    <h3 className="text-lg font-semibold text-gray-800 mb-4 flex items-center gap-2">
                      <ListChecks className="text-indigo-600" />
                      Key Skills Required
                    </h3>
                    <div className="flex flex-wrap gap-2">
                      {analysis.key_skills?.length > 0 ? (
                        analysis.key_skills.map((skill, i) => (
                          <span key={i} className="px-3 py-1 bg-indigo-50 text-indigo-700 text-sm rounded-full">
                            {skill}
                          </span>
                        ))
                      ) : (
                        <p className="text-gray-500">No skills data available.</p>
                      )}
                    </div>
                  </div>

                  <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-100">
                    <h3 className="text-lg font-semibold text-gray-800 mb-4 flex items-center gap-2">
                      <BookOpen className="text-indigo-600" />
                      Learning Resources
                    </h3>
                    <div className="space-y-2">
                      {analysis.recommended_resources?.length > 0 ? (
                        analysis.recommended_resources.map((resource, i) => (
                          <a 
                            key={i} 
                            href={resource} 
                            target="_blank" 
                            rel="noopener noreferrer"
                            className="flex items-center gap-2 text-indigo-600 hover:text-indigo-800 hover:underline"
                          >
                            <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                              <path fillRule="evenodd" d="M12.586 4.586a2 2 0 112.828 2.828l-3 3a2 2 0 01-2.828 0 1 1 0 00-1.414 1.414 4 4 0 005.656 0l3-3a4 4 0 00-5.656-5.656l-1.5 1.5a1 1 0 101.414 1.414l1.5-1.5zm-5 5a2 2 0 012.828 0 1 1 0 101.414-1.414 4 4 0 00-5.656 0l-3 3a4 4 0 105.656 5.656l1.5-1.5a1 1 0 10-1.414-1.414l-1.5 1.5a2 2 0 11-2.828-2.828l3-3z" clipRule="evenodd" />
                            </svg>
                            {(() => { try { return new URL(resource).hostname } catch { return resource } })()}
                          </a>
                        ))
                      ) : (
                        <p className="text-gray-500">No resources available.</p>
                      )}
                    </div>
                  </div>
                </div>

                <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-100">
                  <h3 className="text-lg font-semibold text-gray-800 mb-4 flex items-center gap-2">
                    <Target className="text-indigo-600" />
                    Career Path
                  </h3>
                  <div className="space-y-4">
                    {analysis.career_path?.map((stage, i) => (
                      <div key={i} className="flex gap-4">
                        <div className="flex flex-col items-center">
                          <div className="w-8 h-8 rounded-full bg-indigo-100 flex items-center justify-center text-indigo-600 font-medium">
                            {i + 1}
                          </div>
                          {i < analysis.career_path.length - 1 && (
                            <div className="w-0.5 h-8 bg-gray-200 my-1"></div>
                          )}
                        </div>
                        <div className="flex-1 pb-4">
                          <h4 className="font-medium text-gray-800">{stage.title}</h4>
                          <p className="text-sm text-gray-600 mt-1">{stage.description}</p>
                        </div>
                      </div>
                    )) || <p className="text-gray-500">No career path information available.</p>}
                  </div>
                </div>
              </>
            ) : (
              <div className="text-center py-12 bg-white rounded-xl shadow-sm border border-gray-100">
                <div className="mx-auto w-16 h-16 bg-indigo-50 rounded-full flex items-center justify-center mb-4">
                  <Brain className="w-8 h-8 text-indigo-600" />
                </div>
                <h3 className="text-lg font-medium text-gray-900 mb-2">No Analysis Yet</h3>
                <p className="text-gray-500 max-w-md mx-auto">
                  Select a job role and click "Analyze Role" to see detailed insights and recommendations.
                </p>
              </div>
            )}
          </motion.div>
        )}

      {tab === 'plan' && (
        <motion.div 
          key="plan"
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0, y: -10 }}
          className="space-y-6"
        >
          {plan ? (
            <>
              <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-100">
                <div className="flex items-center gap-3 mb-6">
                  <div className="p-2 bg-indigo-100 rounded-lg">
                    <Calendar className="w-6 h-6 text-indigo-600" />
                  </div>
                  <div>
                    <h2 className="text-xl font-semibold text-gray-800">Your Learning Plan</h2>
                    <p className="text-gray-500 text-sm">A {plan.timeline?.length ?? 0}-week roadmap to master {selectedRole}</p>
                  </div>
                </div>

                <div className="space-y-8">
                  {plan.timeline?.map((item, i) => (
                    <div key={i} className="relative pl-6 border-l-2 border-indigo-100">
                      <div className="absolute w-4 h-4 bg-indigo-100 rounded-full -left-2 top-1 border-4 border-white"></div>
                      <div className="bg-gray-50 rounded-lg p-4 hover:shadow-sm transition-shadow">
                        <div className="flex justify-between items-start">
                          <h3 className="text-lg font-medium text-gray-900">
                            Week {item.week}: {item.title}
                          </h3>
                        </div>
                        {/* No description field in PlanItem; remove to match types */}
                        
                        <div className="mt-3 pt-3 border-t border-gray-100">
                          <h4 className="text-sm font-medium text-gray-700 mb-2 flex items-center gap-1">
                            <ListChecks className="w-4 h-4 text-indigo-600" />
                            Key Tasks
                          </h4>
                          <ul className="space-y-2">
                            {item.tasks?.map((task, taskIdx) => (
                              <li key={taskIdx} className="flex items-start gap-2">
                                <CheckCircle className="w-4 h-4 text-green-500 mt-0.5 flex-shrink-0" />
                                <span className="text-sm text-gray-700">{task}</span>
                              </li>
                            ))}
                          </ul>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </>
          ) : (
            <div className="text-center py-12 bg-white rounded-xl shadow-sm border border-gray-100">
              <div className="mx-auto w-16 h-16 bg-indigo-50 rounded-full flex items-center justify-center mb-4">
                <Calendar className="w-8 h-8 text-indigo-600" />
              </div>
              <h3 className="text-lg font-medium text-gray-900 mb-2">No Learning Plan Yet</h3>
              <p className="text-gray-500 max-w-md mx-auto">
                Generate a learning plan by analyzing a job role first.
              </p>
            </div>
          )}
        </motion.div>
      )}

      {tab === 'masterkey' && (
        <motion.div initial={{opacity:0}} animate={{opacity:1}} className="grid md:grid-cols-3 gap-4">
          {strategies?.map((s, i) => (
            <div key={i} className="card">
              <h4 className="font-bold">{s.title}</h4>
              <p className="text-gray-700 mt-2">{s.content}</p>
            </div>
          )) || 'Fetch interview strategies to view cards.'}
        </motion.div>
      )}

      {tab === 'motivation' && (
        <motion.div initial={{opacity:0}} animate={{opacity:1}} className="card text-center">
          <Sparkles className="mx-auto text-primary"/>
          {motivate.quote ? (
            <blockquote className="mt-2 italic text-xl">“{motivate.quote}”</blockquote>
          ) : 'Get a motivational boost to see quotes here.'}
          {motivate.author && <div className="mt-2 text-sm text-gray-500">— {motivate.author}</div>}
        </motion.div>
      )}
      </AnimatePresence>
    </div>
  )
}
