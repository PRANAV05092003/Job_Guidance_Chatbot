import { createAsyncThunk, createSlice } from '@reduxjs/toolkit'
import api from '../../api/client'

interface Strategy { title: string; content: string; icon?: string }

interface State {
  loading: boolean
  strategies: Strategy[]
  error?: string
}

const initialState: State = { loading: false, strategies: [] }

export const fetchMasterkey = createAsyncThunk(
  'masterkey/fetch',
  async (payload: { job_role: string }) => {
    const { data } = await api.post('/masterkey', payload)
    return data.strategies as Strategy[]
  }
)

const slice = createSlice({
  name: 'masterkey',
  initialState,
  reducers: {},
  extraReducers: (builder) => {
    builder
      .addCase(fetchMasterkey.pending, (state) => { state.loading = true })
      .addCase(fetchMasterkey.fulfilled, (state, action) => {
        state.loading = false
        state.strategies = action.payload
      })
      .addCase(fetchMasterkey.rejected, (state, action) => {
        state.loading = false
        state.error = action.error.message
      })
  }
})

export default slice.reducer
