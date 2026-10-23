// DSL (.lesson.txt) → public/lessons/<course>/weekNN.json  (Python шаардлагагүй)
// Хэрэглээ: node scripts/dsl-build.mjs <файл> [--course X] [--week N] [--overwrite] [--dry]
//   --course/--week өгөөгүй бол файлын `course:` / `week:` мөрийг ашиглана.
import { existsSync, readFileSync } from 'node:fs';
import { compileDsl } from '../src/engine/dsl.js';
import { saveLesson } from './dev-save-plugin.mjs';
import { lintLesson } from './lib/lint.mjs';

const args = process.argv.slice(2);
const file = args.find(a => !a.startsWith('--'));
const opt = name => { const i = args.indexOf(`--${name}`); return i >= 0 ? args[i + 1] : null; };
if (!file) { console.error('Хэрэглээ: node scripts/dsl-build.mjs <файл> [--course X] [--week N] [--overwrite] [--dry]'); process.exit(2); }

// бэлэн зургууд (хичээлээс гаргаж авсан): promo-src/figures.json — node scripts/extract-figures.mjs
const FIG = new URL('../promo-src/figures.json', import.meta.url);
const figures = existsSync(FIG) ? JSON.parse(readFileSync(FIG, 'utf8')) : {};
const { lesson, errors, course: fileCourse } = compileDsl(readFileSync(file, 'utf8'), { figures });
if (errors.length) { for (const e of errors) console.error('АЛДАА ' + e); process.exit(1); }

// Урьд үүсгэсэн дуу (scripts/make-audio.mjs) байвал самбарт `audio` замыг автоматаар холбоно — дахин бүтээхэд алдагдахгүй
{
  const c = opt('course') || fileCourse, w = Number(opt('week') || lesson.week);
  if (c && w) {
    const name = `week${String(w).padStart(2, '0')}`;
    let n = 0;
    for (const b of lesson.boards) {
      const rel = `audio/${name}-board${b.id}.mp3`;
      if (existsSync(`public/lessons/${c}/${rel}`)) { b.audio = rel; n++; }
    }
    if (n) console.log(`дуу холбогдсон самбар: ${n}`);
  }
}
const problems = lintLesson(lesson);
for (const p of problems) console.warn('warn' + p);

const course = opt('course') || fileCourse;
const week = Number(opt('week') || lesson.week);
console.log(`${lesson.boards.length} самбар · байрлалын анхааруулга ${problems.length}`);
if (args.includes('--dry')) process.exit(0);
if (!course || !week) { console.error('--course ба --week (эсвэл файлд course:/week:) шаардлагатай'); process.exit(2); }
try {
  const r = saveLesson(process.cwd(), { course, week, lesson, overwrite: args.includes('--overwrite') });
  console.log(`✓ ${r.path}${r.overwritten ? ' (дарж бичсэн)' : ''}`);
} catch (e) {
  console.error('АЛДАА ' + e.message + (e.code === 'EXISTS' ? ' — --overwrite ашиглана уу' : ''));
  process.exit(1);
}
