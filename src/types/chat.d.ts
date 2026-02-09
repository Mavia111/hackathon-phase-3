export interface Message {
  id?: string;
  content: string;
  sender: 'user' | 'ai';
  timestamp?: string;
  status?: 'sending' | 'sent' | 'delivered' | 'error';
}

export interface Conversation {
  id: string;
  userId: string;
  createdAt: string;
  updatedAt: string;
  expiresAt: string;
}

export interface ChatState {
  messages: Message[];
  isLoading: boolean;
  error?: string;
  conversationId?: string;
  inputText: string;
}