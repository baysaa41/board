import { beforeEach, describe, expect, it } from 'vitest';
import { clearSession, getToken, isPublicState, setSession, ssoLoginUrl } from './auth.js';

describe('isPublicState', () => {
  it('сурталчилгааны хөтөлбөр нээлттэй', () => {
    expect(isPublicState({ course: 'promo', lesson: null })).toBe(true);
  });

  it('promo хичээлийн зам нээлттэй', () => {
    expect(isPublicState({ course: null, lesson: 'promo/week05' })).toBe(true);
  });

  it('үндсэн хуудас (хөтөлбөр сонгоогүй) нээлттэй', () => {
    expect(isPublicState({ course: null, lesson: null })).toBe(true);
  });

  it('хөтөлбөрийн долоо хоногийн жагсаалт нээлттэй', () => {
    expect(isPublicState({ course: 'philosophy', lesson: null })).toBe(true);
  });

  it('бусад хөтөлбөрийн хичээл нэвтрэлт шаардана', () => {
    expect(isPublicState({ course: 'philosophy', lesson: 'philosophy/week01' })).toBe(false);
  });
});

describe('ssoLoginUrl', () => {
  it('буцах хаягийг encode хийж /board-sso руу чиглүүлнэ', () => {
    const url = ssoLoginUrl('https://board.mathminds.club/?course=philosophy');
    expect(url).toContain('/board-sso?return=');
    expect(url).toContain('https%3A%2F%2Fboard.mathminds.club');
  });
});

describe('session storage', () => {
  beforeEach(() => {
    clearSession();
    localStorage.clear();
  });

  it('токен ба хэрэглэгчийг хадгална', () => {
    setSession({ token: 'access-1', refresh: 'refresh-1', user: { username: 'bagsh' } });
    expect(getToken()).toBe('access-1');
    expect(JSON.parse(localStorage.getItem('board:auth')).user.username).toBe('bagsh');
  });

  it('refresh дахин ирээгүй үед өмнөхийг хадгална', () => {
    setSession({ token: 'access-1', refresh: 'refresh-1' });
    setSession({ access: 'access-2' });
    const stored = JSON.parse(localStorage.getItem('board:auth'));
    expect(getToken()).toBe('access-2');
    expect(stored.refresh).toBe('refresh-1');
  });

  it('clearSession токеныг устгана', () => {
    setSession({ token: 'access-1' });
    clearSession();
    expect(getToken()).toBe(null);
  });
});
