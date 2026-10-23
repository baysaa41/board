import { chromium } from 'playwright-core';
import { createServer } from 'vite';

export const LESSON = 'philosophy/week01';

/** Vite dev серверийг чөлөөт порт дээр асаана. */
export async function startServer() {
  const server = await createServer({ server: { port: 0, host: '127.0.0.1' }, logLevel: 'error', clearScreen: false });
  await server.listen();
  const addr = server.httpServer.address();
  return { server, url: `http://127.0.0.1:${addr.port}` };
}

/** Headless Chrome (rAF ажиллана); хуурамч микрофон; File System Access picker-ийг унтраана. */
export async function launch() {
  const browser = await chromium.launch({
    executablePath: process.env.CHROME_PATH || '/usr/bin/google-chrome',
    headless: true,
    args: ['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream', '--autoplay-policy=no-user-gesture-required'],
  });
  return browser;
}

export async function newPage(browser, { settings = {}, storage = {} } = {}) {
  const ctx = await browser.newContext({ viewport: { width: 1400, height: 820 }, acceptDownloads: true, permissions: ['microphone'] });
  const page = await ctx.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  await page.addInitScript(({ settings, storage }) => {
    window.showSaveFilePicker = undefined; // санах ойд бичнэ → тест татаж авна
    localStorage.setItem('board:settings', JSON.stringify({ countdown: false, ...settings }));
    for (const [k, v] of Object.entries(storage)) localStorage.setItem(k, JSON.stringify(v));
  }, { settings, storage });
  return { page, errors, ctx };
}

export const sceneCount = page => page.evaluate(() => window.__boardApi?.getSceneElements().length ?? -1);
export const scenePoints = page => page.evaluate(() => (window.__boardApi?.getSceneElements() || []).reduce((n, e) => n + (e.points?.length || 0), 0));
export const waitApi = page => page.waitForFunction(() => !!window.__boardApi, null, { timeout: 30_000 });
