// Унших текст (audioText) ↔ Markdown хоёр талын хөрвүүлэгч.
//
// Хэрэглээ:
//   node scripts/audio-text.mjs export [файл]   # JSON → Markdown (анхдагч: scripts/audio-texts.md)
//   node scripts/audio-text.mjs import [файл]   # Markdown → JSON (зөвхөн audioText-ийг шинэчилнэ)
//
// Markdown бүтэц:
//   ## <курс>/<weekNN> — <хичээлийн гарчиг>
//   ### <самбарын дугаар>. <самбарын гарчиг>
//   <унших текст>
//
// Хоосон хэсгийг import үед алгасна — одоо байгаа audioText устахгүй.
import { existsSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = dirname(dirname(fileURLToPath(import.meta.url)));
const LESSONS = join(ROOT, 'public/lessons');
const DEFAULT_MD = join(ROOT, 'scripts/audio-texts.md');

const HEADER = `# Унших текстүүд (Nomad Labs TTS)

<!--
Энэ файлыг засварлаад \`node scripts/audio-text.mjs import\`-оор буцааж JSON руу хийнэ.
- \`## курс/weekNN — гарчиг\` мөрийг бүү өөрчил.
- \`### N. гарчиг\` нь самбарын дугаар; дугаарыг бүү өөрчил.
- Гарчгийн доорх текст нь тухайн самбарын \`audioText\`.
- Хоосон үлдээвэл import үед тухайн самбарын одоогийн текстийг өөрчлөхгүй.
-->`;

/** public/lessons/<курс>/weekNN.json файлуудыг цуглуулна. */
function lessonFiles() {
  const out = [];
  for (const course of readdirSync(LESSONS, { withFileTypes: true })) {
    if (!course.isDirectory()) continue;
    const dir = join(LESSONS, course.name);
    for (const name of readdirSync(dir)) {
      if (!/^week\d+\.json$/.test(name)) continue;
      out.push({ course: course.name, week: name.replace(/\.json$/, ''), path: join(dir, name) });
    }
  }
  return out.sort((a, b) =>
    a.course.localeCompare(b.course) ||
    a.week.localeCompare(b.week, undefined, { numeric: true }));
}

function exportMd(file) {
  const parts = [HEADER];
  let lessons = 0, texts = 0;

  for (const l of lessonFiles()) {
    const data = JSON.parse(readFileSync(l.path, 'utf8'));
    const boards = Array.isArray(data.boards) ? data.boards : [];
    // Зөвхөн дор хаяж нэг audioText-тай хичээлийг экспортолно.
    if (!boards.some(b => String(b.audioText ?? '').trim())) continue;

    lessons++;
    parts.push(`## ${l.course}/${l.week} — ${data.title ?? ''}`.trimEnd());
    for (const b of boards) {
      const text = String(b.audioText ?? '').trim();
      parts.push(`### ${b.id}. ${b.title ?? ''}`.trimEnd());
      parts.push(text || '<!-- хоосон -->');
      if (text) texts++;
    }
  }

  writeFileSync(file, parts.join('\n\n') + '\n', 'utf8');
  console.log(`Экспорт: ${file}\n  ${lessons} хичээл · ${texts} самбарын текст`);
}

function parseMd(source) {
  const lessons = [];
  let lesson = null, board = null;

  for (const line of source.split(/\r?\n/)) {
    const h2 = line.match(/^##\s+([^\s]+)(?:\s+[—–-]\s*(.*))?$/);
    if (h2) {
      lesson = { courseWeek: h2[1], title: h2[2] ?? '', boards: [] };
      lessons.push(lesson);
      board = null;
      continue;
    }

    const h3 = line.match(/^###\s+(\d+)\.\s*(.*)$/);
    if (h3) {
      if (!lesson) { console.warn(`Самбар курсын гадна: ${line}`); continue; }
      board = { id: Number(h3[1]), title: h3[2], lines: [] };
      lesson.boards.push(board);
      continue;
    }

    if (board) board.lines.push(line);
  }

  for (const l of lessons) {
    for (const b of l.boards) {
      b.text = b.lines.join('\n')
        .replace(/<!--[\s\S]*?-->/g, ' ')
        .replace(/\s+/g, ' ')
        .trim();
      delete b.lines;
    }
  }
  return lessons;
}

function importMd(file) {
  const lessons = parseMd(readFileSync(file, 'utf8'));
  let updated = 0, skipped = 0, missing = 0;
  const changedBoards = [];

  for (const l of lessons) {
    const [course, week] = l.courseWeek.split('/');
    if (!course || !week) { console.warn(`Буруу курс: ${l.courseWeek}`); missing++; continue; }

    const path = join(LESSONS, course, `${week}.json`);
    if (!existsSync(path)) { console.warn(`Файл олдсонгүй: ${path}`); missing++; continue; }

    const data = JSON.parse(readFileSync(path, 'utf8'));
    const byId = new Map((data.boards ?? []).map(b => [b.id, b]));
    let changed = false;

    for (const sb of l.boards) {
      if (!sb.text) { skipped++; continue; }
      const b = byId.get(sb.id);
      if (!b) { console.warn(`${l.courseWeek}: самбар ${sb.id} олдсонгүй`); missing++; continue; }
      if (String(b.audioText ?? '') !== sb.text) {
        b.audioText = sb.text;
        changed = true;
        updated++;
        changedBoards.push(`${l.courseWeek}#${sb.id}`);
      }
    }

    if (changed) writeFileSync(path, JSON.stringify(data, null, 1) + '\n', 'utf8');
  }

  console.log(`Импорт: ${updated} самбар шинэчлэгдэв · ${skipped} хоосон алгаслаа${missing ? ` · ${missing} алдаа` : ''}`);
  if (changedBoards.length) console.log(`  Өөрчлөгдсөн: ${changedBoards.join(', ')}`);
}

const [cmd, fileArg] = process.argv.slice(2);
const file = fileArg ? resolve(fileArg) : DEFAULT_MD;

if (cmd === 'export') exportMd(file);
else if (cmd === 'import') importMd(file);
else {
  console.error('Хэрэглээ: node scripts/audio-text.mjs export|import [файл]');
  process.exit(2);
}
