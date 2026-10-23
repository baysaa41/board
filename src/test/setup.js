import { afterEach, beforeEach } from 'vitest';
import { cleanup } from '@testing-library/react';
import '@testing-library/jest-dom/vitest';

// Тест бүрийн дараа React моддыг цэвэрлэнэ
afterEach(() => {
  cleanup();
});

// jsdom-д байхгүй эсвэл дутуу API-нууд (Excalidraw ба App-ийн fit() ашигладаг)
if (typeof window !== 'undefined' && !window.matchMedia) {
  Object.defineProperty(window, 'matchMedia', {
    writable: true,
    value: query => ({
      matches: false,
      media: query,
      onchange: null,
      addListener: () => {},
      removeListener: () => {},
      addEventListener: () => {},
      removeEventListener: () => {},
      dispatchEvent: () => {},
    }),
  });
}

if (typeof globalThis.ResizeObserver === 'undefined') {
  globalThis.ResizeObserver = class {
    observe() {}
    unobserve() {}
    disconnect() {}
  };
}

// Тест хооронд localStorage бохирдохгүй
beforeEach(() => {
  try {
    localStorage.clear();
  } catch {
    /* private mode — store.js өөрөө try/catch-тай */
  }
});
