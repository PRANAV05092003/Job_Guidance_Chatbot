import { createSlice, PayloadAction } from '@reduxjs/toolkit'

interface State { 
  tab: 'analysis' | 'plan' | 'masterkey' | 'motivation'
  jobRole: string | null
}
const initialState: State = { tab: 'analysis', jobRole: null }

const slice = createSlice({
  name: 'ui',
  initialState,
  reducers: {
    setTab(state, action: PayloadAction<State['tab']>) { state.tab = action.payload },
    setJobRole(state, action: PayloadAction<string>) { state.jobRole = action.payload }
  }
})

export const { setTab, setJobRole } = slice.actions
export default slice.reducer
