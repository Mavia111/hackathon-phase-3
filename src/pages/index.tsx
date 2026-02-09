import React, { useEffect } from 'react';
import Head from 'next/head';
import { useRouter } from 'next/router';
import MainLayout from '../components/Layout/MainLayout';
import ChatWindow from '../components/Chat/ChatWindow';
import MessageInput from '../components/Chat/MessageInput';
import { useChat } from '../hooks/useChat';
import { useAuth } from '../hooks/useAuth';

const HomePage: React.FC = () => {
  const router = useRouter();
  const { user, isAuthenticated } = useAuth();
  const userId = user?.user_id || 'user-123'; // In a real app, this would come from auth

  const {
    messages,
    isLoading,
    error,
    sendMessage,
  } = useChat(userId);

  // Redirect if not authenticated
  useEffect(() => {
    if (!isAuthenticated) {
      // In a real app, redirect to login page
      // router.push('/login');
      console.log('User not authenticated');
    }
  }, [isAuthenticated, router]);

  const handleSendMessage = (message: string) => {
    sendMessage(message);
  };

  return (
    <MainLayout>
      <Head>
        <title>AI Chatbot - Todo Manager</title>
        <meta name="description" content="Chat with AI to manage your todos" />
      </Head>

      <div className="container mx-auto p-4">
        <h1 className="text-3xl font-bold text-center mb-6">AI Todo Assistant</h1>

        <div className="max-w-2xl mx-auto">
          <ChatWindow
            messages={messages}
            isLoading={isLoading}
            errorMessage={error}
          />

          <MessageInput
            onSendMessage={handleSendMessage}
            isLoading={isLoading}
          />
        </div>
      </div>
    </MainLayout>
  );
};

export default HomePage;