// Хичээлийн самбараас зургийг (тэнхлэг, муруй, шүргэгч…) яг хэвээр нь гаргаж promo-src/figures.json-д хадгална.
// Ингэснээр сурталчилгаанд «хичээл дээрхтэй адил» зураг орно. Хичээл өөрчлөгдвөл дахин ажиллуулна:
//   node scripts/extract-figures.mjs
import { readFileSync, writeFileSync } from 'node:fs';

const load = path => JSON.parse(readFileSync(`public/lessons/${path}.json`, 'utf8'));
const week05 = load('math-analysis-1b/week05');
const board = id => week05.boards.find(b => b.id === id).steps;

// [нэр, самбар, эхлэх индекс (орно), төгсгөл (орохгүй), эхлэлийн шалгалт]
const DEFS = [
  ['circle', 1, 16, 31, st => st[0].pen === 'black' && st[1].line && st[1].line[0][1] === 500], // тойрог + (3,4) шүргэгч
  ['leaf', 3, 11, 27, st => st[0].pen === 'black' && st[1].line && st[1].line[0][1] === 520],    // Декартын навч + шүргэгч
];

const out = {};
for (const [name, id, a, b, check] of DEFS) {
  const steps = board(id).slice(a, b);
  if (!check(steps)) throw new Error(`«${name}»: week05 самбар ${id}-ийн бүтэц өөрчлөгдсөн — индексийг шинэчилнэ үү`);
  out[name] = { source: `math-analysis-1b/week05#board${id}[${a}:${b}]`, steps };
}
writeFileSync('promo-src/figures.json', JSON.stringify(out, null, 1) + '\n');
console.log(`promo-src/figures.json: ${Object.entries(out).map(([k, v]) => `${k} (${v.steps.length} алхам)`).join(', ')}`);
