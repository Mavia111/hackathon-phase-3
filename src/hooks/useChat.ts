import { useState, useCallback } from 'react';
import { ChatState, Message, Conversation } from '../types/chat';
import { chatAPI } from '../services/api';

export const useChat = (userId: string) => {
  // Load conversation ID from localStorage with expiration check
  const getStoredConversationId = (): string | undefined => {
    const stored = localStorage.getItem(`conversation_${userId}`);
    if (!stored) return undefined;

    try {
      const parsed = JSON.parse(stored);
      const now = new Date().getTime();
      // Check if conversation has expired (7 days = 7*24*60*60*1000 ms)
      if (now > parsed.expiresAt) {
        localStorage.removeItem(`conversation_${userId}`);
        return undefined;
      }
      return parsed.id;
    } catch (e) {
      console.error('Error parsing stored conversation:', e);
      return undefined;
    }
  };

  const storedConversationId = getStoredConversationId();

  const [state, setState] = useState<ChatState>({
    messages: [],
    isLoading: false,
    error: undefined,
    conversationId: storedConversationId,
    inputText: ''
  });

  const addMessage = useCallback((message: Message) => {
    setState(prev => ({
      ...prev,
      messages: [...prev.messages, message]
    }));
  }, []);

  const sendMessage = useCallback(async (content: string) => {
    // Add user message to UI immediately
    const userMessage: Message = {
      id: Date.now().toString(),
      content,
      sender: 'user',
      timestamp: new Date().toISOString(),
      status: 'sending'
    };

    addMessage(userMessage);

    setState(prev => ({ ...prev, isLoading: true, error: undefined }));

    try {
      const response = await chatAPI.sendMessage(userId, content, state.conversationId);

      // Update conversation ID if new one was returned
      if (response.conversation_id && response.conversation_id !== state.conversationId) {
        const newConversationId = response.conversation_id;

        // Store conversation ID in localStorage with 7-day expiration
        const now = new Date().getTime();
        const expiresAt = now + (7 * 24 * 60 * 60 * 1000); // 7 days in milliseconds

        localStorage.setItem(`conversation_${userId}`, JSON.stringify({
          id: newConversationId,
          expiresAt
        }));

        setState(prev => ({ ...prev, conversationId: newConversationId }));
      }

      // Add AI response to messages
      const aiMessage: Message = {
        id: Date.now().toString(),
        content: response.response,
        sender: 'ai',
        timestamp: new Date().toISOString(),
        status: 'sent'
      };

      addMessage(aiMessage);
    } catch (error) {
      console.error('Error sending message:', error);
      setState(prev => ({
        ...prev,
        error: error instanceof Error ? error.message : 'Failed to send message',
        isLoading: false
      }));
    } finally {
      setState(prev => ({ ...prev, isLoading: false }));
    }
  }, [userId, state.conversationId, addMessage]);

  const clearError = useCallback(() => {
    setState(prev => ({ ...prev, error: undefined }));
  }, []);

  return {
    ...state,
    sendMessage,
    clearError
  };
};