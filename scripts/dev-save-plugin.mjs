// Dev-only Vite plugin: POST /__save-lesson → public/lessons/<course>/weekNN.json (+ index.json).
// `apply: 'serve'` тул production build-д ОРОХГҮЙ. Зөвхөн loopback/LAN dev серверт ажиллана.
import { existsSync, mkdirSync, readFileSync, renameSync, writeFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { validateLesson } from '../src/engine/lesson-schema.js';

const COURSE_RE = /^[a-z0-9][a-z0-9-]{0,63}$/;
const MAX_BYTES = 8 * 1024 * 1024;

/** Цэвэр функц (тестэд): хүсэлтийг шалгаж бичих замыг буцаана. */
export function resolveSavePath(root, { course, week }) {
  if (typeof course !== 'string' || !COURSE_RE.test(course)) throw new Error('course буруу');
  const w = Number(week);
  if (!Number.isInteger(w) || w < 1 || w > 999) throw new Error('week буруу');
  const name = `week${String(w).padStart(2, '0')}`;
  const base = resolve(root, 'public/lessons');
  const file = resolve(base, course, `${name}.json`);
  if (!file.startsWith(base + '/')) throw new Error('зам буруу');
  return { file, rel: `${course}/${name}`, base };
}

function atomicWrite(file, text) {
  mkdirSync(dirname(file), { recursive: true });
  const tmp = `${file}.tmp-${process.pid}`;
  writeFileSync(tmp, text);
  renameSync(tmp, file);
}

export function saveLesson(root, { course, week, lesson, overwrite = false }) {
  const { file, rel, base } = resolveSavePath(root, { course, week });
  const v = validateLesson(lesson);
  if (!v.ok) throw new Error(`schema алдаа: ${v.errors.slice(0, 3).join('; ')}`);
  const overwritten = existsSync(file);
  if (overwritten && !overwrite) {
    const err = new Error('файл аль хэдийн байна');
    err.code = 'EXISTS';
    throw err;
  }
  atomicWrite(file, JSON.stringify({ version: 1, ...lesson }, null, 1) + '\n');
  // index.json-д бүртгэнэ (байхгүй бол)
  const indexFile = join(base, 'index.json');
  const index = existsSync(indexFile) ? JSON.parse(readFileSync(indexFile, 'utf8')) : [];
  if (!index.some(e => e.path === rel)) {
    index.push({ path: rel, title: lesson.title });
    index.sort((a, b) => a.path.localeCompare(b.path, 'en', { numeric: true }));
    atomicWrite(indexFile, '[\n' + index.map(e => '  ' + JSON.stringify(e)).join(',\n') + '\n]\n');
  }
  return { ok: true, path: `public/lessons/${rel}.json`, overwritten };
}

export default function devSavePlugin() {
  let root = process.cwd();
  return {
    name: 'board-dev-save',
    apply: 'serve',
    configResolved(cfg) { root = cfg.root; },
    configureServer(server) {
      server.middlewares.use('/__save-lesson', (req, res) => {
        const send = (code, body) => {
          res.statusCode = code;
          res.setHeader('Content-Type', 'application/json');
          res.end(JSON.stringify(body));
        };
        if (req.method !== 'POST') return send(405, { error: 'POST шаардлагатай' });
        // CSRF: зөвхөн ижил origin-оос (dev серверийн өөрийн хуудаснаас)
        const origin = req.headers.origin;
        if (origin && new URL(origin).host !== req.headers.host) return send(403, { error: 'origin зөвшөөрөгдөөгүй' });
        let size = 0;
        const chunks = [];
        req.on('data', c => {
          size += c.length;
          if (size > MAX_BYTES) { send(413, { error: 'хэт том' }); req.destroy(); return; }
          chunks.push(c);
        });
        req.on('end', () => {
          try {
            send(200, saveLesson(root, JSON.parse(Buffer.concat(chunks).toString('utf8'))));
          } catch (e) {
            send(e.code === 'EXISTS' ? 409 : 400, { error: e.message, exists: e.code === 'EXISTS' });
          }
        });
      });
    },
  };
}
