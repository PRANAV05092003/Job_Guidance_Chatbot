import { createAsyncThunk, createSlice } from '@reduxjs/toolkit'
import api from '../../api/client'

interface State {
  loading: boolean
  quote: string | null
  author: string | null
  error?: string
}

const initialState: State = { loading: false, quote: null, author: null }

export const fetchMotivation = createAsyncThunk(
  'motivate/fetch',
  async (payload: { tone?: string } | undefined) => {
    const { data } = await api.post('/motivate', payload || {})
    return data as { quote: string; author?: string }
  }
)

const slice = createSlice({
  name: 'motivate',
  initialState,
  reducers: {},
  extraReducers: (builder) => {
    builder
      .addCase(fetchMotivation.pending, (state) => { state.loading = true })
      .addCase(fetchMotivation.fulfilled, (state, action) => {
        state.loading = false
        state.quote = action.payload.quote
        state.author = action.payload.author ?? null
      })
      .addCase(fetchMotivation.rejected, (state, action) => {
        state.loading = false
        state.error = action.error.message
      })
  }
})

export default slice.reducer
