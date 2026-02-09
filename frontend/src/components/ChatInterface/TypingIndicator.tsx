export default function TypingIndicator() {
  return (
    <div className="flex justify-start mb-4" role="status" aria-label="Assistant is typing">
      <div className="bg-gray-200 text-gray-800 px-4 py-2 rounded-lg rounded-bl-none">
        <div className="flex items-center">
          <span className="mr-2">AI is typing</span>
          <div className="flex space-x-1" aria-hidden="true">
            <div className="w-2 h-2 bg-gray-500 rounded-full animate-bounce"></div>
            <div className="w-2 h-2 bg-gray-500 rounded-full animate-bounce" style={{ animationDelay: '0.2s' }}></div>
            <div className="w-2 h-2 bg-gray-500 rounded-full animate-bounce" style={{ animationDelay: '0.4s' }}></div>
          </div>
        </div>
      </div>
    </div>
  );
}