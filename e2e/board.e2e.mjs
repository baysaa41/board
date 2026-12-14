import { execFileSync } from 'node:child_process';
import { existsSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { LESSON, launch, newPage, scenePoints, startServer, waitApi } from './helpers.mjs';

let srv, browser;
beforeAll(async () => { srv = await startServer(); browser = await launch(); });
afterAll(async () => { await browser?.close(); await srv?.server.close(); });

const open = async (page, qs = '') => {
  await page.goto(`${srv.url}/?course=philosophy&lesson=${LESSON}&part=1${qs}`);
  await waitApi(page);
  await page.waitForSelector('.board-btn');
};

describe('багшийн горим', () => {
  it('самбар хөдөлгөөнтэй зурагдаж, Space-ээр түр зогсоно', async () => {
    const { page, errors, ctx } = await newPage(browser);
    await open(page);
    await page.keyboard.press('1');
    await page.waitForFunction(() => (window.__boardApi.getSceneElements().length) > 3, null, { timeout: 15_000 });
    await page.keyboard.press(' ');
    const a = await scenePoints(page);
    await page.waitForTimeout(700);
    const b = await scenePoints(page);
    expect(b).toBe(a);                       // зогссон
    await page.keyboard.press(' ');
    await page.waitForFunction(p => window.__boardApi.getSceneElements().reduce((n, e) => n + (e.points?.length || 0), 0) > p, a, { timeout: 10_000 });
    expect(errors).toEqual([]);
    await ctx.close();
  });

  it('огноо: дараагийн самбарт арилгалгүй, бичилтгүйгээр шууд харагдана', async () => {
    const { page, errors, ctx } = await newPage(browser);
    await open(page);
    await page.keyboard.press('2');
    await page.waitForTimeout(80);                                  // анимац дөнгөж эхэлсэн
    const early = await page.evaluate(() => window.__boardApi.getSceneElements().length);
    expect(early).toBeGreaterThanOrEqual(8);                        // огнооны зураасууд аль хэдийн байна
    await ctx.close();
    expect(errors).toEqual([]);
  });

  it('бичлэг: R → самбар → R, видео + бүлэг + субтитр татагдана', async () => {
    const { page, errors, ctx } = await newPage(browser);
    await open(page);
    const downloads = [];
    page.on('download', d => downloads.push(d));
    await page.keyboard.press('r');
    await page.waitForSelector('.rec.on', { timeout: 10_000 });
    await page.keyboard.press('Shift+1');   // самбарыг шууд харуулна → бүлэг тэмдэглэгдэнэ
    await page.keyboard.press('1');
    await page.waitForTimeout(3500);
    await page.keyboard.press('r');
    await page.waitForFunction(() => document.querySelector('.toast')?.textContent.includes('видео'), null, { timeout: 20_000 });
    const names = downloads.map(d => d.suggestedFilename());
    expect(names.some(n => /\.(mp4|webm)$/.test(n))).toBe(true);
    expect(names.some(n => n.endsWith('-chapters.vtt'))).toBe(true);
    expect(names.some(n => n.endsWith('-subtitles.vtt'))).toBe(true);
    const video = downloads.find(d => /\.(mp4|webm)$/.test(d.suggestedFilename()));
    const path = await video.path();
    expect(readFileSync(path).length).toBeGreaterThan(1000);
    const sub = downloads.find(d => d.suggestedFilename().endsWith('-subtitles.vtt'));
    expect(readFileSync(await sub.path(), 'utf8')).toMatch(/^WEBVTT/);
    expect(errors).toEqual([]);
    await ctx.close();
  });

  it('perBoard горим: R нь take-г тусдаа файл болгоно; T — идэвхтэйг устгаж, хадгалсныг дараагийн take болгоно', async () => {
    const { page, errors, ctx } = await newPage(browser, { settings: { perBoard: true } });
    await open(page);
    const videos = [];
    page.on('download', d => { if (/\.(mp4|webm)$/.test(d.suggestedFilename())) videos.push(d.suggestedFilename()); });
    const stopAndWait = async () => {
      await page.keyboard.press('r');
      await page.waitForFunction(() => !document.querySelector('.rec.on'), null, { timeout: 20_000 });
    };
    await page.keyboard.press('r');
    await page.waitForSelector('.rec.on', { timeout: 10_000 });
    await page.waitForTimeout(2000);
    await page.keyboard.press('t');           // идэвхтэй take-г УСТГАЖ, ижил дугаараар дахин эхэлнэ
    await page.waitForFunction(() => !document.querySelector('.rec.on'), null, { timeout: 10_000 });
    await page.waitForSelector('.rec.on', { timeout: 10_000 });   // удаан машин дээр дахин эхлэхийг хүлээнэ
    await page.waitForTimeout(2000);
    await stopAndWait();
    await page.waitForFunction(() => document.querySelector('.toast')?.textContent.includes('видео'), null, { timeout: 20_000 });
    expect(videos).toHaveLength(1);
    expect(videos[0]).toMatch(/board1-take1/);
    await page.keyboard.press('t');           // хадгалагдсан take-ийн дараа → take 2
    await page.waitForSelector('.rec.on', { timeout: 10_000 });
    await page.waitForTimeout(2000);
    await stopAndWait();
    await page.waitForFunction(() => document.querySelector('.toast')?.textContent.includes('видео'), null, { timeout: 20_000 });
    expect(videos).toHaveLength(2);
    expect(videos[1]).toMatch(/board1-take2/);
    expect(errors).toEqual([]);
    await ctx.close();
  });

  it('бичлэг дууссаны дараа серверт оруулна (multipart, Bearer token, субтитр)', async () => {
    const url = `${srv.url}/api/club-videos/upload-recording/`;
    const { page, errors, ctx } = await newPage(browser, { settings: { uploadUrl: url, uploadToken: 'tok123', uploadClub: '7' } });
    await open(page);
    let seen = null;
    await page.route('**/upload-recording/', async route => {
      const req = route.request();
      seen = { auth: req.headers().authorization, ctype: req.headers()['content-type'], size: req.postDataBuffer()?.length || 0, body: req.postDataBuffer()?.toString('latin1') || '' };
      await route.fulfill({ status: 201, contentType: 'application/json', body: JSON.stringify({ id: 1 }) });
    });
    await page.keyboard.press('r');
    await page.waitForSelector('.rec.on', { timeout: 10_000 });
    await page.keyboard.press('1');
    await page.waitForTimeout(3000);
    await page.keyboard.press('r');
    await page.waitForFunction(() => document.querySelector('.toast')?.textContent.includes('Серверт оруулагдав'), null, { timeout: 30_000 });
    expect(seen.auth).toBe('Bearer tok123');
    expect(seen.ctype).toMatch(/^multipart\/form-data/);
    expect(seen.body).toMatch(/name="club"\r\n\r\n7/);
    expect(seen.body).toMatch(/name="video"; filename="[^"]+\.(mp4|webm)"/);
    expect(seen.body).toMatch(/name="subtitles"; filename="subtitles.vtt"/);
    expect(seen.size).toBeGreaterThan(1000);
    expect(errors).toEqual([]);
    await ctx.close();
  });

  it('сурталчилгаа (autoplay): R дарахад бүх самбар өөрөө бичигдэж, бичлэг өөрөө дуусч, хадмал татагдана', async () => {
    const { page, errors, ctx } = await newPage(browser);
    await page.goto(`${srv.url}/?course=promo&lesson=promo/week05`);
    await waitApi(page);
    await page.waitForSelector('.board-btn');
    expect(await page.$$eval('.board-btn', b => b.length)).toBe(5);
    const downloads = [], objs = [];
    page.on('download', d => { downloads.push(d.suggestedFilename()); objs.push(d); });
    await page.keyboard.press('r');                 // ЗӨВХӨН R — өөр юу ч дарахгүй
    await page.waitForSelector('.rec.on', { timeout: 10_000 });
    // сүүлийн самбар (5) руу өөрөө шилжиж, төгсөхөд бичлэг өөрөө хаагдана (дууны хугацаагаар ~90 сек)
    await page.waitForFunction(() => document.querySelector('.board-btn.active')?.textContent.includes('Бүртгэл'), null, { timeout: 150_000 });
    await page.waitForFunction(() => !document.querySelector('.rec.on'), null, { timeout: 90_000 });
    await page.waitForFunction(() => document.querySelector('.toast')?.textContent.includes('видео'), null, { timeout: 20_000 });
    expect(downloads.some(n => /\.(mp4|webm)$/.test(n))).toBe(true);
    const sub = downloads.find(n => n.endsWith('-subtitles.vtt'));
    expect(sub).toBeTruthy();
    expect(downloads.some(n => n.endsWith('-chapters.vtt'))).toBe(true);
    // бичлэгт самбарын дуу ОРСОН эсэх: аудио трек байна, чимээгүй биш
    const video = objs.find(d => /\.(mp4|webm)$/.test(d.suggestedFilename()));
    const file = await video.path();
    const probe = JSON.parse(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'stream=codec_type,duration', '-of', 'json', file]).toString());
    expect(probe.streams.some(s => s.codec_type === 'audio')).toBe(true);
    const log = execFileSync('sh', ['-c', `ffmpeg -i '${file}' -vn -af volumedetect -f null - 2>&1 | grep mean_volume`]).toString();
    const mean = Number(log.match(/mean_volume: (-?[\d.]+) dB/)?.[1]);
    expect(mean).toBeGreaterThan(-45);              // чимээгүй биш (дуу орсон)
    expect(errors).toEqual([]);
    await ctx.close();
  }, 300_000);

  it('дутуу тасарсан бичлэгийн анхааруулга гарна', async () => {
    const { page, ctx } = await newPage(browser, { storage: { 'board:recording': { lesson: LESSON, part: 1, board: 2, name: 'x', at: new Date().toISOString() } } });
    await open(page);
    await page.waitForSelector('.warn-bar.interrupted');
    expect(await page.textContent('.warn-bar.interrupted')).toMatch(/дутуу тасарсан/);
    await page.click('.warn-bar.interrupted button:last-child');
    expect(await page.$('.warn-bar.interrupted')).toBeNull();
    await ctx.close();
  });
});

describe('сурагчийн горим (watch)', () => {
  it('гулсуураар урагш/хойш шилжүүлнэ, бичлэгийн товч байхгүй', async () => {
    const { page, errors, ctx } = await newPage(browser);
    await open(page, '&watch=1');
    expect(await page.$('.rec')).toBeNull();
    expect(await page.$('.scrub')).not.toBeNull();
    await page.click('.board-btn >> nth=0');
    await page.waitForFunction(() => Number(document.querySelector('.scrub').max) > 1);
    await page.click('button[title^="Тоглуулах"]');   // зогсоно
    const max = Number(await page.getAttribute('.scrub', 'max'));
    await page.$eval('.scrub', (el, v) => {
      const set = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set;
      set.call(el, String(v)); el.dispatchEvent(new Event('input', { bubbles: true }));
    }, max);
    const full = await scenePoints(page);
    expect(full).toBeGreaterThan(50);
    await page.$eval('.scrub', el => {
      const set = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set;
      set.call(el, String(0)); el.dispatchEvent(new Event('input', { bubbles: true }));
    });
    expect(await scenePoints(page)).toBeLessThan(full / 4);
    await page.$eval('.scrub', (el, v) => {
      const set = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set;
      set.call(el, String(v)); el.dispatchEvent(new Event('input', { bubbles: true }));
    }, max / 2);
    const half = await scenePoints(page);
    expect(half).toBeGreaterThan(0);
    expect(half).toBeLessThan(full);
    expect(errors).toEqual([]);
    await ctx.close();
  });

  it('Quiz өгөх холбоос quizzes.json-оос гарна', async () => {
    const { page, ctx } = await newPage(browser);
    await open(page, '&watch=1');
    await page.waitForSelector('a.quiz-link');
    const href = await page.getAttribute('a.quiz-link >> nth=0', 'href');
    expect(href).toMatch(/\/quiz\/[0-9a-f-]{36}\/take$/);
    await ctx.close();
  });
});

describe('dev-save endpoint', () => {
  it('lesson-ыг хадгалж, index-д нэмж, давхар бичихээс хамгаална', async () => {
    const file = 'public/lessons/e2e-tmp/week01.json';
    const idxPath = 'public/lessons/index.json';
    const idxBefore = readFileSync(idxPath, 'utf8');
    const lesson = { title: 'E2E', boards: [{ id: 1, steps: [{ pause: 100 }] }] };
    try {
      const post = (body, headers = {}) => fetch(`${srv.url}/__save-lesson`, {
        method: 'POST', headers: { 'Content-Type': 'application/json', ...headers }, body: JSON.stringify(body),
      });
      const r1 = await post({ course: 'e2e-tmp', week: 1, lesson });
      expect(r1.status).toBe(200);
      expect(existsSync(file)).toBe(true);
      expect((await post({ course: 'e2e-tmp', week: 1, lesson })).status).toBe(409);
      expect((await post({ course: '../x', week: 1, lesson })).status).toBe(400);
      expect((await post({ course: 'e2e-tmp', week: 1, lesson }, { Origin: 'http://evil.example' })).status).toBe(403);
      expect((await post({ course: 'e2e-tmp', week: 1, lesson, overwrite: true })).status).toBe(200);
    } finally {
      rmSync('public/lessons/e2e-tmp', { recursive: true, force: true });
      writeFileSync(idxPath, idxBefore);   // index.json-ыг яг хуучнаар нь сэргээнэ
    }
  });
});
