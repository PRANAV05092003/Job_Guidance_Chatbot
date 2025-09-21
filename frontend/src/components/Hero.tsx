import { FC } from 'react'
import { motion } from 'framer-motion'

export const Hero: FC = () => {
  return (
    <section className="text-center py-16">
      <motion.h1
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="text-4xl md:text-6xl font-extrabold bg-gradient-to-r from-primary to-accent text-transparent bg-clip-text"
      >
        Your Personal AI Career Mentor
      </motion.h1>
      <p className="mt-4 text-lg text-gray-600 max-w-3xl mx-auto">
        Analyze job roles, generate preparation plans, craft interview strategies, chat in real-time, and stay motivated.
      </p>
    </section>
  )
}
