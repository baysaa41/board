// Хичээлийн самбар бүрийн текстээс Nomad Labs (TTS) ашиглан MP3 үүсгэж public/lessons/<курс>/audio/ руу хадгална.
//
// Хэрэглээ:
//   node scripts/make-audio.mjs <курс>/<долоо хоног>                 # ТООЦОО л харуулна (кредит зарцуулахгүй)
//   node scripts/make-audio.mjs promo/week05 --list-voices           # хоолойн жагсаалт (GET /voices)
//   node scripts/make-audio.mjs promo/week05 --voice <voice_id> --yes   # ҮҮСГЭНЭ (кредит зарцуулна)
//   нэмэлт: --stability 0..1, --similarity 0..1 (анхдагч 0.5, 0.75), --take N (ижил текстийг дахин үүсгэх: үгүй бол API хуучныг буцаана)
//   нэмэлт: --field subtitle|notes|audioText (текстийн эх; анхдагч: audioText → subtitle), --board 3 (нэг самбар), --force
//
// Түлхүүр: NOMAD_API_KEY орчны хувьсагч эсвэл ~/.nomad.env (NOMAD_API_KEY=...). Түлхүүр хөтөчид/хичээлд ОРОХГҮЙ.
// АНХААР: API-ийн хариуны бүтэц (audio холбоос) энэ машинд туршигдаагүй — түлхүүр байхгүй. Эхний ажиллуулалтыг
// ганц самбараар (--board N) хийж, хариуг шалгана уу.
import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { homedir } from 'node:os';
import { dirname, join } from 'node:path';

const API = 'https://api.nomadlabs.mn/v1';
const CREDITS_PER_CHAR = 2;

/** Самбарын дууны текст: audioText → (field) → subtitle. Хоосон бол null. */
export function audioTextOf(board, field = null) {
  const order = field ? [field] : ['audioText', 'subtitle'];
  for (const k of order) if (typeof board[k] === 'string' && board[k].trim()) return board[k].replace(/\s+/g, ' ').trim();
  return null;
}

/** Тоо хэмжээний тооцоо (цэвэр функц). */
export function estimate(lesson, { field = null, only = null } = {}) {
  const items = [];
  for (const b of lesson.boards) {
    if (only && b.id !== only) continue;
    const text = audioTextOf(b, field);
    if (text) items.push({ id: b.id, text, chars: [...text].length });
  }
  const chars = items.reduce((n, i) => n + i.chars, 0);
  return { items, chars, credits: chars * CREDITS_PER_CHAR };
}

/** Давтан ажиллуулахад давхар төлөхгүйн тулд тогтмол UUID (хоолой + текстээс). */
export function idempotencyKey(voiceId, text, extra = '') {
  const h = createHash('sha256').update(`${voiceId}\n${text}${extra && `\n${extra}`}`).digest('hex');
  const v = h.slice(0, 32).split('');
  v[12] = '4'; v[16] = '8'; // UUID хувилбар/хувилбарын битүүд
  const s = v.join('');
  return `${s.slice(0, 8)}-${s.slice(8, 12)}-${s.slice(12, 16)}-${s.slice(16, 20)}-${s.slice(20, 32)}`;
}

function loadKey() {
  if (process.env.NOMAD_API_KEY) return process.env.NOMAD_API_KEY.trim();
  const f = join(homedir(), '.nomad.env');
  if (existsSync(f)) {
    const m = readFileSync(f, 'utf8').match(/^NOMAD_API_KEY=(.+)$/m);
    if (m) return m[1].trim();
  }
  return null;
}

const sleep = ms => new Promise(r => setTimeout(r, ms));

async function api(key, path, init = {}) {
  const res = await fetch(`${API}${path}`, { ...init, headers: { Authorization: `Bearer ${key}`, 'Content-Type': 'application/json', ...(init.headers || {}) } });
  const text = await res.text();
  let body; try { body = JSON.parse(text); } catch { body = text; }
  if (!res.ok) {
    const hint = { 401: 'түлхүүр хүчингүй', 402: 'кредит хүрэлцэхгүй', 403: 'багцын эрх хүрэлцэхгүй', 429: 'хязгаарт хүрсэн (Retry-After хүлээнэ үү)' }[res.status] || '';
    throw new Error(`HTTP ${res.status} ${hint} ${typeof body === 'string' ? body.slice(0, 200) : JSON.stringify(body).slice(0, 300)}`);
  }
  return body;
}

async function generate(key, { voiceId, text, title, settings = {}, take = '' }) {
  const extra = Object.keys(settings).length || take ? JSON.stringify([settings, take]) : '';
  const job = await api(key, '/generations', {
    method: 'POST',
    headers: { 'Idempotency-Key': idempotencyKey(voiceId, text, extra) },
    body: JSON.stringify({ voice_id: voiceId, text, language_code: 'mn', title, ...settings }),
  });
  const id = job.id ?? job.data?.id;
  if (!id) throw new Error(`id олдсонгүй: ${JSON.stringify(job).slice(0, 200)}`);
  for (let i = 0; i < 60; i++) {                       // ≤ 5 мин, 5 сек тутам
    await sleep(5000);
    const st = await api(key, `/generations/${id}`);
    const status = st.status ?? st.data?.status;
    if (status === 'completed') break;
    if (status === 'failed' || status === 'needs_review') throw new Error(`үүсгэлт ${status}: ${JSON.stringify(st).slice(0, 200)}`);
    if (i === 59) throw new Error('хугацаа дууслаа');
  }
  const link = await api(key, `/generations/${id}/audio`);
  const url = link.url ?? link.audio_url ?? link.data?.url;
  if (!url) throw new Error(`аудионы холбоос олдсонгүй, хариуны түлхүүрүүд: ${Object.keys(link).join(', ')}`);
  const mp3 = await fetch(url);
  if (!mp3.ok) throw new Error(`MP3 татаж чадсангүй: HTTP ${mp3.status}`);
  return { id, buf: Buffer.from(await mp3.arrayBuffer()) };
}

async function main() {
  const args = process.argv.slice(2);
  const path = args.find(a => !a.startsWith('--') && a.includes('/'));
  const opt = n => { const i = args.indexOf(`--${n}`); return i >= 0 ? args[i + 1] : null; };
  if (!path) { console.error('Хэрэглээ: node scripts/make-audio.mjs <курс>/<долоо хоног> [--voice ID --yes] [--list-voices] [--field F] [--board N] [--force]'); process.exit(2); }
  const lessonFile = `public/lessons/${path}.json`;
  const lesson = JSON.parse(readFileSync(lessonFile, 'utf8'));
  const only = opt('board') ? Number(opt('board')) : null;
  const est = estimate(lesson, { field: opt('field'), only });

  console.log(`${path}: ${est.items.length} самбар · ${est.chars} тэмдэгт · ~${est.credits.toLocaleString('en')} кредит`);
  for (const i of est.items) console.log(`  самбар ${i.id}: ${i.chars} тэмдэгт · ${i.text.slice(0, 60)}${i.text.length > 60 ? '…' : ''}`);

  const key = loadKey();
  if (args.includes('--list-voices')) {
    if (!key) { console.error('NOMAD_API_KEY байхгүй (~/.nomad.env)'); process.exit(1); }
    // нэг хуудас 50 хоолой; --category education гэх мэтээр шүүнэ, --page N
    const page = Number(opt('page') || 1), cat = opt('category');
    const v = await api(key, `/voices?page=${page}`);
    const list = v.data ?? v.voices ?? [];
    if (!list.length) { console.log('хоолой алга. Хариуны түлхүүрүүд:', Object.keys(v).join(', ')); return; }
    const idOf = x => x.voice_id ?? x.id ?? x.uuid ?? '?';
    if (idOf(list[0]) === '?') console.log('ID талбар олдсонгүй, нэг хоолойн түлхүүрүүд:', Object.keys(list[0]).join(', '));
    for (const x of list) {
      if (cat && x.category !== cat) continue;
      console.log(`${idOf(x)}  ${x.name ?? ''}  [${x.category ?? ''}] ${x.required_plan ?? ''}  ${x.description ?? ''}`.slice(0, 170));
    }
    console.log(`\n(хуудас ${v.page ?? page}, ${list.length} хоолой; дараагийн хуудас: --page ${page + 1})`);
    return;
  }
  if (!args.includes('--yes')) { console.log('\n(Тооцоо л харууллаа — үүсгэхгүй. Үүсгэх: --voice <id> --yes)'); return; }
  const voiceId = opt('voice');
  if (!voiceId) { console.error('--voice <voice_id> шаардлагатай (--list-voices-ээр харна)'); process.exit(2); }
  if (!key) { console.error('NOMAD_API_KEY байхгүй (~/.nomad.env эсвэл орчны хувьсагч)'); process.exit(1); }

  const settings = {};
  for (const k of ['stability', 'similarity']) if (opt(k) != null) {
    settings[k] = Number(opt(k));
    if (!(settings[k] >= 0 && settings[k] <= 1)) { console.error(`--${k} 0–1 байх ёстой`); process.exit(2); }
  }
  const take = opt('take') || '';
  const course = path.split('/')[0], name = path.split('/')[1];
  const dir = `public/lessons/${course}/audio`;
  const manifestFile = join(dir, `${name}.manifest.json`);
  const manifest = existsSync(manifestFile) ? JSON.parse(readFileSync(manifestFile, 'utf8')) : {};
  mkdirSync(dir, { recursive: true });
  let spent = 0;
  for (const it of est.items) {
    const hash = createHash('sha256').update(`${voiceId}\n${it.text}`).digest('hex').slice(0, 16);
    const rel = `audio/${name}-board${it.id}.mp3`;
    if (!args.includes('--force') && manifest[it.id]?.hash === hash && existsSync(join(`public/lessons/${course}`, rel))) {
      console.log(`самбар ${it.id}: өөрчлөгдөөгүй — алгаслаа`); continue;
    }
    process.stdout.write(`самбар ${it.id}: үүсгэж байна… `);
    const { id, buf } = await generate(key, { voiceId, settings, take, text: it.text, title: `${lesson.title.slice(0, 90)} · самбар ${it.id}` /* API урт гарчгийг (139 тэмдэгт) HTTP 400-аар буцаадаг */ });
    writeFileSync(join(`public/lessons/${course}`, rel), buf);
    manifest[it.id] = { hash, voiceId, generation: id, chars: it.chars, ...settings, at: new Date().toISOString() };
    writeFileSync(manifestFile, JSON.stringify(manifest, null, 1) + '\n');
    spent += it.chars * CREDITS_PER_CHAR;
    console.log(`${(buf.length / 1024).toFixed(0)} KB → ${rel}`);
    // хичээлийн JSON-д самбарын `audio` замыг бичнэ
    const b = lesson.boards.find(x => x.id === it.id);
    b.audio = rel;
    writeFileSync(lessonFile, JSON.stringify(lesson, null, 1) + '\n');
  }
  console.log(`\nДууслаа. Зарцуулсан кредит ≈ ${spent.toLocaleString('en')}`);
}

if (process.argv[1] && import.meta.url === new URL(process.argv[1], 'file:').href) {
  main().catch(e => { console.error('АЛДАА ' + e.message); process.exit(1); });
}
