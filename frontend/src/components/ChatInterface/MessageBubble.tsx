import { Message } from '@/types/chat';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';

interface MessageBubbleProps {
  message: Message;
}

export default function MessageBubble({ message }: MessageBubbleProps) {
  const isUser = message.sender === 'user';

  // Format the timestamp from ISO string to readable time
  const formatTime = (timestamp: string) => {
    return new Date(timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  };

  return (
    <div className={`flex ${isUser ? 'justify-end' : 'justify-start'} mb-3`} role="listitem" aria-label={`${isUser ? 'User' : 'Assistant'} message: ${message.content}`}>
      <div
        className={`max-w-[80%] px-3 py-2 rounded-xl text-sm ${
          isUser
            ? 'bg-blue-500 text-white rounded-br-none ml-12'
            : 'bg-white text-gray-800 rounded-bl-none mr-12 border border-gray-200 shadow-sm'
        }`}
        tabIndex={0}
      >
        <div className="break-words">
          <ReactMarkdown
            remarkPlugins={[remarkGfm]}
            components={{
              p: ({node, ...props}) => <p className="mb-2" {...props} />,
              ul: ({node, ...props}) => <ul className="list-disc list-inside mb-2 ml-4" {...props} />,
              ol: ({node, ...props}) => <ol className="list-decimal list-inside mb-2 ml-4" {...props} />,
              li: ({node, ...props}) => <li className="mb-1" {...props} />,
              code: ({node, ...props}) => <code className="bg-gray-100 px-1.5 py-0.5 rounded text-xs font-mono" {...props} />,
              pre: ({node, ...props}) => <pre className="bg-gray-100 p-3 rounded my-2 overflow-x-auto text-sm font-mono" {...props} />,
              strong: ({node, ...props}) => <strong className="font-semibold" {...props} />,
              em: ({node, ...props}) => <em className="italic" {...props} />,
              blockquote: ({node, ...props}) => <blockquote className="border-l-2 border-gray-300 pl-3 italic text-gray-600 my-2" {...props} />,
              h1: ({node, ...props}) => <h1 className="text-xl font-bold mt-4 mb-2" {...props} />,
              h2: ({node, ...props}) => <h2 className="text-lg font-semibold mt-3 mb-2" {...props} />,
              h3: ({node, ...props}) => <h3 className="font-semibold mt-2 mb-2" {...props} />,
            }}
          >
            {message.content}
          </ReactMarkdown>
        </div>

        {/* Timestamp */}
        <div className={`text-xs mt-1 ${isUser ? 'text-blue-100' : 'text-gray-500'}`}>
          <span className="sr-only">Sent at </span>
          {formatTime(message.timestamp)}
        </div>
      </div>
    </div>
  );
}