import React from 'react';
import MessageBubble from './MessageBubble';
import { Message } from '../../types/chat';
import LoadingSpinner from '../UI/LoadingSpinner'; // Import LoadingSpinner

interface ChatWindowProps {
  messages: Message[];
  messagesEndRef?: React.RefObject<HTMLDivElement>;
  isLoading?: boolean; // Add isLoading prop
}

const ChatWindow: React.FC<ChatWindowProps> = ({ messages, messagesEndRef, isLoading }) => {
  return (
    <div className="flex-grow overflow-y-auto p-4 bg-white rounded-lg shadow-inner h-96">
      {messages.length === 0 ? (
        <div className="flex justify-center items-center h-full text-gray-500">
          <p>No messages yet. Start a conversation!</p>
        </div>
      ) : (
        <div className="space-y-4">
          {messages.map((message) => (
            <MessageBubble
              key={message.id}
              content={message.content}
              sender={message.sender}
              timestamp={message.timestamp}
            />
          ))}
          {/* This div is used for auto-scrolling */}
          <div ref={messagesEndRef} />
        </div>
      )}
      {isLoading && (
        <div className="flex justify-center my-2">
          <LoadingSpinner />
        </div>
      )}
    </div>
  );
};

export default ChatWindow;