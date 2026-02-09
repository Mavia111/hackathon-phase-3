import React from 'react';
import { render, screen } from '@testing-library/react';
import MessageBubble from './MessageBubble';

describe('MessageBubble', () => {
  it('renders user message correctly', () => {
    const message = { content: 'Hello there!', sender: 'user', timestamp: '2023-01-01T10:00:00Z' };
    render(<MessageBubble {...message} />);

    expect(screen.getByText('Hello there!')).toBeInTheDocument();
    expect(screen.getByText('10:00 AM')).toBeInTheDocument(); // Assuming locale formats to AM/PM
    expect(screen.getByRole('div', { name: /user message/i })).toBeInTheDocument();
  });

  it('renders AI message correctly', () => {
    const message = { content: 'Hi! How can I help?', sender: 'ai', timestamp: '2023-01-01T10:01:00Z' };
    render(<MessageBubble {...message} />);

    expect(screen.getByText('Hi! How can I help?')).toBeInTheDocument();
    expect(screen.getByText('10:01 AM')).toBeInTheDocument(); // Assuming locale formats to AM/PM
    expect(screen.getByRole('div', { name: /ai message/i })).toBeInTheDocument();
  });

  it('renders message without timestamp', () => {
    const message = { content: 'No timestamp here', sender: 'user' };
    render(<MessageBubble {...message} />);

    expect(screen.getByText('No timestamp here')).toBeInTheDocument();
    expect(screen.queryByText(/AM|PM/)).not.toBeInTheDocument();
  });

  it('handles long messages correctly with wrapping', () => {
    const longMessage = 'This is a very long message that should wrap around multiple lines to ensure that the component handles long content gracefully without overflowing its container and maintains readability. '.repeat(5);
    const message = { content: longMessage, sender: 'ai' };
    render(<MessageBubble {...message} />);

    expect(screen.getByText(longMessage)).toBeInTheDocument();
    // Check if the element exists and has some text content
    const bubble = screen.getByText(longMessage);
    expect(bubble).toBeInTheDocument();
  });
});
