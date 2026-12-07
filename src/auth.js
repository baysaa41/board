// MathMinds нэвтрэлтийг board.mathminds.club дээр ашиглах.
//
// Токен нь энэ origin-ийн localStorage-д (`board:auth`) хадгалагдана.
// mathminds.club-ийн localStorage-д хандах боломжгүй тул нэвтрэлтийг
// mathminds.club/board-sso-оос one-time кодоор авна:
//   board → mathminds /board-sso?return=… → `#sso=<code>` → exchange → JWT.
import { readState } from './url.js';

export const API_BASE = (
  import.meta.env?.VITE_API_BASE_URL || 'https://api.mathminds.club'
).replace(/\/+$/, '');
export const MATHMINDS_URL = (
  import.meta.env?.VITE_MATHMINDS_URL || 'https://mathminds.club'
).replace(/\/+$/, '');

const STORAGE_KEY = 'board:auth';

// Зөвхөн энэ хөтөлбөр нэвтрэлтгүй нээлттэй (сурталчилгааны самбар).
export const PUBLIC_COURSE = 'promo';

function readAuth() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return null;
    const value = JSON.parse(raw);
    return value && typeof value === 'object' ? value : null;
  } catch {
    return null;
  }
}

function writeAuth(next) {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(next));
  } catch {
    /* private mode / quota */
  }
  return next;
}

export function getAuth() {
  return readAuth();
}

export function getToken() {
  return readAuth()?.access || null;
}

export function getUser() {
  return readAuth()?.user || null;
}

export function isAuthenticated() {
  return !!getToken();
}

/** {token, refresh, user} эсвэл {access, refresh, user} — дутууг өмнөхөөс нь хадгална. */
export function setSession(data) {
  const current = readAuth() || {};
  return writeAuth({
    access: data.access || data.token || current.access || null,
    refresh: data.refresh || current.refresh || null,
    user: data.user || current.user || null,
  });
}

export function clearSession() {
  try {
    localStorage.removeItem(STORAGE_KEY);
  } catch {
    /* private mode */
  }
}

export function ssoLoginUrl(returnTo = location.href) {
  return `${MATHMINDS_URL}/board-sso?return=${encodeURIComponent(returnTo)}`;
}

export function ssoLogoutUrl(returnTo = location.href) {
  return `${MATHMINDS_URL}/board-logout?return=${encodeURIComponent(returnTo)}`;
}

/**
 * Нэвтрэлт шаардахгүй: үндсэн хуудас, хөтөлбөрийн долоо хоногийн жагсаалт (хичээл сонгоогүй),
 * сурталчилгааны (`promo/…`) хичээл. Зөвхөн бусад хөтөлбөрийн хичээлийг нээхэд нэвтэрнэ.
 */
export function isPublicState(state = readState()) {
  const lessonCourse = (state.lesson || '').split('/')[0] || null;
  return lessonCourse === null || lessonCourse === PUBLIC_COURSE;
}

async function refreshSession() {
  const auth = readAuth();
  if (!auth?.refresh) return null;
  try {
    const res = await fetch(`${API_BASE}/users/api/token/refresh/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ refresh: auth.refresh }),
    });
    if (!res.ok) {
      clearSession();
      return null;
    }
    const data = await res.json();
    return setSession({ access: data.access, refresh: data.refresh });
  } catch {
    return null;
  }
}

/** Bearer токентой fetch; 401 бол refresh хийж нэг удаа дахин оролдоно. */
export async function apiFetch(path, options = {}) {
  const withToken = (token) => ({
    ...options,
    headers: {
      ...(options.headers || {}),
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
    },
  });

  let auth = readAuth();
  let res = await fetch(`${API_BASE}${path}`, withToken(auth?.access));
  if (res.status === 401) {
    const refreshed = await refreshSession();
    if (refreshed) {
      res = await fetch(`${API_BASE}${path}`, withToken(refreshed.access));
    } else {
      clearSession();
    }
  }
  return res;
}

/** Хадгалсан токеныг серверээр баталгаажуулж, хэрэглэгчийг буцаана. */
export async function fetchCurrentUser() {
  if (!getToken()) return null;
  const res = await apiFetch('/users/api/current-user/');
  if (!res.ok) {
    clearSession();
    return null;
  }
  const user = await res.json();
  setSession({ user });
  return user;
}

/**
 * URL-ийн `#sso=<code>`-г JWT болгож солино. Кодыг дахин ашиглахаас
 * сэргийлж hash-ыг эхлээд арилгана.
 *
 * Нэг л удаа ажиллана: StrictMode-ийн давхар эффект эсвэл зэрэгцээ
 * дуудалт ижил кодыг хоёр удаа солихгүй.
 * @returns {Promise<boolean>} код байсан эсэх
 */
let ssoPromise = null;

export function exchangeSsoHash() {
  if (ssoPromise) return ssoPromise;
  if (typeof location === 'undefined') return Promise.resolve(false);

  const raw = location.hash.replace(/^#/, '');
  if (!raw) return Promise.resolve(false);
  const code = new URLSearchParams(raw).get('sso');
  if (!code) return Promise.resolve(false);

  const url = new URL(location.href);
  url.hash = '';
  history.replaceState(null, '', url);

  ssoPromise = (async () => {
    try {
      const res = await fetch(`${API_BASE}/users/api/board-sso/exchange/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ code }),
      });
      if (!res.ok) return false;
      const data = await res.json();
      setSession(data);
      return true;
    } catch {
      return false;
    }
  })();
  return ssoPromise;
}
