import { createSlice, PayloadAction } from '@reduxjs/toolkit';

export interface Interaction {
  id: number;
  hcp_name: string;
  specialty?: string;
  hospital_clinic?: string;
  interaction_type: string;
  notes: string;
  summary?: string;
  sentiment?: string;
  follow_up?: string;
  follow_up_date?: string;
  created_at?: string;
  updated_at?: string;
}

export interface InteractionsState {
  interactions: Interaction[];
  currentInteraction: Interaction | null;
  loading: boolean;
  error: string | null;
}

const initialState: InteractionsState = {
  interactions: [],
  currentInteraction: null,
  loading: false,
  error: null,
};

const interactionsSlice = createSlice({
  name: 'interactions',
  initialState,
  reducers: {
    setInteractions: (state, action: PayloadAction<Interaction[]>) => {
      state.interactions = action.payload;
    },
    addInteraction: (state, action: PayloadAction<Interaction>) => {
      state.interactions.unshift(action.payload);
    },
    updateInteraction: (state, action: PayloadAction<Interaction>) => {
      const index = state.interactions.findIndex(i => i.id === action.payload.id);
      if (index !== -1) {
        state.interactions[index] = action.payload;
      }
    },
    removeInteraction: (state, action: PayloadAction<number>) => {
      state.interactions = state.interactions.filter(i => i.id !== action.payload);
    },
    setCurrentInteraction: (state, action: PayloadAction<Interaction | null>) => {
      state.currentInteraction = action.payload;
    },
    setLoading: (state, action: PayloadAction<boolean>) => {
      state.loading = action.payload;
    },
    setError: (state, action: PayloadAction<string | null>) => {
      state.error = action.payload;
    },
  },
});

export const {
  setInteractions,
  addInteraction,
  updateInteraction,
  removeInteraction,
  setCurrentInteraction,
  setLoading,
  setError,
} = interactionsSlice.actions;

export default interactionsSlice.reducer;
