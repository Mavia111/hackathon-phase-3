import React from 'react';

interface ErrorMessageProps {
  message: string;
  className?: string;
}

const ErrorMessage: React.FC<ErrorMessageProps> = ({ message, className = '' }) => {
  return (
    <div className={`bg-red-50 border border-red-200 text-red-700 p-3 rounded-md relative ${className}`} role="alert">
      <p className="font-semibold mb-1">Error:</p>
      <p className="text-sm">{message}</p>
    </div>
  );
};

export default ErrorMessage;