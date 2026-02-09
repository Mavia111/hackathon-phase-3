import { useState, useEffect, createContext, useContext } from 'react';

interface AuthContextType {
  user: any;
  login: (credentials: { username: string; password: string }) => Promise<void>;
  logout: () => void;
  isAuthenticated: boolean;
  getToken: () => string | null;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

// Mock authentication provider
export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<any>(null);

  useEffect(() => {
    // Check if user is logged in on initial load
    const token = localStorage.getItem('authToken');
    if (token) {
      // In a real app, you would verify the token with the backend
      // For now, we'll just set a mock user
      try {
        const decodedToken = JSON.parse(atob(token.split('.')[1]));
        setUser(decodedToken);
      } catch (error) {
        console.error('Invalid token in localStorage');
        localStorage.removeItem('authToken');
      }
    }
  }, []);

  const login = async (credentials: { username: string; password: string }) => {
    // In a real app, you would make an API call to authenticate
    // For this implementation, we'll simulate an API call and create a mock token
    return new Promise<void>((resolve, reject) => {
      setTimeout(() => {
        if (credentials.username && credentials.password) {
          // Create a mock JWT token (this is for demo purposes only)
          const mockPayload = {
            user_id: credentials.username,
            exp: Math.floor(Date.now() / 1000) + (60 * 60), // Expires in 1 hour
          };

          const mockToken = `mock.${btoa(JSON.stringify(mockPayload))}.signature`;
          localStorage.setItem('authToken', mockToken);
          setUser(mockPayload);
          resolve();
        } else {
          reject(new Error('Invalid credentials'));
        }
      }, 300); // Simulate network delay
    });
  };

  const logout = () => {
    localStorage.removeItem('authToken');
    setUser(null);
  };

  const getToken = (): string | null => {
    return localStorage.getItem('authToken');
  };

  const value: AuthContextType = {
    user,
    login,
    logout,
    isAuthenticated: !!user,
    getToken,
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

export const useAuth = (): AuthContextType => {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};