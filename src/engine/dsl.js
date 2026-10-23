// Хичээлийн текст «DSL» → lesson JSON (схем v1). Python/координатгүйгээр самбар бичих зориулалттай.
// Цэвэр функц (React/Node хоёуланд). Гаралтыг validateLesson()-оор шалгана.
//
//   title: Олимпиад анхан шат · 5-р долоо хоног · Инвариант      ← заавал
//   program: 52          week: 5          date: 2026.11.04
//
//   == 1-р хэсэг · Инвариант                  ← хэсэг (заавал биш)
//   -- Нээлт | 10                              ← самбар: гарчиг | минут
//   autoplay: yes      ← сурталчилгаа: бичлэг эхлэхэд бүх самбар өөрөө дараалан бичигдэж, төгсөхөд бичлэг өөрөө хаагдана
//   pace: 2500 15      ← бүх самбарын зурах хурд (px/сек) ба зураас хоорондын завсар (мс); сурталчилгааг богино болгоход
//   audiotext: Дуу хоолойд уншуулах текст (томьёог үгээр: «икс квадрат нэмэх …») — scripts/make-audio.mjs
//   subtitle: Үзэгчид харагдах хадмал (autoplay-д notes-ийн оронд)   hold: 4000 (самбарын дараах хүлээлт, мс)
//   notes: Тайлбар яриа… (дараагийн мөрүүд 2+ зайгаар эхэлвэл үргэлжилнэ)
//   header: Инвариант
//   text: Бодлого 1. Самбарт 6 ширхэг 0 бичнэ.
//   text[blue,24,underline]: Өнгө/хэмжээ/зураас/хүрээ: boxed, bold, thin
//   - жагсаалтын мөр   /  -[blue,28] сонголттой   (→ «· мөр», автомат мөр шилжилттэй)
//   gap: 30    pause: 800    at: 400,300    x: 500
//   frac: 1 / 2            hline: 360..900      box: x0,y0,x1,y1
//   arrow: x0,y0,x1,y1     ellipse: cx,cy,rx,ry   dot: x,y,r
//   maxx: 1080         ← энэ самбарын мөр шилжих баруун хязгаар (зураг баруун талд байхад)
//   figure: circle      ← бэлэн зураг (promo-src/figures.json, `npm run`-гүй: node scripts/extract-figures.mjs) — хичээлийнхтэй яг адил
//   json: {"vline":[800,200,600]}              ← ямар ч түүхий алхам
import { COLORS, WIDTHS } from './plan.js';
import { GLYPHS } from './font.js';
import { validateLesson } from './lesson-schema.js';

const X0 = 360, Y0 = 250, MAX_X = 1790, DEFAULT_SIZE = 20, LH = 2.6;

/** Мөрийн ойролцоо өргөн (plan.js write()-ийн advance-тай ижил, √-ийг хэмжихгүй) */
export function textWidth(text, size) {
  let w = 0;
  for (const ch of text) w += ((GLYPHS[ch]?.[0] ?? 0.6) + 0.2) * size;
  return w;
}

/** Үгээр нь мөр болгон хуваана (maxWidth px). */
export function wrapText(text, size, maxWidth) {
  const words = text.split(/\s+/).filter(Boolean);
  const lines = [];
  let cur = '';
  for (const w of words) {
    const next = cur ? `${cur} ${w}` : w;
    if (cur && textWidth(next, size) > maxWidth) { lines.push(cur); cur = w; } else cur = next;
  }
  if (cur) lines.push(cur);
  return lines.length ? lines : [''];
}

const num = (v, name, errs, ln) => {
  const n = Number(v);
  if (!Number.isFinite(n)) { errs.push(`мөр ${ln}: «${name}» тоо байх ёстой («${v}»)`); return null; }
  return n;
};
const nums = (v, n, errs, ln, what) => {
  const a = String(v).split(/[,\s]+/).filter(Boolean).map(Number);
  if (a.length !== n || a.some(x => !Number.isFinite(x))) {
    errs.push(`мөр ${ln}: ${what} нь ${n} тоо байх ёстой («${v}»)`);
    return null;
  }
  return a;
};

/** `text[blue,24,underline]` → {color, size, width, underline, boxed, lh} */
function parseOpts(raw, errs, ln) {
  const o = {};
  if (!raw) return o;
  for (const tok of raw.split(',').map(s => s.trim()).filter(Boolean)) {
    if (COLORS[tok]) o.color = tok;
    else if (WIDTHS[tok] !== undefined) o.width = tok;
    else if (/^\d+(\.\d+)?$/.test(tok)) o.size = Number(tok);
    else if (tok === 'underline') o.underline = true;
    else if (tok === 'boxed') o.boxed = true;
    else if (/^lh=\d+(\.\d+)?$/.test(tok)) o.lh = Number(tok.slice(3));
    else errs.push(`мөр ${ln}: танигдахгүй сонголт «${tok}»`);
  }
  return o;
}

/**
 * @param {string} source DSL текст
 * @returns {{ lesson: object|null, errors: string[] }}
 */
export function compileDsl(source, { figures = {} } = {}) {
  const errs = [];
  const meta = {};
  const parts = [];
  const boards = [];
  let board = null, part = null, pendingNotes = null;
  let pen = { color: 'black', width: 'medium' }; // самбар доторх харандааны төлөв
  let cx = X0, cy = Y0;
  let maxX = MAX_X; // мөр шилжих баруун хязгаар (самбар бүрд `maxx:`-аар өөрчилнө — зураг баруун талд байх үед)
  const lines = String(source || '').replace(/\r\n?/g, '\n').split('\n');

  const startBoard = (title, minutes) => {
    board = { id: boards.length + 1, title: title || `Самбар ${boards.length + 1}`, minutes: minutes || 10, steps: [{ pen: 'black' }] };
    boards.push(board);
    pen = { color: 'black', width: 'medium' };
    cx = X0; cy = Y0; maxX = MAX_X;
    if (part) part.boards.push(board.id);
  };
  const ensureBoard = ln => {
    if (board) return true;
    errs.push(`мөр ${ln}: эхлээд «-- Самбарын гарчиг» мөр хэрэгтэй`);
    return false;
  };
  const setPen = (steps, color = 'black', width = 'medium') => {
    if (pen.color !== color || pen.width !== width) {
      steps.push(width === 'medium' ? { pen: color } : { pen: color, width });
      pen = { color, width };
    }
  };

  for (let i = 0; i < lines.length; i++) {
    const ln = i + 1;
    const raw = lines[i];
    if (pendingNotes && /^\s{2,}\S/.test(raw)) { pendingNotes.push(raw.trim()); continue; }
    if (pendingNotes) { board.notes = pendingNotes.join(' '); pendingNotes = null; }
    const line = raw.trim();
    if (!line || line.startsWith('//') || line.startsWith('#')) continue;

    // хэсэг / самбар
    let m;
    if ((m = line.match(/^==\s*(.+)$/))) {
      part = { id: parts.length + 1, title: m[1].trim(), boards: [] };
      parts.push(part);
      board = null;
      continue;
    }
    if ((m = line.match(/^--\s*(.*?)(?:\s*\|\s*(\d+))?\s*$/))) { startBoard(m[1].trim(), m[2] ? Number(m[2]) : 10); continue; }

    // жагсаалтын мөр:  «- текст»  эсвэл сонголттой  «-[blue,28] текст»
    if ((m = line.match(/^-(?:\[([^\]]*)\])?\s+(.+)$/))) {
      if (!ensureBoard(ln)) continue;
      const o = parseOpts(m[1], errs, ln);
      const size = o.size || DEFAULT_SIZE;
      setPen(board.steps, o.color || 'black', o.width || 'medium');
      const wrapped = wrapText(m[2], size, maxX - cx - textWidth('· ', size));
      wrapped.forEach((t, k) => {
        board.steps.push({ write: k ? t : `· ${t}`, at: [k ? cx + textWidth('· ', size) : cx, cy], size });
        cy += o.lh || size * LH;
      });
      continue;
    }

    // «түлхүүр[сонголт]: утга»
    m = line.match(/^([a-zA-Z_]+)(?:\[([^\]]*)\])?\s*:\s*(.*)$/);
    if (!m) { errs.push(`мөр ${ln}: ойлгогдсонгүй «${line.slice(0, 40)}»`); continue; }
    const [, key, optRaw, val] = m;

    // самбарын гадна: мета
    if (!board && ['title', 'program', 'week', 'date', 'course', 'autoplay', 'pace'].includes(key)) {
      if (key === 'program' || key === 'week') { const n = num(val, key, errs, ln); if (n !== null) meta[key] = n; }
      else if (key === 'pace') {
        const a = nums(val, 2, errs, ln, 'pace');
        if (a && a[0] > 0 && a[1] >= 0) meta.pace = a; else if (a) errs.push(`мөр ${ln}: pace нь «хурд(>0) завсар(≥0)» байх ёстой`);
      }
      else if (key === 'autoplay') meta.autoplay = /^(yes|true|1|тийм)$/i.test(val.trim());
      else meta[key] = val.trim();
      continue;
    }
    if (!ensureBoard(ln)) continue;
    const steps = board.steps;
    const o = parseOpts(optRaw, errs, ln);
    const size = o.size || DEFAULT_SIZE;

    switch (key) {
      case 'notes':
        pendingNotes = val.trim() ? [val.trim()] : [];
        break;
      case 'subtitle': board.subtitle = val.trim(); break;
      case 'audiotext': board.audioText = val.trim(); break; // дууны текст: томьёог ҮГЭЭР (TTS-д), subtitle-ээс түрүүлнэ
      case 'hold': { const n = num(val, 'hold', errs, ln); if (n !== null) board.hold = n; break; }
      case 'header':
        steps.push({ header: val.trim(), ...(o.color ? { color: o.color } : {}) });
        pen = { color: o.color || 'orange', width: 'bold' }; // plan.js header харандааг ингэж үлдээдэг
        cx = X0; cy = Y0;
        break;
      case 'text': {
        setPen(steps, o.color || 'black', o.width || 'medium');
        const wrapped = wrapText(val.trim(), size, maxX - cx);
        wrapped.forEach((t, k) => {
          const last = k === wrapped.length - 1;
          steps.push({
            write: t, at: [cx, cy], size,
            ...(o.underline && last ? { underline: true } : {}),
            ...(o.boxed && last ? { boxed: true } : {}),
          });
          cy += (o.lh || size * LH);
        });
        break;
      }
      case 'frac': {
        const [a, b] = val.split('/').map(s => s.trim());
        if (!a || !b) { errs.push(`мөр ${ln}: frac нь «хүртвэр / хуваарь» хэлбэртэй`); break; }
        setPen(steps, o.color || 'black', o.width || 'medium');
        const fs = o.size || 22;
        const half = Math.max(textWidth(a, fs), textWidth(b, fs)) / 2;
        steps.push({ frac: [a, b], at: [cx + half, cy + fs], size: fs });
        cy += fs * 4;
        break;
      }
      case 'maxx': { const n = num(val, 'maxx', errs, ln); if (n !== null) maxX = n; break; }
      case 'gap': { const n = num(val, 'gap', errs, ln); if (n !== null) cy += n; break; }
      case 'x': { const n = num(val, 'x', errs, ln); if (n !== null) cx = n; break; }
      case 'at': { const a = nums(val, 2, errs, ln, 'at'); if (a) [cx, cy] = a; break; }
      case 'pause': { const n = num(val, 'pause', errs, ln); if (n !== null) steps.push({ pause: n }); break; }
      case 'hline': {
        const m2 = val.match(/^\s*(-?\d+(?:\.\d+)?)\s*\.\.\s*(-?\d+(?:\.\d+)?)\s*$/);
        if (!m2) { errs.push(`мөр ${ln}: hline нь «x0..x1» хэлбэртэй`); break; }
        setPen(steps, o.color || 'black', o.width || 'medium');
        steps.push({ hline: [Number(m2[1]), Number(m2[2]), cy] });
        cy += 44; // шугамаас доорх текстийн оройн зай
        break;
      }
      case 'box': case 'ellipse': case 'arrow': case 'dot': {
        const need = { box: 4, ellipse: 4, arrow: 4, dot: 3 }[key];
        const a = nums(val, need, errs, ln, key);
        if (a) { setPen(steps, o.color || 'black', o.width || 'medium'); steps.push({ [key]: a }); }
        break;
      }
      case 'figure': {
        const fig = figures[val.trim()];
        if (!fig) { errs.push(`мөр ${ln}: «${val.trim()}» зураг олдсонгүй (байгаа: ${Object.keys(figures).join(', ') || 'байхгүй'})`); break; }
        for (const st of fig.steps) {
          steps.push(st);
          if (st.pen !== undefined) pen = { color: st.pen, width: st.width ?? 'medium' }; // зургийн харандааны төлөв үлдэнэ
        }
        break;
      }
      case 'json': {
        try { steps.push(JSON.parse(val)); } catch (e) { errs.push(`мөр ${ln}: json буруу — ${e.message}`); }
        break;
      }
      default:
        errs.push(`мөр ${ln}: танигдахгүй команд «${key}»`);
    }
  }
  if (pendingNotes && board) board.notes = pendingNotes.join(' ');

  if (meta.pace) for (const b of boards) { b.speed = meta.pace[0]; b.gap = Math.max(1, meta.pace[1]); }
  if (!meta.title) errs.push('title: заавал байх ёстой');
  if (!boards.length) errs.push('нэг ч самбар алга («-- Гарчиг»)');
  for (const b of boards) if (b.steps.length < 2) errs.push(`самбар ${b.id} «${b.title}»: ямар ч алхамгүй`);
  if (parts.some(p => !p.boards.length)) errs.push('хоосон хэсэг байна (самбаргүй)');

  const lesson = {
    version: 1,
    title: meta.title || '',
    ...(meta.program ? { program: meta.program } : {}),
    ...(meta.week ? { week: meta.week } : {}),
    ...(meta.date ? { date: meta.date } : {}),
    ...(meta.autoplay ? { autoplay: true } : {}),
    ...(parts.length ? { parts } : {}),
    boards,
  };
  if (!errs.length) {
    const v = validateLesson(lesson);
    if (!v.ok) errs.push(...v.errors);
  }
  return { lesson: errs.length ? null : lesson, errors: errs, course: meta.course || null };
}
