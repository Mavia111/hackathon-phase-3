import { useState, useRef, KeyboardEvent } from 'react';

interface InputBoxProps {
  onSendMessage: (message: string) => void;
  disabled?: boolean;
}

export default function InputBox({ onSendMessage, disabled }: InputBoxProps) {
  const [inputValue, setInputValue] = useState('');
  const textareaRef = useRef<HTMLTextAreaElement>(null);

  const handleSubmit = () => {
    if (inputValue.trim() && !disabled) {
      onSendMessage(inputValue.trim());
      setInputValue('');
      if (textareaRef.current) {
        textareaRef.current.style.height = 'auto';
      }
    }
  };

  const handleKeyDown = (e: KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSubmit();
    }
  };

  const handleResize = () => {
    if (textareaRef.current) {
      textareaRef.current.style.height = 'auto';
      textareaRef.current.style.height = `${Math.min(textareaRef.current.scrollHeight, 150)}px`;
    }
  };

  return (
    <div className="flex items-end gap-2">
      <div className="flex-1 relative">
        <textarea
          ref={textareaRef}
          value={inputValue}
          onChange={(e) => {
            setInputValue(e.target.value);
            handleResize();
          }}
          onKeyDown={handleKeyDown}
          placeholder="Message AI Assistant..."
          disabled={disabled}
          className="w-full border border-gray-300 rounded-lg py-2 px-4 text-sm max-h-32 min-h-[44px] focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 resize-none pr-10"
          rows={1}
          aria-label="Type your message"
          aria-disabled={disabled}
          role="textbox"
          aria-multiline="true"
        />
        <div className="absolute right-3 bottom-2 text-xs text-gray-400">
          {inputValue.length}/1000
        </div>
      </div>
      <button
        onClick={handleSubmit}
        disabled={disabled || !inputValue.trim()}
        className={`px-4 py-2 rounded-lg text-white transition-all duration-200 ${
          disabled || !inputValue.trim()
            ? 'bg-gray-400 cursor-not-allowed'
            : 'bg-blue-600 hover:bg-blue-700 active:scale-95'
        } flex items-center justify-center min-w-[40px] h-[40px]`}
        aria-label="Send message"
      >
        <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5" viewBox="0 0 20 20" fill="currentColor">
          <path d="M10.894 2.553a1 1 0 00-1.788 0l-7 14a1 1 0 001.169 1.409l5-1.429A1 1 0 009 15.571V11a1 1 0 112 0v4.571a1 1 0 00.725.962l5 1.428a1 1 0 001.17-1.408l-7-14z" />
        </svg>
      </button>
    </div>
  );
}