// mp3 → 16 кГц PCM (.o хуучин, .n шинэ) ба хуучин дууны завсар. dtw_remap.py дуудна.
import { chromium } from 'playwright-core'; import { readFileSync, writeFileSync } from 'node:fs'; import { execFileSync } from 'node:child_process'; import { globSync } from 'node:fs'; import { homedir } from 'node:os';
const [W, p, ...ids] = process.argv.slice(2), [c, w] = p.split('/');
const exe = process.env.CHROME_PATH || globSync(homedir() + '/.cache/ms-playwright/chromium-*/chrome-linux*/chrome').at(-1);
const b = await chromium.launch({ executablePath: exe }), g = await b.newPage();
for (const n of ids) { const k = `${c}-${w}-${n}`, old = `${W}/oldmp3/${k}.mp3`;
  for (const [f, t] of [[old, 'o'], [`public/lessons/${c}/audio/${w}-board${n}.mp3`, 'n']]) {
    const r = await g.evaluate(async b64 => { const u = Uint8Array.from(atob(b64), c => c.charCodeAt(0)), x = (await new OfflineAudioContext(1, 1, 16000).decodeAudioData(u.buffer)).getChannelData(0), i = new Int16Array(x.length);
      for (let k = 0; k < x.length; k++) i[k] = Math.max(-1, Math.min(1, x[k])) * 32767; const y = new Uint8Array(i.buffer); let s = '';
      for (let k = 0; k < y.length; k += 32768) s += String.fromCharCode(...y.subarray(k, k + 32768)); return btoa(s); }, readFileSync(f).toString('base64'));
    writeFileSync(`${W}/pcm/${k}.${t}`, Buffer.from(r, 'base64')); }
  writeFileSync(`${W}/gapsold/${k}.json`, execFileSync('node', ['scripts/audio-silence.mjs', old, '0.15'])); }
await b.close();
