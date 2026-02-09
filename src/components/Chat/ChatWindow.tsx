import React, { useEffect, useRef } from 'react';
import MessageBubble from './MessageBubble';
import LoadingSpinner from '../UI/LoadingSpinner';
import ErrorMessage from '../UI/ErrorMessage';
import { Message } from '../../types/chat';

interface ChatWindowProps {
  messages: Message[];
  isLoading?: boolean;
  errorMessage?: string;
}

const ChatWindow: React.FC<ChatWindowProps> = ({ messages, isLoading, errorMessage }) => {
  const messagesEndRef = useRef<HTMLDivElement>(null);

  // Auto-scroll to bottom when messages change
  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  return (
    <div className="border rounded-lg p-4 bg-white flex flex-col h-[500px] md:h-[600px] lg:h-[70vh] max-h-[70vh]">
      <div className="overflow-y-auto flex-grow mb-4 pr-2 scrollbar-thin scrollbar-thumb-rounded scrollbar-thumb-gray-300">
        {messages.map((msg, index) => (
          <MessageBubble
            key={msg.id || index}
            content={msg.content}
            sender={msg.sender}
            timestamp={msg.timestamp ? new Date(msg.timestamp).toLocaleTimeString() : undefined}
          />
        ))}
        {isLoading && (
          <div className="flex justify-start mb-4">
            <div className="bg-gray-200 text-gray-800 rounded-lg rounded-bl-none px-4 py-2">
              <LoadingSpinner size="sm" />
            </div>
          </div>
        )}
        {errorMessage && (
          <div className="mb-4">
            <ErrorMessage message={errorMessage} />
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>
    </div>
  );
};

export default ChatWindow;