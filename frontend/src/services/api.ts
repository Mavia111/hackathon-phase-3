import axios from 'axios';
import { getToken } from '../lib/auth'; // Import the token utility function

// Define the API response interfaces
interface ChatResponse {
  response: string;
  conversation_id: string;
}

/**
 * Gets the authorization header with JWT token if available
 * @returns Object with Authorization header or empty object
 */
const getAuthHeader = (): { Authorization?: string } => {
  const token = getToken(); // Get token from auth utility
  if (token) {
    return { Authorization: `Bearer ${token}` };
  }
  return {};
};

/**
 * Sends a message to the chat API
 * @param userId The ID of the user sending the message
 * @param message The content of the message
 * @param conversationId Optional conversation ID for ongoing conversations
 * @returns Promise resolving to the chat response
 */
export const sendMessage = async (
  userId: string,
  message: string,
  conversationId?: string | null
): Promise<ChatResponse> => {
  try {
    // Construct the request body
    const requestBody: { message: string; conversation_id?: string } = {
      message,
    };

    if (conversationId) {
      requestBody.conversation_id = conversationId;
    }

    // Make the API call with authorization header
    const response = await axios.post<ChatResponse>(
      `${process.env.NEXT_PUBLIC_API_BASE_URL}/api/${userId}/chat`,
      requestBody,
      {
        headers: {
          'Content-Type': 'application/json',
          ...getAuthHeader(), // Include authorization header
        },
      }
    );

    return response.data;
  } catch (error) {
    if (axios.isAxiosError(error)) {
      // Handle different error statuses
      if (error.response) {
        // Server responded with error status
        throw new Error(`API Error: ${error.response.status} - ${error.response.data?.detail || error.response.statusText}`);
      } else if (error.request) {
        // Request was made but no response received
        throw new Error('Network Error: No response received from server');
      } else {
        // Something else happened
        throw new Error(`Request Error: ${error.message}`);
      }
    } else {
      // Non-Axios error
      throw new Error(`Unexpected Error: ${(error as Error).message}`);
    }
  }
};