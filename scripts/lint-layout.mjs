// Нэг хичээлийн самбарын байрлалыг шалгана.
// Ажиллуулах: node scripts/lint-layout.mjs olympiad-beginner/week04
// (Бүх хичээлээр: npm run check:all)
import { readFileSync } from 'node:fs';
import { lintLesson } from './lib/lint.mjs';

const [path] = process.argv.slice(2);
if (!path) {
  console.error('Хэрэглээ: node scripts/lint-layout.mjs <course>/weekNN');
  process.exit(2);
}
const lesson = JSON.parse(readFileSync(`public/lessons/${path}.json`, 'utf8'));
const problems = lintLesson(lesson);
for (const p of problems) console.log(p);
console.log(`${path}: ${problems.length ? problems.length + ' асуудал' : 'байрлал ✓'}`);
process.exit(problems.length ? 1 : 0);
