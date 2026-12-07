import { useEffect, useState } from 'react';
import { AuthContext } from './AuthContext.jsx';
import {
  clearSession,
  exchangeSsoHash,
  fetchCurrentUser,
  isPublicState,
  ssoLoginUrl,
  ssoLogoutUrl,
} from './auth.js';
import { readState } from './url.js';

// Хичээлүүдийг MathMinds нэвтрэлтээр хамгаална. Үндсэн хуудас, долоо хоногийн
// жагсаалт, сурталчилгааны (`promo`) хичээл нэвтрэлтгүй нээлттэй (auth.js isPublicState).
export default function AuthGate({ children }) {
  const [status, setStatus] = useState('checking'); // checking | ready | redirecting
  const [user, setUser] = useState(null);

  useEffect(() => {
    let cancelled = false;

    (async () => {
      await exchangeSsoHash();
      if (cancelled) return;

      let current = null;
      try {
        current = await fetchCurrentUser();
      } catch {
        current = null;
      }
      if (cancelled) return;

      if (current) {
        setUser(current);
        setStatus('ready');
        return;
      }

      if (isPublicState(readState())) {
        setStatus('ready');
        return;
      }

      setStatus('redirecting');
      location.replace(ssoLoginUrl(location.href));
    })();

    return () => {
      cancelled = true;
    };
  }, []);

  // Бүрэн гарах: board-ийн session-ыг устгаад MathMinds-ийн session-ыг ч
  // /board-logout-оор устгана (эсрэг тохиолдолд SSO шууд дахин нэвтрүүлнэ).
  const logout = () => {
    clearSession();
    location.replace(ssoLogoutUrl(location.href));
  };

  if (status === 'ready') {
    return <AuthContext.Provider value={{ user, logout }}>{children}</AuthContext.Provider>;
  }

  return (
    <div className="auth-gate">
      {status === 'redirecting' ? (
        <p>Нэвтрэх хуудас руу шилжиж байна…</p>
      ) : (
        <>
          <div className="auth-spinner" aria-hidden />
          <p>Нэвтрэлт шалгаж байна…</p>
        </>
      )}
    </div>
  );
}
