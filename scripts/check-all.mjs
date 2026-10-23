// БҮХ хичээлийг шалгана: schema, самбарын давхар id, фонтод байхгүй тэмдэгт, байрлал.
// Ажиллуулах: npm run check:all   (сонголт: --quiet — зөвхөн алдаа/дүгнэлт)
// Зөвхөн schema/давхар id нь exit 1; глиф ба байрлал нь анхааруулга (warn) — build-ийг хаахгүй.
import { readFileSync } from 'node:fs';
import { missingGlyphs } from '../src/engine/font.js';
import { boardText } from '../src/engine/plan.js';
import { validateLesson } from '../src/engine/lesson-schema.js';
import { lintLesson } from './lib/lint.mjs';

const quiet = process.argv.includes('--quiet');
const index = JSON.parse(readFileSync('public/lessons/index.json', 'utf8'));

const errors = [];   // fatal
const warnings = []; // мэдээлэл
const byCourse = {};
let glyphWarnLessons = 0, layoutWarnLessons = 0;

for (const { path } of index) {
  const course = path.split('/')[0];
  byCourse[course] ??= { lessons: 0, boards: 0 };
  let lesson;
  try {
    lesson = JSON.parse(readFileSync(`public/lessons/${path}.json`, 'utf8'));
  } catch (e) {
    errors.push(`${path}: JSON уншигдсангүй — ${e.message}`);
    continue;
  }
  const v = validateLesson(lesson);
  if (!v.ok) errors.push(...v.errors.map(e => `${path}: ${e}`));

  byCourse[course].lessons++;
  byCourse[course].boards += lesson.boards?.length || 0;

  // фонтод байхгүй тэмдэгт (браузер гараар зурна — алдаа биш)
  let glyphBad = 0;
  for (const b of lesson.boards || []) {
    const miss = missingGlyphs(boardText(b) + (lesson.date || ''));
    if (miss.length) {
      glyphBad++;
      warnings.push(`${path} самбар ${b.id}: фонтод байхгүй → ${JSON.stringify(miss)}`);
    }
  }
  if (glyphBad) glyphWarnLessons++;

  // байрлал
  const problems = lintLesson(lesson);
  if (problems.length) {
    layoutWarnLessons++;
    warnings.push(...problems.map(p => `${path}:${p.trim()}`));
  }
}

if (!quiet) for (const w of warnings) console.warn('warn ' + w);
if (errors.length) for (const e of errors) console.error('АЛДАА ' + e);

console.log('\nХичээл тус бүр:');
for (const [course, s] of Object.entries(byCourse)) {
  console.log(`  ${course.padEnd(20)} ${String(s.lessons).padStart(3)} хичээл · ${s.boards} самбар`);
}
console.log(`\nНийт: ${index.length} хичээл · ${Object.values(byCourse).reduce((n, s) => n + s.boards, 0)} самбар`);
console.log(`Schema/давхар id алдаа: ${errors.length}`);
console.log(`Анхааруулга: глиф ${glyphWarnLessons} хичээл, байрлал ${layoutWarnLessons} хичээл`);
console.log(errors.length ? '✗ check:all — АЛДААТАЙ' : '✓ check:all — алдаагүй');
process.exit(errors.length ? 1 : 0);
