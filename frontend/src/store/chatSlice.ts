import { createSlice, PayloadAction } from '@reduxjs/toolkit';

export interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  timestamp: number;
  extractedData?: Record<string, any>;
}

export interface ChatState {
  messages: Message[];
  loading: boolean;
  error: string | null;
  mode: 'form' | 'chat';
}

const initialState: ChatState = {
  messages: [],
  loading: false,
  error: null,
  mode: 'form',
};

const chatSlice = createSlice({
  name: 'chat',
  initialState,
  reducers: {
    addMessage: (state, action: PayloadAction<Message>) => {
      state.messages.push(action.payload);
    },
    setMessages: (state, action: PayloadAction<Message[]>) => {
      state.messages = action.payload;
    },
    clearMessages: (state) => {
      state.messages = [];
    },
    setLoading: (state, action: PayloadAction<boolean>) => {
      state.loading = action.payload;
    },
    setError: (state, action: PayloadAction<string | null>) => {
      state.error = action.payload;
    },
    setMode: (state, action: PayloadAction<'form' | 'chat'>) => {
      state.mode = action.payload;
    },
  },
});

export const {
  addMessage,
  setMessages,
  clearMessages,
  setLoading,
  setError,
  setMode,
} = chatSlice.actions;

export default chatSlice.reducer;
