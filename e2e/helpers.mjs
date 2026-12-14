import { chromium } from 'playwright-core';
import { createServer } from 'vite';

export const LESSON = 'philosophy/week01';
const E2E_USER = { id: 1, username: 'e2e', first_name: 'E2E' };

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
  // Хичээлүүд MathMinds нэвтрэлттэй (AuthGate): хуурамч session, current-user-т тест өөрөө хариулна (API хаяг .env-ээс хамаарна)
  await ctx.route('**/users/api/current-user/', route => route.fulfill(
    { status: 200, headers: { 'Access-Control-Allow-Origin': '*' }, json: E2E_USER }));
  await page.addInitScript(({ settings, storage, user }) => {
    window.showSaveFilePicker = undefined; // санах ойд бичнэ → тест татаж авна
    localStorage.setItem('board:auth', JSON.stringify({ access: 'e2e-token', refresh: null, user }));
    localStorage.setItem('board:settings', JSON.stringify({ countdown: false, ...settings }));
    for (const [k, v] of Object.entries(storage)) localStorage.setItem(k, JSON.stringify(v));
  }, { settings, storage, user: E2E_USER });
  return { page, errors, ctx };
}

export const sceneCount = page => page.evaluate(() => window.__boardApi?.getSceneElements().length ?? -1);
export const scenePoints = page => page.evaluate(() => (window.__boardApi?.getSceneElements() || []).reduce((n, e) => n + (e.points?.length || 0), 0));
export const waitApi = page => page.waitForFunction(() => !!window.__boardApi, null, { timeout: 60_000 });
