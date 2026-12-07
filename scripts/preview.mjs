// Хичээлийн самбаруудыг SVG болгон зурж, байрлал давхцаж байгаа эсэхийг хөтөчгүйгээр шалгана.
// Ажиллуулах: node scripts/preview.mjs olympiad-beginner/week01 [гаралтын_хавтас]
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { planBoard } from '../src/engine/plan.js';
import { VIEW } from '../src/engine/view.js'; // нэг эх сурвалж
const [path = 'olympiad-beginner/week01', out = 'preview'] = process.argv.slice(2);
const lesson = JSON.parse(readFileSync(`public/lessons/${path}.json`, 'utf8'));
mkdirSync(out, { recursive: true });

for (const board of lesson.boards) {
  const items = planBoard(board, lesson);
  const images = items.filter(it => it.kind === 'image')
    .map(it => `<image href="${it.src}" x="${it.x}" y="${it.y}" width="${it.w}" height="${it.h}" style="image-rendering:pixelated"/>`);
  const paths = items
    .filter(it => it.kind === 'stroke')
    .map(it => `<polyline fill="none" stroke="${it.color}" stroke-width="${it.width * 2.4}" stroke-linecap="round" stroke-linejoin="round" points="${it.points.map(p => p.map(v => v.toFixed(1)).join(',')).join(' ')}"/>`);
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${VIEW.x} ${VIEW.y} ${VIEW.w} ${VIEW.h}" width="${VIEW.w}" height="${VIEW.h}">
<rect x="${VIEW.x}" y="${VIEW.y}" width="${VIEW.w}" height="${VIEW.h}" fill="#fffcf5"/>
${[...images, ...paths].join('\n')}
</svg>`;
  const file = `${out}/board${board.id}.svg`;
  writeFileSync(file, svg);
  console.log(file, paths.length, 'зураас');
}
