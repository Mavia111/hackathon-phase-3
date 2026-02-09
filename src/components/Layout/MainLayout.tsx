import React from 'react';

interface MainLayoutProps {
  children: React.ReactNode;
}

const MainLayout: React.FC<MainLayoutProps> = ({ children }) => {
  return (
    <div className="min-h-screen bg-gray-50 flex flex-col">
      <header className="bg-white shadow-sm p-4 border-b border-gray-200">
        <div className="container mx-auto flex justify-between items-center">
          <h1 className="text-2xl font-bold text-gray-800">AI Todo Chat</h1>
          {/* Add auth/user info here if needed */}
        </div>
      </header>
      <main className="flex-grow container mx-auto p-4 flex flex-col">
        {children}
      </main>
      <footer className="bg-gray-800 text-white p-4 text-center text-sm">
        © 2026 AI Todo Chat
      </footer>
    </div>
  );
};

export default MainLayout;
