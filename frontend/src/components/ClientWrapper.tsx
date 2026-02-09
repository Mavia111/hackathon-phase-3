'use client';

import { NotificationProvider } from '@/context/NotificationContext';
import ErrorBoundary from '@/components/ErrorBoundary';
import { ReactNode } from 'react';

export default function ClientWrapper({ children }: { children: ReactNode }) {
  return (
    <ErrorBoundary>
      <NotificationProvider>
        {children}
      </NotificationProvider>
    </ErrorBoundary>
  );
}