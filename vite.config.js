import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import basicSsl from '@vitejs/plugin-basic-ssl';
import { VitePWA } from 'vite-plugin-pwa';
import devSavePlugin from './scripts/dev-save-plugin.mjs';

// Дотоод сүлжээнээс (таблет/утас) микрофонтой бичихэд HTTPS шаардлагатай:
//   npm run dev:https   → өөрөө гарын үсэг зурсан cert (хөтөч «үргэлжлүүлэх» гэж асууна)
//   эсвэл mkcert-ээр итгэмжлэгдсэн cert үүсгээд HTTPS_CERT/HTTPS_KEY зааж болно.
const useHttps = process.env.HTTPS === '1';

export default defineConfig({
  plugins: [
    react(),
    devSavePlugin(),                 // зөвхөн dev: POST /__save-lesson (build-д орохгүй)
    ...(useHttps ? [basicSsl()] : []),
    VitePWA({
      registerType: 'prompt',            // бичиж байх үед хэзээ ч авто-reload хийхгүй
      injectRegister: null,              // src/pwa.js гараар бүртгэнэ (шинэчлэх товчтой)
      includeAssets: ['favicon.svg', 'icon-192.png', 'icon-512.png'],
      manifest: {
        name: 'MathMinds Самбар',
        short_name: 'Самбар',
        description: 'Гар бичмэл самбарын видео хичээл',
        lang: 'mn',
        start_url: '/',
        display: 'standalone',
        background_color: '#fffcf5',
        theme_color: '#1971c2',
        icons: [
          { src: '/icon-192.png', sizes: '192x192', type: 'image/png' },
          { src: '/icon-512.png', sizes: '512x512', type: 'image/png', purpose: 'any maskable' },
        ],
      },
      workbox: {
        // App shell л кэшлэнэ; ХИЧЭЭЛҮҮД кэшлэгдэхгүй (deploy дараа хуучин агуулга үлдэхээс сэргийлнэ)
        globPatterns: ['**/*.{js,css,html,svg,png,woff2}'],
        globIgnores: ['**/lessons/**'],
        navigateFallback: '/index.html',
        navigateFallbackDenylist: [/^\/lessons\//],
        runtimeCaching: [
          {
            // Хичээлийн JSON: сүлжээнээс эхэлж, офлайн үед кэшээс
            urlPattern: /\/lessons\/.*\.json$/,
            handler: 'NetworkFirst',
            options: {
              cacheName: 'board-lessons',
              networkTimeoutSeconds: 5,
              expiration: { maxEntries: 400, maxAgeSeconds: 60 * 60 * 24 * 30 },
            },
          },
          {
            urlPattern: /\/lessons\/courses\.json$/,
            handler: 'NetworkFirst',
            options: { cacheName: 'board-courses', networkTimeoutSeconds: 5 },
          },
        ],
      },
      devOptions: { enabled: false },     // dev-д SW байхгүй (cache:'no-cache' хэвээр ажиллана)
    }),
  ],
  server: { port: 5174, host: '0.0.0.0', allowedHosts: ['mini'] }, // дотоод сүлжээнд нээлттэй (http://<IP>:5174)
  define: { 'process.env.IS_PREACT': JSON.stringify('false') },
  test: {
    // Sibling `frontend/` апп-тай ижил идиом
    globals: true,
    environment: 'jsdom',
    setupFiles: './src/test/setup.js',
    css: true,
    // App-ийн анхны import хүнд (Excalidraw, engine) — ачаалалтай машинд 5с хүрэхгүй.
    testTimeout: 30000,
    include: ['src/**/*.{test,spec}.{js,jsx}', 'scripts/**/*.test.mjs'],
  },
});
