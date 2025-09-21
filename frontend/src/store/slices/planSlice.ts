import { createAsyncThunk, createSlice } from '@reduxjs/toolkit'
import api from '../../api/client'

interface PlanItem { week: number; title: string; tasks: string[] }

interface State {
  loading: boolean
  data: null | { summary: string; timeline: PlanItem[] }
  error?: string
}

const initialState: State = { loading: false, data: null }

export const generatePlan = createAsyncThunk(
  'plan/generatePlan',
  async (payload: { job_role: string; duration_weeks: number; experience_level?: string }) => {
    const { data } = await api.post('/plan', payload)
    return data as State['data']
  }
)

const slice = createSlice({
  name: 'plan',
  initialState,
  reducers: {},
  extraReducers: (builder) => {
    builder
      .addCase(generatePlan.pending, (state) => { state.loading = true })
      .addCase(generatePlan.fulfilled, (state, action) => {
        state.loading = false
        state.data = action.payload
      })
      .addCase(generatePlan.rejected, (state, action) => {
        state.loading = false
        state.error = action.error.message
      })
  }
})

export default slice.reducer
