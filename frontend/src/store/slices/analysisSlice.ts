import { createAsyncThunk, createSlice } from '@reduxjs/toolkit'
import api from '../../api/client'

interface State {
  loading: boolean
  data: null | {
    overview: string
    key_skills: string[]
    recommended_resources: string[]
  }
  error?: string
}

const initialState: State = { loading: false, data: null }

export const analyzeJob = createAsyncThunk(
  'analysis/analyzeJob',
  async (payload: { job_role: string; experience_level?: string }) => {
    const { data } = await api.post('/analyze', payload)
    return data as State['data']
  }
)

const slice = createSlice({
  name: 'analysis',
  initialState,
  reducers: {},
  extraReducers: (builder) => {
    builder
      .addCase(analyzeJob.pending, (state) => { state.loading = true })
      .addCase(analyzeJob.fulfilled, (state, action) => {
        state.loading = false
        state.data = action.payload
      })
      .addCase(analyzeJob.rejected, (state, action) => {
        state.loading = false
        state.error = action.error.message
      })
  }
})

export default slice.reducer
