// Детерминизмын хяналт: БҮХ хичээлийн БҮХ самбарын planBoard() гаралтын хэш.
// Engine (plan.js / font.js / elements.js)-ийн өөрчлөлт 102 хичээлийн зураасыг хөдөлгөвөл энд тэр даруй мэдэгдэнэ.
// Ажиллуулах: npm run check:determinism          (baseline-тай харьцуулна)
//             node scripts/determinism.mjs --update  (зориуд өөрчилсөн бол baseline-ыг шинэчилнэ)
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { planBoard } from '../src/engine/plan.js';

const BASELINE = new URL('./determinism.baseline.json', import.meta.url);
const index = JSON.parse(readFileSync('public/lessons/index.json', 'utf8'));

export function hashAll() {
  const perLesson = {};
  for (const { path } of index) {
    const lesson = JSON.parse(readFileSync(`public/lessons/${path}.json`, 'utf8'));
    const h = createHash('sha256');
    for (const board of lesson.boards) {
      for (const it of planBoard(board, lesson)) {
        h.update(it.kind === 'pause'
          ? `p${it.ms}|`
          : it.kind === 'image'
          ? `i${it.x},${it.y},${it.w},${it.h},${it.src.length}|`
          : `s${it.color}|${it.width}|${it.points.map(p => `${p[0].toFixed(2)},${p[1].toFixed(2)}`).join(';')}|${it.slot ? `t${it.slot.toFixed(1)}|` : ''}`);
      }
      h.update(`#${board.id}`);
    }
    perLesson[path] = h.digest('hex').slice(0, 16);
  }
  const total = createHash('sha256').update(JSON.stringify(perLesson)).digest('hex');
  return { total, perLesson };
}

if (process.argv[1] && import.meta.url === new URL(process.argv[1], 'file:').href) {
  const now = hashAll();
  if (process.argv.includes('--update')) {
    writeFileSync(BASELINE, JSON.stringify({ total: now.total, lessons: Object.keys(now.perLesson).length, perLesson: now.perLesson }, null, 1) + '\n');
    console.log(`baseline шинэчлэгдлээ: ${now.total.slice(0, 16)} (${Object.keys(now.perLesson).length} хичээл)`);
  } else {
    let base;
    try { base = JSON.parse(readFileSync(BASELINE, 'utf8')); } catch { console.error('baseline байхгүй — --update-ээр үүсгэнэ үү'); process.exit(2); }
    if (base.total === now.total) {
      console.log(`✓ детерминизм: ${now.total.slice(0, 16)} (${Object.keys(now.perLesson).length} хичээл өөрчлөгдөөгүй)`);
    } else {
      const changed = Object.keys(now.perLesson).filter(k => now.perLesson[k] !== base.perLesson[k]);
      console.error(`✗ детерминизм алдагдсан: ${changed.length} хичээл өөрчлөгдсөн`);
      for (const k of changed.slice(0, 20)) console.error('  ' + k);
      process.exit(1);
    }
  }
}
