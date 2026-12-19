
import { createContext, useContext, useState } from "react";
import api from "../services/api";

// Create authentication context
const AuthContext = createContext(null);

// Authentication provider
export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(false);

  // Register a new user
  const register = async (userData) => {
    const response = await api.post(
      "/api/auth/register",
      userData
    );

    return response.data;
  };

  // Login existing user
  const login = async (email, password) => {
    setLoading(true);

    try {
      const response = await api.post("/api/auth/login", {
        email,
        password,
      });

      const token = response.data.access_token;

      sessionStorage.setItem("access_token", token);

      const profileResponse = await api.get("/api/users/me");

      setUser(profileResponse.data);

      return profileResponse.data;
    } catch (error) {
      sessionStorage.removeItem("access_token");
      setUser(null);
      throw error;
    } finally {
      setLoading(false);
    }
  };

  // Logout user
  const logout = () => {
    sessionStorage.removeItem("access_token");
    setUser(null);
  };

  return (
    <AuthContext.Provider
      value={{ user, loading, register, login, logout }}
    >
      {children}
    </AuthContext.Provider>
  );
}

// Custom hook
export function useAuth() {
  return useContext(AuthContext);
}
