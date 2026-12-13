// Самбарын MP3 дахь чимээгүй завсруудыг олно (өгүүлбэр эхлэх цагийг тогтооход — `cue`).
// Ажиллуулах: node scripts/audio-silence.mjs public/lessons/<курс>/audio/weekNN-boardM.mp3 [хамгийн богино завсар, сек]
// Headless Chromium-ийн decodeAudioData ашиглана (ffmpeg шаардахгүй). Гаралт: JSON {duration, gaps:[{start,end,len}]}
import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { homedir } from 'node:os';
import { join } from 'node:path';
import { chromium } from 'playwright-core';

export function chromePath() {
  if (process.env.CHROME_PATH) return process.env.CHROME_PATH;
  const root = join(homedir(), '.cache/ms-playwright');
  const dirs = existsSync(root) ? readdirSync(root).filter(d => /^chromium-\d+$/.test(d)).sort().reverse() : [];
  for (const d of dirs) for (const sub of ['chrome-linux64', 'chrome-linux']) {
    const p = join(root, d, sub, 'chrome');
    if (existsSync(p)) return p;
  }
  return '/usr/bin/google-chrome';
}

const [file, min = '0.18'] = process.argv.slice(2);
if (!file) { console.error('Хэрэглээ: node scripts/audio-silence.mjs <файл.mp3> [мин завсар сек]'); process.exit(2); }
const browser = await chromium.launch({ executablePath: chromePath(), headless: true });
try {
  const page = await browser.newPage();
  const out = await page.evaluate(async ({ b64, min }) => {
    const bytes = Uint8Array.from(atob(b64), c => c.charCodeAt(0));
    const ctx = new OfflineAudioContext(1, 1, 44100);
    const buf = await ctx.decodeAudioData(bytes.buffer);
    const x = buf.getChannelData(0), W = Math.round(buf.sampleRate * 0.01); // 10 мс цонх
    const rms = [];
    for (let i = 0; i + W <= x.length; i += W) { let s = 0; for (let j = i; j < i + W; j++) s += x[j] * x[j]; rms.push(Math.sqrt(s / W)); }
    const loud = [...rms].sort((a, b) => a - b)[Math.floor(rms.length * 0.9)];
    const th = loud * 0.05; // ярианы түвшнээс ~26 дБ доогуур
    const gaps = [];
    for (let i = 0; i < rms.length;) {
      if (rms[i] >= th) { i++; continue; }
      let j = i; while (j < rms.length && rms[j] < th) j++;
      if ((j - i) * 0.01 >= min) gaps.push({ start: +(i * 0.01).toFixed(2), end: +(j * 0.01).toFixed(2), len: +((j - i) * 0.01).toFixed(2) });
      i = j;
    }
    return { duration: +buf.duration.toFixed(2), gaps };
  }, { b64: readFileSync(file).toString('base64'), min: Number(min) });
  console.log(JSON.stringify(out));
} finally { await browser.close(); }
