import { useState, useEffect, useRef } from 'react';
import { ChatState, Message } from '../types/chat';
import { sendMessage as apiSendMessage } from '../services/api';
import { saveConversation, getUserConversations } from '../lib/conversation-storage'; // Import conversation storage utilities

const useChat = (userId: string) => {
  const [chatState, setChatState] = useState<ChatState>({
    messages: [],
    isLoading: false,
    error: null,
    conversationId: null,
    inputText: '',
  });

  const messagesEndRef = useRef<HTMLDivElement>(null);

  // Load conversation_id from localStorage on mount
  useEffect(() => {
    // Get the most recent conversation for this user
    const userConversations = getUserConversations(userId);
    if (userConversations.length > 0) {
      // Sort by updatedAt to get the most recent one
      const sortedConversations = [...userConversations].sort((a, b) => 
        new Date(b.updatedAt).getTime() - new Date(a.updatedAt).getTime()
      );
      
      const latestConversation = sortedConversations[0];
      if (latestConversation && new Date(latestConversation.expiresAt) > new Date()) {
        setChatState(prev => ({ ...prev, conversationId: latestConversation.id.toString() }));
      }
    }
  }, [userId]);

  // Auto-scroll to bottom when messages change
  useEffect(() => {
    scrollToBottom();
  }, [chatState.messages]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  const handleSendMessage = async (message: string) => {
    if (!message.trim()) return;

    try {
      // Add user message to state
      const userMessage: Message = {
        id: Date.now().toString(),
        content: message,
        sender: 'user',
        timestamp: new Date().toISOString(),
        status: 'sent',
      };

      setChatState(prev => ({
        ...prev,
        messages: [...prev.messages, userMessage],
        isLoading: true,
        error: null,
      }));

      // Call API to get AI response
      const response = await apiSendMessage(userId, message, chatState.conversationId);

      // Update conversation ID if new one was returned
      const newConversationId = response.conversation_id;
      if (newConversationId && newConversationId !== chatState.conversationId) {
        // Save conversation to localStorage
        saveConversation({
          id: newConversationId,
          userId: userId,
          messages: [], // Initialize with empty messages
          createdAt: new Date().toISOString(),
          updatedAt: new Date().toISOString(),
          expiresAt: new Date(Date.now() + 7 * 24 * 60 * 60 * 1000).toISOString(), // 7 days from now
        });
      }

      // Add AI response to state
      const aiMessage: Message = {
        id: `ai-${Date.now()}`,
        content: response.response,
        sender: 'ai',
        timestamp: new Date().toISOString(),
        status: 'sent',
      };

      setChatState(prev => ({
        ...prev,
        messages: [...prev.messages, aiMessage],
        isLoading: false,
        conversationId: newConversationId,
      }));
    } catch (error) {
      console.error('Error sending message:', error);
      setChatState(prev => ({
        ...prev,
        isLoading: false,
        error: error instanceof Error ? error.message : 'An error occurred while sending the message',
      }));
    }
  };

  return {
    ...chatState,
    handleSendMessage,
    messagesEndRef,
  };
};

export default useChat;