import { configureStore } from '@reduxjs/toolkit'
import ui from './store/slices/uiSlice'
import analysis from './store/slices/analysisSlice'
import plan from './store/slices/planSlice'
import masterkey from './store/slices/masterkeySlice'
import motivate from './store/slices/motivateSlice'

export const store = configureStore({
  reducer: { ui, analysis, plan, masterkey, motivate }
})

export type RootState = ReturnType<typeof store.getState>
export type AppDispatch = typeof store.dispatch
