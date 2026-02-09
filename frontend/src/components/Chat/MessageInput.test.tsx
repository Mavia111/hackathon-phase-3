import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import MessageInput from './MessageInput';

describe('MessageInput', () => {
  it('renders correctly with an empty input field', () => {
    render(<MessageInput onSendMessage={jest.fn()} />);
    expect(screen.getByPlaceholderText('Type your message...')).toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'Send' })).toBeDisabled();
  });

  it('enables the send button when input is not empty', () => {
    render(<MessageInput onSendMessage={jest.fn()} />);
    const inputElement = screen.getByPlaceholderText('Type your message...');
    fireEvent.change(inputElement, { target: { value: 'Hello' } });
    expect(screen.getByRole('button', { name: 'Send' })).toBeEnabled();
  });

  it('calls onSendMessage with the input value when send button is clicked', () => {
    const mockOnSendMessage = jest.fn();
    render(<MessageInput onSendMessage={mockOnSendMessage} />);
    const inputElement = screen.getByPlaceholderText('Type your message...');
    const sendButton = screen.getByRole('button', { name: 'Send' });

    fireEvent.change(inputElement, { target: { value: 'Test message' } });
    fireEvent.click(sendButton);

    expect(mockOnSendMessage).toHaveBeenCalledTimes(1);
    expect(mockOnSendMessage).toHaveBeenCalledWith('Test message');
    expect(inputElement).toHaveValue(''); // Input should be cleared after sending
  });

  it('calls onSendMessage when Enter key is pressed', () => {
    const mockOnSendMessage = jest.fn();
    render(<MessageInput onSendMessage={mockOnSendMessage} />);
    const inputElement = screen.getByPlaceholderText('Type your message...');

    fireEvent.change(inputElement, { target: { value: 'Enter pressed' } });
    fireEvent.keyDown(inputElement, { key: 'Enter', code: 'Enter', charCode: 13 });

    expect(mockOnSendMessage).toHaveBeenCalledTimes(1);
    expect(mockOnSendMessage).toHaveBeenCalledWith('Enter pressed');
    expect(inputElement).toHaveValue('');
  });

  it('disables input and send button when isLoading is true', () => {
    render(<MessageInput onSendMessage={jest.fn()} isLoading={true} />);
    const inputElement = screen.getByPlaceholderText('Type your message...');
    const sendButton = screen.getByRole('button', { name: 'Send' });

    expect(inputElement).toBeDisabled();
    expect(sendButton).toBeDisabled();
  });

  it('does not call onSendMessage if input is empty and send button is clicked', () => {
    const mockOnSendMessage = jest.fn();
    render(<MessageInput onSendMessage={mockOnSendMessage} />);
    const sendButton = screen.getByRole('button', { name: 'Send' });

    fireEvent.click(sendButton);

    expect(mockOnSendMessage).not.toHaveBeenCalled();
  });
});
