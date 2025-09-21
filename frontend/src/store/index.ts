import { configureStore } from '@reduxjs/toolkit'
import analysisReducer from './slices/analysisSlice'
import planReducer from './slices/planSlice'
import masterkeyReducer from './slices/masterkeySlice'
import chatReducer from './slices/chatSlice'
import motivateReducer from './slices/motivateSlice'
import uiReducer from './slices/uiSlice'

export const store = configureStore({
  reducer: {
    analysis: analysisReducer,
    plan: planReducer,
    masterkey: masterkeyReducer,
    chat: chatReducer,
    motivate: motivateReducer,
    ui: uiReducer,
  },
})

export type RootState = ReturnType<typeof store.getState>
export type AppDispatch = typeof store.dispatch
