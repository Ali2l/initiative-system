import axios from 'axios';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add auth token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Handle auth errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export default api;

// Auth API
export const authAPI = {
  login: (email: string, password: string) =>
    api.post('/auth/login', { email, password }),
  getCurrentUser: () => api.get('/auth/me'),
};

// Proposals API
export const proposalsAPI = {
  list: (status?: string) =>
    api.get('/proposals/', { params: status ? { status } : {} }),
  get: (id: number) => api.get(`/proposals/${id}`),
  create: (data: any) => api.post('/proposals/', data),
  update: (id: number, data: any) => api.put(`/proposals/${id}`, data),
  submit: (id: number) => api.post(`/proposals/${id}/submit`),
  delete: (id: number) => api.delete(`/proposals/${id}`),
};

// Reviews API
export const reviewsAPI = {
  create: (data: any) => api.post('/reviews/', data),
  getByProposal: (proposalId: number) =>
    api.get(`/reviews/proposal/${proposalId}`),
  completeProposal: (proposalId: number) =>
    api.post(`/reviews/${proposalId}/complete`),
};

// Provider Proposals API
export const providerProposalsAPI = {
  create: (data: any) => api.post('/provider-proposals/', data),
  getMyProposals: () => api.get('/provider-proposals/my-proposals'),
  getByProposal: (proposalId: number) =>
    api.get(`/provider-proposals/proposal/${proposalId}`),
};

// Awards API
export const awardsAPI = {
  create: (data: any) => api.post('/awards/', data),
  get: (proposalId: number) => api.get(`/awards/${proposalId}`),
  close: (proposalId: number) => api.post(`/awards/${proposalId}/close`),
};

// Uploads API
export const uploadsAPI = {
  uploadFiles: (proposalId: number, files: FileList) => {
    const formData = new FormData();
    Array.from(files).forEach((file) => {
      formData.append('files', file);
    });
    return api.post(`/uploads/proposals/${proposalId}/files`, formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
  },
  downloadFile: (fileId: number) =>
    api.get(`/uploads/files/${fileId}`, { responseType: 'blob' }),
  deleteFile: (fileId: number) => api.delete(`/uploads/files/${fileId}`),
};
