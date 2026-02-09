import { useEffect, useState } from 'react';
import { getUserConversations, StoredConversation } from '@/lib/conversation-storage';

interface ConversationListProps {
  userId: string;
  onSelectConversation: (conversationId: string) => void;
  onCreateNewConversation: () => void;
  currentConversationId: string | null;
}

export default function ConversationList({
  userId,
  onSelectConversation,
  onCreateNewConversation,
  currentConversationId
}: ConversationListProps) {
  const [conversations, setConversations] = useState<StoredConversation[]>([]);

  useEffect(() => {
    // Load conversations from localStorage
    const userConversations = getUserConversations(userId);
    // Sort by most recent first
    const sortedConversations = userConversations.sort(
      (a, b) => new Date(b.updatedAt).getTime() - new Date(a.updatedAt).getTime()
    );
    setConversations(sortedConversations);
  }, [userId]);

  const formatDate = (dateString: string) => {
    const date = new Date(dateString);
    return date.toLocaleDateString() + ' ' + date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  };

  return (
    <div className="flex flex-col h-full">
      <div className="p-4 border-b border-gray-200">
        <h2 className="text-lg font-semibold text-gray-800">Conversations</h2>
        <button
          onClick={onCreateNewConversation}
          className="mt-2 w-full py-2 px-4 bg-blue-600 text-white rounded-lg hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 text-sm"
        >
          New Conversation
        </button>
      </div>

      <div className="flex-1 overflow-y-auto">
        {conversations.length === 0 ? (
          <div className="p-4 text-center text-gray-500 italic">
            No conversations yet
          </div>
        ) : (
          <ul className="divide-y divide-gray-200">
            {conversations.map((conversation) => (
              <li key={conversation.id}>
                <button
                  onClick={() => onSelectConversation(conversation.id)}
                  className={`w-full text-left p-3 hover:bg-gray-50 transition-colors ${
                    currentConversationId === conversation.id ? 'bg-blue-50' : ''
                  }`}
                >
                  <div className="font-medium text-gray-900 truncate">
                    {conversation.messages.length > 0
                      ? conversation.messages[0].content.substring(0, 30) + '...'
                      : 'Empty conversation'}
                  </div>
                  <div className="text-xs text-gray-500 mt-1">
                    {formatDate(conversation.updatedAt)}
                  </div>
                </button>
              </li>
            ))}
          </ul>
        )}
      </div>
    </div>
  );
}