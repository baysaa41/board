// Хичээлийн JSON-уудыг шалгана: тэмдэгт бүр фонтод байгаа эсэх, самбарын id давхардаагүй эсэх.
// Ажиллуулах: node scripts/check-lessons.mjs
import { readFileSync } from 'node:fs';
import { missingGlyphs } from '../src/engine/font.js';
import { boardText } from '../src/engine/plan.js';

const index = JSON.parse(readFileSync('public/lessons/index.json', 'utf8'));
let bad = 0;
for (const { path } of index) {
  const lesson = JSON.parse(readFileSync(`public/lessons/${path}.json`, 'utf8'));
  const ids = new Set();
  let dup = 0;   // зөвхөн энэ хичээлийн алдаа (өмнө нь глобал `bad` ашиглаж байсан — бөглөө)
  for (const b of lesson.boards) {
    if (ids.has(b.id)) { console.error(`${path}: самбар ${b.id} давхардсан`); bad++; dup++; }
    ids.add(b.id);
    const miss = missingGlyphs(boardText(b) + (lesson.date || ''));
    // фонтод байхгүй тэмдэгтийг браузер «гараар» (fallback.js) зурна — алдаа биш, анхааруулга
    if (miss.length) console.warn(`${path} самбар ${b.id}: фонтод байхгүй, гараар зурагдана ${JSON.stringify(miss)}`);
  }
  console.log(`${path}: ${lesson.boards.length} самбар${dup ? '' : ' ✓'}`);
}
process.exit(bad ? 1 : 0);
