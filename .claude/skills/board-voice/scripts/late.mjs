// Зураас яриандаа амжих эсэхийг тооцоолно (>0.3 сек хоцролт, дууны төгсгөлөөс хэтрэлт).
import { readFileSync } from 'node:fs'; import { tmpdir } from 'node:os'; import { fileURLToPath } from 'node:url';
const R = fileURLToPath(new URL('../../../../', import.meta.url)), W = (process.env.BV_WORK || `${tmpdir()}/board-voice-${process.getuid()}`) + '/';
const [p, ...ids] = process.argv.slice(2); if (!p) { console.error('хичээл: курс/weekNN [самбар …]'); process.exit(2); }
const { TimelineRenderer } = await import(R + 'src/engine/timeline.js'), { cueWarp } = await import(R + 'src/narration.js');
let bad = 0, n = 0;
for (const b of JSON.parse(readFileSync(`${R}public/lessons/${p}.json`)).boards) {
  if (!b.audio || (ids.length && !ids.includes(String(b.id)))) continue;
  const d = JSON.parse(readFileSync(`${W}gaps/${p.replaceAll('/', '-')}-${b.id}.json`)).duration, w = cueWarp(new TimelineRenderer(b, { date: '' }), d); n++;
  if (!w) { bad++; console.log(b.id, 'CUE АЛГА'); continue; }
  const L = w.segs.filter(s => s.late > .3).map(s => `${s.cue}+${s.late.toFixed(1)}`), end = w.segs.at(-1).a1 - d;
  if (L.length || end > .5) { bad++; console.log(b.id, 'max', b.cueMax || 3, 'хоцролт', L.join(' '), end > .5 ? 'төгсгөл+' + end.toFixed(1) : ''); }
}
console.log(n, 'самбар, хоцролттой', bad);
