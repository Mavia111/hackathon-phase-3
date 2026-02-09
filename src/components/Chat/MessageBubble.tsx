import React from 'react';

interface MessageBubbleProps {
  content: string;
  sender: 'user' | 'ai';
  timestamp?: string;
}

const MessageBubble: React.FC<MessageBubbleProps> = ({ content, sender, timestamp }) => {
  const isUser = sender === 'user';

  return (
    <div className={`flex ${isUser ? 'justify-end' : 'justify-start'} mb-3`}>
      <div
        className={`max-w-[80%] sm:max-w-[70%] px-4 py-3 rounded-xl ${
          isUser
            ? 'bg-blue-500 text-white rounded-br-none'
            : 'bg-gray-100 text-gray-800 rounded-bl-none'
        } shadow-sm`}
      >
        <div className="whitespace-pre-wrap break-words">{content}</div>
        {timestamp && (
          <div
            className={`text-xs mt-1 text-right ${
              isUser ? 'text-blue-200' : 'text-gray-500'
            }`}
          >
            {timestamp}
          </div>
        )}
      </div>
    </div>
  );
};

export default MessageBubble;