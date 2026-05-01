import { configureStore } from '@reduxjs/toolkit';
import interactionsReducer from './interactionsSlice';
import chatReducer from './chatSlice';

export const store = configureStore({
  reducer: {
    interactions: interactionsReducer,
    chat: chatReducer,
  },
});

export type RootState = ReturnType<typeof store.getState>;
export type AppDispatch = typeof store.dispatch;
