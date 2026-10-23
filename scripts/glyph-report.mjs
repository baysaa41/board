// Фонтын хамрах хүрээний тайлан: аль тэмдэгт GLYPHS-д байгаа, аль нь зөвхөн
// браузерийн «гараар зурах» fallback-аар зурагдахыг курс тус бүрээр харуулна.
// Ажиллуулах: npm run glyph-report   (--json — машинд уншигдах хэлбэр)
import { readFileSync } from 'node:fs';
import { GLYPHS } from '../src/engine/font.js';
import { boardText } from '../src/engine/plan.js';

const asJson = process.argv.includes('--json');
const index = JSON.parse(readFileSync('public/lessons/index.json', 'utf8'));

const covered = new Map(); // ch -> {count, where:Set}
const fallbackOnly = new Map();
const perCourse = {};

const bump = (map, ch, where) => {
  const e = map.get(ch) || { count: 0, where: new Set() };
  e.count++;
  if (e.where.size < 5) e.where.add(where);
  map.set(ch, e);
};

for (const { path } of index) {
  const lesson = JSON.parse(readFileSync(`public/lessons/${path}.json`, 'utf8'));
  const course = path.split('/')[0];
  perCourse[course] ??= { lessons: 0, coveredChars: new Set(), fallbackChars: new Set() };
  perCourse[course].lessons++;
  const texts = [lesson.title || '', ...(lesson.boards || []).map(b => boardText(b) + (b.title || ''))];
  for (const text of texts) {
    for (const ch of new Set([...text])) {
      if (/\s/.test(ch)) continue;
      const where = `${path}`;
      if (GLYPHS[ch]) {
        bump(covered, ch, where);
        perCourse[course].coveredChars.add(ch);
      } else {
        bump(fallbackOnly, ch, where);
        perCourse[course].fallbackChars.add(ch);
      }
    }
  }
}

const fmt = map => [...map.entries()].sort((a, b) => b[1].count - a[1].count || a[0].localeCompare(b[0]));

if (asJson) {
  console.log(JSON.stringify({
    totalGlyphsInFont: Object.keys(GLYPHS).length,
    courses: Object.fromEntries(Object.entries(perCourse).map(([c, s]) => [c, {
      lessons: s.lessons,
      covered: [...s.coveredChars].sort(),
      fallbackOnly: [...s.fallbackChars].sort(),
    }])),
    fallbackOnly: fmt(fallbackOnly).map(([ch, e]) => ({ ch, count: e.count, where: [...e.where] })),
  }, null, 1));
} else {
  console.log(`Фонтод нийт глиф: ${Object.keys(GLYPHS).length}\n`);
  console.log('Курс тус бүр:');
  for (const [course, s] of Object.entries(perCourse)) {
    const fb = [...s.fallbackChars].sort().join('') || '—';
    console.log(`  ${course.padEnd(20)} ${String(s.lessons).padStart(3)} хичээл · GLYPHS ${String(s.coveredChars.size).padStart(4)} тэмдэгт · fallback ${s.fallbackChars.size ? s.fallbackChars.size + ' → ' + fb : '0 ✓'}`);
  }
  if (fallbackOnly.size) {
    console.log('\nЗөвхөн браузерын fallback-аар зурагдах тэмдэгтүүд:');
    for (const [ch, e] of fmt(fallbackOnly)) {
      console.log(`  ${JSON.stringify(ch)}  ×${e.count}  (ж: ${[...e.where][0]})`);
    }
    console.log('\nЗөвлөмж: эдгээрийг src/engine/font.js-ийн GLYPHS-д нэмбэл бүх орчинд ижил харагдана.');
  } else {
    console.log('\nБүх тэмдэгт GLYPHS-д байна ✓');
  }
}
