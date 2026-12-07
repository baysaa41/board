import { createContext, useContext } from 'react';

// AuthGate-аас ирэх нэвтэрсэн хэрэглэгч ба гарах функц.
export const AuthContext = createContext({ user: null, logout: () => {} });

export function useAuth() {
  return useContext(AuthContext);
}
