// Type definitions for chat-related data structures

export interface Message {
  id: string;
  content: string;
  sender: 'user' | 'ai'; // Changed from 'role' to 'sender' as per spec
  timestamp: string; // Changed from Date to ISO string as per data model
  status: 'sending' | 'sent' | 'delivered' | 'error'; // As per data model
}

export interface Conversation {
  id: string; // Changed from number to string (UUID) as per data model
  userId: string;
  createdAt: string; // Changed from Date to ISO string as per data model
  updatedAt: string; // Changed from Date to ISO string as per data model
  expiresAt: string; // Added as per data model
}

export interface ChatState {
  messages: Message[]; // As per data model
  isLoading: boolean; // As per data model
  error: string | null; // As per data model
  conversationId: string | null; // As per data model
  inputText: string; // As per data model
}