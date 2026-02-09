'use client';

import { useState, useEffect } from 'react';
import { useSearchParams } from 'next/navigation';
import useChat from '@/hooks/useChat'; // Updated path to match the new hook location
import useAuth from '@/hooks/useAuth';
import ChatInterface from '../Chat/ChatInterface'; // Using the new component
import { saveConversation, getConversationById, createNewConversation, getUserConversations } from '@/lib/conversation-storage';
import { Conversation } from '@/types/chat';
import ConversationList from './ConversationList';
import NotificationSystem from '../NotificationSystem';
import { useNotifications } from '@/context/NotificationContext';

// Hook to detect screen size
const useMediaQuery = (query: string) => {
  const [matches, setMatches] = useState(false);

  useEffect(() => {
    const media = window.matchMedia(query);
    if (media.matches !== matches) {
      setMatches(media.matches);
    }

    const listener = () => setMatches(media.matches);
    media.addEventListener('change', listener);

    // Clean up the event listener when the component unmounts
    return () => media.removeEventListener('change', listener);
  }, [matches, query]);

  return matches;
};

interface ChatContainerProps {
  userId: string;
}

export default function ChatContainer({ userId }: ChatContainerProps) {
  const { isAuthenticated } = useAuth();
  const searchParams = useSearchParams();
  const isMediumScreen = useMediaQuery('(min-width: 768px)');
  const [sidebarOpen, setSidebarOpen] = useState(isMediumScreen); // Start with sidebar open on medium screens and above

  // Update sidebarOpen when screen size changes
  useEffect(() => {
    setSidebarOpen(isMediumScreen);
  }, [isMediumScreen]);

  if (!isAuthenticated) {
    return (
      <div className="flex items-center justify-center h-full">
        <p>Please log in to access the chat interface.</p>
      </div>
    );
  }

  const { notifications, removeNotification } = useNotifications();

  return (
    <div className="flex h-full flex-col">
      {/* Main chat area without sidebar for a cleaner chatbot experience */}
      <div className="flex-1 flex flex-col min-h-0 bg-gray-50">
        <div className="flex-1 overflow-hidden p-3">
          <ChatInterface userId={userId} />
        </div>
      </div>

      {/* Notification System */}
      <NotificationSystem notifications={notifications} onRemove={removeNotification} />
    </div>
  );
}