import { useEffect, useRef } from 'react';
import { Message } from '@/types/chat';
import MessageBubble from './MessageBubble';
import SkeletonLoader from '../SkeletonLoader';

interface MessageListProps {
  messages: Message[];
  isLoading?: boolean;
}

export default function MessageList({ messages, isLoading = false }: MessageListProps) {
  const messagesEndRef = useRef<HTMLDivElement>(null);

  // Scroll to bottom when messages change
  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  return (
    <div className="flex flex-col flex-1" role="list">
      {messages.length === 0 && !isLoading ? (
        <div className="flex flex-col items-center justify-center h-full text-gray-600 py-8">
          <div className="mb-6 flex flex-col items-center">
            <div className="mb-4 p-3 bg-gradient-to-br from-blue-100 to-indigo-100 rounded-full">
              <svg xmlns="http://www.w3.org/2000/svg" className="h-8 w-8 text-blue-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z" />
              </svg>
            </div>
            <h3 className="text-xl font-semibold text-gray-800 mb-2">Welcome to AI Chat Assistant</h3>
            <p className="text-gray-500 max-w-md text-center mb-6">I'm an AI assistant designed to help you with your tasks and answer your questions.</p>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4 w-full max-w-lg">
              <div className="bg-gray-50 p-4 rounded-lg border border-gray-200">
                <h4 className="font-medium text-gray-800 mb-2">💡 Tips</h4>
                <ul className="text-sm text-gray-600 space-y-1">
                  <li>• Ask me anything about your tasks</li>
                  <li>• I can help organize your schedule</li>
                  <li>• Request summaries of conversations</li>
                </ul>
              </div>
              <div className="bg-blue-50 p-4 rounded-lg border border-blue-200">
                <h4 className="font-medium text-blue-800 mb-2">🚀 Quick Start</h4>
                <ul className="text-sm text-blue-700 space-y-1">
                  <li>• "Help me organize my day"</li>
                  <li>• "What can you help me with?"</li>
                  <li>• "Summarize my tasks"</li>
                </ul>
              </div>
            </div>
          </div>
        </div>
      ) : (
        <div className="flex flex-col space-y-2 flex-1 overflow-y-auto">
          {messages.map((message) => (
            <MessageBubble key={message.id} message={message} />
          ))}

          {/* Show skeleton loaders when loading */}
          {isLoading && (
            <>
              <div className="flex justify-start" role="listitem" aria-label="Assistant message loading">
                <div className="bg-gray-100 text-gray-800 px-3 py-2 rounded-xl max-w-[80%] mr-12 border border-gray-200">
                  <SkeletonLoader className="h-3 w-3/4" />
                  <SkeletonLoader className="h-3 w-1/2 mt-1" />
                </div>
              </div>
            </>
          )}
        </div>
      )}
      <div ref={messagesEndRef} aria-live="polite" />
    </div>
  );
}