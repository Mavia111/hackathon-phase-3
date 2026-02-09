import axios, { AxiosResponse } from 'axios';

// Define response types
interface ChatResponse {
  response: string;
  conversation_id: string;
}

interface ErrorResponse {
  detail: string;
}

// Base API configuration
const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000';

// Axios instance with default configuration
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000, // 30 seconds timeout
});

// Request interceptor to add auth header
apiClient.interceptors.request.use(
  (config) => {
    const token = typeof window !== 'undefined' ? localStorage.getItem('authToken') : null;

    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }

    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor for error handling
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('API Error:', error);
    return Promise.reject(error);
  }
);

export const chatAPI = {
  sendMessage: async (
    userId: string,
    message: string,
    conversationId?: string
  ): Promise<ChatResponse> => {
    try {
      const response: AxiosResponse<ChatResponse> = await apiClient.post<ChatResponse>(
        `/api/${userId}/chat`,
        {
          message,
          conversation_id: conversationId,
        }
      );

      return response.data;
    } catch (error: any) {
      if (error.response) {
        // Server responded with error status
        const errorData: ErrorResponse = error.response.data;
        throw new Error(errorData.detail || `Server error: ${error.response.status}`);
      } else if (error.request) {
        // Request made but no response received
        throw new Error('Network error: Unable to reach server');
      } else {
        // Something else happened
        throw new Error(error.message || 'Unknown error occurred');
      }
    }
  },

  // Additional API methods can be added here as needed
};

export default apiClient;