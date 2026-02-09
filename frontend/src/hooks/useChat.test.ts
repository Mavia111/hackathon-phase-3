import { renderHook, act } from '@testing-library/react';
import { useChat } from './useChat';
import * as api from '../services/api';

// Mock localStorage
const mockLocalStorage = {
  getItem: jest.fn(),
  setItem: jest.fn(),
  removeItem: jest.fn(),
  clear: jest.fn(),
};
Object.defineProperty(window, 'localStorage', {
  value: mockLocalStorage,
});

// Mock the API service
const mockSendMessage = jest.spyOn(api.chatAPI, 'sendMessage');

describe('useChat Hook', () => {
  const userId = 'testUser';
  const mockConversationId = 'mock-conversation-123';

  beforeEach(() => {
    // Reset mocks before each test
    mockSendMessage.mockClear();
    mockLocalStorage.getItem.mockClear();
    mockLocalStorage.setItem.mockClear();
    mockLocalStorage.removeItem.mockClear();

    // Default mock implementation for localStorage
    mockLocalStorage.getItem.mockReturnValue(JSON.stringify({
      id: mockConversationId,
      expiresAt: new Date().getTime() + 7 * 24 * 60 * 60 * 1000, // Expires in 7 days
    }));
  });

  it('initializes with stored conversation ID if available and not expired', () => {
    const { result } = renderHook(() => useChat(userId));

    expect(mockLocalStorage.getItem).toHaveBeenCalledWith(`conversation_${userId}`);
    expect(result.current.conversationId).toBe(mockConversationId);
    expect(result.current.messages).toEqual([]);
    expect(result.current.isLoading).toBe(false);
    expect(result.current.error).toBeUndefined();
  });

  it('initializes with undefined conversation ID if not found in localStorage', () => {
    mockLocalStorage.getItem.mockReturnValue(null);
    const { result } = renderHook(() => useChat(userId));

    expect(mockLocalStorage.getItem).toHaveBeenCalledWith(`conversation_${userId}`);
    expect(result.current.conversationId).toBeUndefined();
  });

  it('initializes with undefined conversation ID if expired in localStorage', () => {
    mockLocalStorage.getItem.mockReturnValue(JSON.stringify({
      id: mockConversationId,
      expiresAt: new Date().getTime() - 1000, // Expired 1 second ago
    }));
    const { result } = renderHook(() => useChat(userId));

    expect(mockLocalStorage.getItem).toHaveBeenCalledWith(`conversation_${userId}`);
    expect(result.current.conversationId).toBeUndefined();
    expect(mockLocalStorage.removeItem).toHaveBeenCalledWith(`conversation_${userId}`);
  });

  it('adds user message immediately and calls API on sendMessage', async () => {
    const userMessageContent = 'Tell me a joke';
    const aiResponseMessage = { response: 'Why did the scarecrow win an award?', conversation_id: mockConversationId };

    mockSendMessage.mockResolvedValue(aiResponseMessage);

    const { result } = renderHook(() => useChat(userId));

    await act(async () => {
      await result.current.sendMessage(userMessageContent);
    });

    expect(result.current.messages.length).toBe(2); // User message + AI response
    expect(result.current.messages[0]).toMatchObject({
      content: userMessageContent,
      sender: 'user',
      status: 'sending',
    });
    expect(result.current.messages[1]).toMatchObject({
      content: aiResponseMessage.response,
      sender: 'ai',
      status: 'sent',
    });
    expect(mockSendMessage).toHaveBeenCalledWith(userId, userMessageContent, mockConversationId);
    expect(result.current.isLoading).toBe(false);
  });

  it('updates conversationId when API returns a new one', async () => {
    const newConversationId = 'new-conversation-456';
    const aiResponseMessage = { response: 'Updated response', conversation_id: newConversationId };
    mockSendMessage.mockResolvedValue(aiResponseMessage);

    const { result } = renderHook(() => useChat(userId));

    await act(async () => {
      await result.current.sendMessage('New topic');
    });

    expect(mockLocalStorage.setItem).toHaveBeenCalledWith(`conversation_${userId}`, JSON.stringify({ id: newConversationId, expiresAt: expect.any(Number) }));
    expect(result.current.conversationId).toBe(newConversationId);
  });

  it('handles API errors during sendMessage', async () => {
    const errorMessage = 'Failed to get response';
    mockSendMessage.mockRejectedValue(new Error(errorMessage));

    const { result } = renderHook(() => useChat(userId));

    await act(async () => {
      await result.current.sendMessage('This will fail');
    });

    expect(result.current.messages.length).toBe(1); // Only user message
    expect(result.current.isLoading).toBe(false);
    expect(result.current.error).toBe(errorMessage);
  });

  it('clears the error message when clearError is called', async () => {
    const errorMessage = 'Previous error';
    mockSendMessage.mockRejectedValue(new Error(errorMessage));

    const { result } = renderHook(() => useChat(userId));

    await act(async () => {
      await result.current.sendMessage('Will fail');
    });
    expect(result.current.error).toBe(errorMessage);

    act(() => {
      result.current.clearError();
    });
    expect(result.current.error).toBeUndefined();
  });
});
