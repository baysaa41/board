// Синк шалгалт: самбарыг дуутай нь жинхэнэ хөтчид тоглуулж, `cue` мөч бүрд зураас эхэлсэн эсэхийг хэмжинэ.
// Ажиллуулах: node e2e/sync-check.mjs olympiad-beginner/week05 2 [зургийн хавтас] [play|playTimeline]
import { readFileSync } from 'node:fs';
import { chromium } from 'playwright-core';
import { createServer } from 'vite';

const [path, boardId, shots, mode = 'play'] = process.argv.slice(2);
const lesson = JSON.parse(readFileSync(`public/lessons/${path}.json`, 'utf8'));
const board = lesson.boards.find(b => b.id === Number(boardId));
const server = await createServer({ server: { port: 0, host: '127.0.0.1' }, logLevel: 'error' });
await server.listen();
const base = `http://127.0.0.1:${server.httpServer.address().port}`;
const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH, headless: true, args: ['--autoplay-policy=no-user-gesture-required'] });
let bad = 0;
try {
  const page = await browser.newPage({ viewport: { width: 1400, height: 820 } });
  page.on('pageerror', e => { bad++; console.log('PAGEERROR', String(e)); });
  // App-ийн Narrator доторх <audio>-г барьж авна
  await page.addInitScript(() => { const A = window.Audio; window.Audio = function (...a) { return (window.__audio = new A(...a)); }; });
  // Нэвтрэлт шаардахгүй `promo` хаягаар энэ хичээлийн файлуудыг өгнө (зөвхөн энэ хөтөчид)
  await page.route('**/lessons/promo/week05.json', r => r.fulfill({ path: `public/lessons/${path}.json`, contentType: 'application/json' }));
  await page.route('**/lessons/promo/audio/*.mp3', r => r.fulfill({ path: `public/lessons/${path.split('/')[0]}/${board.audio}`, contentType: 'audio/mpeg' }));
  const part = lesson.parts?.find(p => p.boards.includes(board.id));
  await page.goto(`${base}/?course=promo&lesson=promo/week05${part ? `&part=${part.id}` : ''}${mode === 'playTimeline' ? '&watch=1' : ''}`);
  await page.waitForFunction(() => !!window.__boardPlayer, null, { timeout: 60000 });
  await page.waitForSelector('.board-btn', { timeout: 20000 });
  await page.evaluate(() => {
    const log = (window.__log = []); let on = true;
    const f = () => { const p = window.__boardPlayer, a = window.__audio; if (p?.tl?.warp && a) log.push([a.currentTime, p.tlTime, p.state, a.ended]); if (on) requestAnimationFrame(f); };
    f();
  });
  await page.keyboard.press(String((part?.boards.indexOf(board.id) ?? board.id - 1) + 1));
  await page.waitForFunction(() => window.__audio?.currentTime > 0 && !window.__audio.paused, null, { timeout: 15000 });
  const cues = await page.evaluate(() => window.__boardPlayer.tl.warp.segs.map(s => ({ cue: s.cue, a0: s.a0, d0: s.d0 })));
  for (const t of (shots ? [5.8, 12.5, 30, 42.5] : [])) {
    await page.waitForFunction(x => window.__audio.currentTime >= x, t, { timeout: 60000 });
    await page.screenshot({ path: `${shots}/sync-${t}.png` });
  }
  await page.waitForFunction(() => window.__audio.ended, null, { timeout: 120000 });
  await page.waitForFunction(() => window.__boardPlayer.state === 'idle', null, { timeout: 30000 });
  const log = await page.evaluate(() => window.__log);
  for (const c of cues) {
    const hit = log.find(r => r[1] > c.d0 + 0.001);
    const off = hit ? hit[0] - c.a0 : NaN;
    if (!(Math.abs(off) < 0.25)) bad++;
    if (!(Math.abs(off) < 0.25)) console.log(`cue ${c.cue}  зураас эхэлсэн дууны мөч ${hit?.[0].toFixed(2)}  зөрүү ${off.toFixed(2)} сек`);
  }
  // кадр хоорондын хамгийн урт завсар (удаан машинд зөрүү эндээс гарна) ба цагийн хувиргалтын алдаа
  const gaps = log.slice(1).map((r, i) => r[0] - log[i][0]).sort((x, y) => y - x);
  console.log('хамгийн урт кадрууд (сек):', gaps.slice(0, 5).map(g => g.toFixed(2)).join(' '), '· дундаж кадр/сек', (log.length / log.at(-1)[0]).toFixed(0));
  console.log(`самбар ${boardId}: ${cues.length} тэмдэг, 0.25 сек-ээс их зөрсөн ${bad}, зураг бүрэн ${log.at(-1)[1] > cues.at(-1).d0}`);
} finally { await browser.close(); await server.close(); }
process.exit(bad ? 1 : 0);
