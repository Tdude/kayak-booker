// Automatically detect the API URL based on the environment
const getApiUrl = () => {
  if (import.meta.env.VITE_API_URL) {
    return import.meta.env.VITE_API_URL;
  }
  
  // In production/Replit environment, construct the backend URL
  if (typeof window !== 'undefined') {
    const hostname = window.location.hostname;
    const port = window.location.port;
    
    // If we're on a Replit domain, backend is on port 8000
    if (hostname.includes('replit.dev') || hostname.includes('repl.co')) {
      // If port is specified in URL (like :5000), replace it with :8000
      if (port) {
        return `${window.location.protocol}//${hostname}:8000`;
      }
      // Otherwise use port 8000 directly
      return `${window.location.protocol}//${hostname}:8000`;
    }
  }
  
  return 'http://localhost:8000';
};

const API_URL = getApiUrl();

export const api = {
  async request(endpoint: string, options: RequestInit = {}) {
    const token = localStorage.getItem('token');
    const headers: HeadersInit = {
      'Content-Type': 'application/json',
      ...options.headers,
    };
    
    if (token) {
      headers['Authorization'] = `Bearer ${token}`;
    }
    
    const response = await fetch(`${API_URL}${endpoint}`, {
      ...options,
      headers,
    });
    
    if (!response.ok) {
      const error = await response.json().catch(() => ({ detail: 'An error occurred' }));
      throw new Error(error.detail || 'An error occurred');
    }
    
    return response.json();
  },
  
  async upload(endpoint: string, file: File) {
    const token = localStorage.getItem('token');
    const formData = new FormData();
    formData.append('file', file);
    
    const headers: HeadersInit = {};
    if (token) {
      headers['Authorization'] = `Bearer ${token}`;
    }
    
    const response = await fetch(`${API_URL}${endpoint}`, {
      method: 'POST',
      headers,
      body: formData,
    });
    
    if (!response.ok) {
      const error = await response.json().catch(() => ({ detail: 'Upload failed' }));
      throw new Error(error.detail || 'Upload failed');
    }
    
    return response.json();
  },
  
  login: (email: string, password: string) =>
    api.request('/api/auth/login', {
      method: 'POST',
      body: JSON.stringify({ email, password }),
    }),
  
  register: (email: string, password: string, full_name: string) =>
    api.request('/api/auth/register', {
      method: 'POST',
      body: JSON.stringify({ email, password, full_name }),
    }),
  
  getMe: () => api.request('/api/auth/me'),
  
  getKayaks: () => api.request('/api/kayaks'),
  
  getKayak: (id: number) => api.request(`/api/kayaks/${id}`),
  
  createKayak: (data: any) =>
    api.request('/api/kayaks', {
      method: 'POST',
      body: JSON.stringify(data),
    }),
  
  updateKayak: (id: number, data: any) =>
    api.request(`/api/kayaks/${id}`, {
      method: 'PUT',
      body: JSON.stringify(data),
    }),
  
  deleteKayak: (id: number) =>
    api.request(`/api/kayaks/${id}`, {
      method: 'DELETE',
    }),
  
  uploadKayakImage: (kayakId: number, file: File) =>
    api.upload(`/api/kayaks/${kayakId}/upload-image`, file),
  
  checkAvailability: (kayakId: number, startDate: string, endDate: string) =>
    api.request(`/api/kayaks/${kayakId}/availability?start_date=${startDate}&end_date=${endDate}`),
  
  createBooking: (data: any) =>
    api.request('/api/bookings', {
      method: 'POST',
      body: JSON.stringify(data),
    }),
  
  getBookings: () => api.request('/api/bookings'),
  
  updatePayment: (bookingId: number, paymentIntentId: string) =>
    api.request(`/api/bookings/${bookingId}/payment?payment_intent_id=${paymentIntentId}`, {
      method: 'POST',
    }),
};
