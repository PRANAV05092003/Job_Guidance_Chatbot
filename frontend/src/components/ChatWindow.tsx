import { useState } from 'react'
import { useAppDispatch, useAppSelector } from '../hooks'
import { addUserMessage, sendMessage } from '../store/slices/chatSlice'
import { motion } from 'framer-motion'

export const ChatWindow = () => {
  const dispatch = useAppDispatch()
  const { messages, loading } = useAppSelector(s => s.chat)
  const [text, setText] = useState('')

  const onSend = () => {
    if (!text.trim()) return
    dispatch(addUserMessage(text))
    dispatch(sendMessage({ message: text }))
    setText('')
  }

  return (
    <div className="card">
      <div className="h-80 overflow-y-auto space-y-3">
        {messages.map((m, idx) => (
          <motion.div
            key={idx}
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            className={`p-3 rounded-xl max-w-[80%] ${m.role === 'user' ? 'ml-auto bg-indigo-100' : 'mr-auto bg-white border'}`}
          >
            {m.content}
          </motion.div>
        ))}
        {loading && <div className="text-sm text-gray-500">Assistant is typing...</div>}
      </div>
      <div className="mt-4 flex gap-2">
        <input
          className="flex-1 border rounded-xl px-4 py-2"
          placeholder="Type your message..."
          value={text}
          onChange={(e) => setText(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && onSend()}
        />
        <button className="btn btn-primary" onClick={onSend}>Send</button>
      </div>
    </div>
  )
}
