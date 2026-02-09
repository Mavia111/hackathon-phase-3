import React from 'react';
import ChatWindow from './ChatWindow';
import MessageInput from './MessageInput';
import useChat from '../../hooks/useChat';

interface ChatInterfaceProps {
  userId: string;
}

const ChatInterface: React.FC<ChatInterfaceProps> = ({ userId }) => {
  const { messages, isLoading, error, handleSendMessage, messagesEndRef } = useChat(userId);

  return (
    <div className="flex flex-col h-full">
      <div className="flex-grow">
        <ChatWindow messages={messages} messagesEndRef={messagesEndRef} />
      </div>

      {error && (
        <div className="mb-4 p-3 bg-red-100 text-red-700 rounded-lg">
          {error}
        </div>
      )}

      <MessageInput onSendMessage={handleSendMessage} disabled={isLoading} />
    </div>
  );
};

export default ChatInterface;