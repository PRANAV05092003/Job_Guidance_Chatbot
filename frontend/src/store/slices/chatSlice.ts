import { createAsyncThunk, createSlice } from '@reduxjs/toolkit'
import api from '../../api/client'

interface Message { role: 'user' | 'assistant'; content: string }

interface State {
  loading: boolean
  messages: Message[]
  error?: string
}

const initialState: State = { loading: false, messages: [] }

export const sendMessage = createAsyncThunk(
  'chat/sendMessage',
  async (payload: { message: string; context?: string }) => {
    const { data } = await api.post('/chat', payload)
    return data.reply as string
  }
)

const slice = createSlice({
  name: 'chat',
  initialState,
  reducers: {
    addUserMessage(state, action) {
      state.messages.push({ role: 'user', content: action.payload })
    }
  },
  extraReducers: (builder) => {
    builder
      .addCase(sendMessage.pending, (state) => { state.loading = true })
      .addCase(sendMessage.fulfilled, (state, action) => {
        state.loading = false
        state.messages.push({ role: 'assistant', content: action.payload })
      })
      .addCase(sendMessage.rejected, (state, action) => {
        state.loading = false
        state.error = action.error.message
      })
  }
})

export const { addUserMessage } = slice.actions
export default slice.reducer
