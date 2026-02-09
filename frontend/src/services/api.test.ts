import axios from 'axios';
import { chatAPI } from '../services/api';

// Mocking localStorage and axios
const mockLocalStorage = {
  getItem: jest.fn(),
  setItem: jest.fn(),
};
Object.defineProperty(window, 'localStorage', {
  value: mockLocalStorage,
});

jest.mock('axios');
const mockedAxios = axios as jest.Mocked<typeof axios>;

describe('chatAPI', () => {
  const userId = 'testUser';
  const mockConversationId = 'mock-conversation-123';
  const mockMessage = 'Hello API';
  const mockToken = 'mock-token-12345';

  beforeEach(() => {
    // Reset mocks before each test
    jest.clearAllMocks();

    // Set default localStorage mock for token
    mockLocalStorage.getItem.mockReturnValue(`"${mockToken}"`); // localStorage returns stringified value
  });

  it('sendMessage should make a POST request with correct parameters', async () => {
    const mockResponse = { response: 'API Response', conversation_id: mockConversationId };
    mockedAxios.post.mockResolvedValue({ data: mockResponse, status: 200 });

    const result = await chatAPI.sendMessage(userId, mockMessage, mockConversationId);

    expect(mockedAxios.post).toHaveBeenCalledTimes(1);
    expect(mockedAxios.post).toHaveBeenCalledWith(
      `/api/${userId}/chat`,
      {
        message: mockMessage,
        conversation_id: mockConversationId,
      },
      expect.objectContaining({
        headers: {
          Authorization: `Bearer ${mockToken}`,
        },
      })
    );
    expect(result).toEqual(mockResponse);
  });

  it('sendMessage should handle API errors correctly (response error)', async () => {
    const errorResponse = { detail: 'Unauthorized' };
    mockedAxios.post.mockRejectedValue({
      response: { data: errorResponse, status: 401 },
    });

    await expect(chatAPI.sendMessage(userId, mockMessage, mockConversationId))
      .rejects
      .toThrow('Unauthorized');

    expect(mockedAxios.post).toHaveBeenCalledTimes(1);
  });

  it('sendMessage should handle API errors correctly (network error)', async () => {
    mockedAxios.post.mockRejectedValue({ request: true }); // Simulate network error

    await expect(chatAPI.sendMessage(userId, mockMessage, mockConversationId))
      .rejects
      .toThrow('Network error: Unable to reach server');

    expect(mockedAxios.post).toHaveBeenCalledTimes(1);
  });

  it('sendMessage should handle API errors correctly (unknown error)', async () => {
    const unknownError = new Error('Something unexpected happened');
    mockedAxios.post.mockRejectedValue(unknownError);

    await expect(chatAPI.sendMessage(userId, mockMessage, mockConversationId))
      .rejects
      .toThrow('Something unexpected happened');

    expect(mockedAxios.post).toHaveBeenCalledTimes(1);
  });

  it('does not add Authorization header if token is not in localStorage', async () => {
    mockLocalStorage.getItem.mockReturnValue(null);
    const mockResponse = { response: 'No auth response', conversation_id: mockConversationId };
    mockedAxios.post.mockResolvedValue({ data: mockResponse, status: 200 });

    await chatAPI.sendMessage(userId, mockMessage, mockConversationId);

    expect(mockedAxios.post).toHaveBeenCalledTimes(1);
    expect(mockedAxios.post.mock.calls[0][2]).not.toHaveProperty('headers.Authorization');
  });
});
