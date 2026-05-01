import axios from 'axios';

// const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';
const API_BASE_URL =
  import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Interactions API
export const interactionAPI = {
  logInteraction: (data: any) => api.post('/interactions/log', data),
  editInteraction: (id: number, data: any) => api.put(`/interactions/${id}`, data),
  getHCPHistory: (hcpName: string, limit?: number) =>
    api.get(`/interactions/hcp/${hcpName}`, { params: { limit } }),
  getInteraction: (id: number) => api.get(`/interactions/${id}`),
  listInteractions: (skip?: number, limit?: number) =>
    api.get('/interactions/', { params: { skip, limit } }),
  getBysentiment: (sentiment: string, skip?: number, limit?: number) =>
    api.get(`/interactions/sentiment/${sentiment}`, { params: { skip, limit } }),
  deleteInteraction: (id: number) => api.delete(`/interactions/${id}`),
  chat: (message: string, hcpName?: string) =>
    api.post('/interactions/chat', { message, hcp_name: hcpName }),
  getFollowupSuggestions: (message: string, hcpName?: string) =>
    api.post('/interactions/followup-suggestions', { message, hcp_name: hcpName }),
};

// Workflow API
export const workflowAPI = {
  process: (input: string) => api.post('/workflow/process', { input }),
  health: () => api.get('/workflow/health'),
};

export default api;
