import { useState, useEffect, useCallback } from 'react';
import { isAuthenticated, login as authServiceLogin, logout as authServiceLogout, getUserId, getToken } from '@/lib/auth';

const useAuth = () => {
  const [isAuthenticatedUser, setIsAuthenticatedUser] = useState<boolean | null>(null); // Use null as initial state to indicate loading
  const [isLoading, setIsLoading] = useState(true);
  const [userId, setUserId] = useState<string | null>(null);
  const [token, setToken] = useState<string | null>(null);

  // Check authentication status on mount and when token changes
  useEffect(() => {
    const checkAuth = async () => {
      const authenticated = isAuthenticated();
      setIsAuthenticatedUser(authenticated);

      if (authenticated) {
        const userId = getUserId();
        const tokenValue = getToken();
        setUserId(userId);
        setToken(tokenValue);
      } else {
        setUserId(null);
        setToken(null);
      }

      setIsLoading(false);
    };

    // Only run on client side to prevent hydration mismatches
    if (typeof window !== 'undefined') {
      checkAuth();
    }

    // Listen for storage events to handle auth changes in other tabs
    const handleStorageChange = () => {
      checkAuth();
    };

    window.addEventListener('storage', handleStorageChange);
    return () => window.removeEventListener('storage', handleStorageChange);
  }, []);

  // Login function
  const login = useCallback((token: string) => {
    authServiceLogin(token);
    setIsAuthenticatedUser(true);
    const userId = getUserId();
    setUserId(userId);
    setToken(token);
  }, []);

  // Logout function
  const logout = useCallback(() => {
    authServiceLogout();
    setIsAuthenticatedUser(false);
    setUserId(null);
    setToken(null);
  }, []);

  // Refresh authentication status
  const refreshAuthStatus = useCallback(() => {
    const authenticated = isAuthenticated();
    setIsAuthenticatedUser(authenticated);

    if (authenticated) {
      const userId = getUserId();
      const token = getToken();
      setUserId(userId);
      setToken(token);
    } else {
      setUserId(null);
      setToken(null);
    }
  }, []);

  return {
    isAuthenticated: isAuthenticatedUser ?? false, // Return false when null to maintain compatibility
    isLoading,
    userId,
    token,
    login,
    logout,
    refreshAuthStatus,
  };
};

export default useAuth;