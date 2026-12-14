// Хичээлийн JSON-ийн schema шалгалт (цэвэр функц — Node скрипт ба тестэд).
// `version` байхгүй бол v1 гэж үзнэ: хуучин 102 хичээл хүчинтэй хэвээр.

export const SCHEMA_VERSION = 1;

/** dispatcher-ийн таних алхмууд (plan.js-ийн дараалалтай нийцнэ) */
export const STEP_KEYS = [
  'pen', 'pause', 'header', 'write', 'frac', 'lines', 'box', 'ellipse',
  'arrow', 'rabbit', 'vline', 'hline', 'line', 'dot', 'dots', 'grid', 'stroke', 'image',
];

/** Алхмын «чимэглэл» талбарууд — dispatcher-ийн түлхүүр биш */
const MODIFIERS = new Set(['width', 'color', 'size', 'at', 'underline', 'boxed', 'lh', 'time', 'cue', 'sticky']);

const isNum = v => typeof v === 'number' && Number.isFinite(v);
const isPoint = v => Array.isArray(v) && v.length === 2 && isNum(v[0]) && isNum(v[1]);
const isNumArray = (v, n) => Array.isArray(v) && v.length === n && v.every(isNum);

function checkStep(step, where, errors) {
  if (!step || typeof step !== 'object' || Array.isArray(step)) {
    errors.push(`${where}: алхам нь объект биш`);
    return;
  }
  const keys = Object.keys(step);
  const dispatch = keys.filter(k => STEP_KEYS.includes(k));
  if (dispatch.length !== 1) {
    errors.push(`${where}: яг нэг үйлдэл байх ёстой, олдсон: ${JSON.stringify(dispatch)}`);
    return;
  }
  for (const k of keys) {
    if (!STEP_KEYS.includes(k) && !MODIFIERS.has(k)) errors.push(`${where}: танигдахгүй талбар «${k}»`);
  }
  if (step.time !== undefined && (!isNum(step.time) || step.time <= 0)) errors.push(`${where}: time нь эерэг тоо (мс) байх ёстой`);
  if (step.cue !== undefined && (!isNum(step.cue) || step.cue < 0)) errors.push(`${where}: cue нь сөрөг биш тоо (дууны сек) байх ёстой`);
  if (step.sticky !== undefined && typeof step.sticky !== 'boolean') errors.push(`${where}: sticky нь true/false байх ёстой`);
  if (step.sticky && step.cue !== undefined) errors.push(`${where}: sticky алхам шууд харагддаг тул cue авахгүй`);
  const kind = dispatch[0];
  const v = step[kind];
  switch (kind) {
    case 'header':
      if (typeof v !== 'string' || !v) errors.push(`${where}: header нь хоосон бус мөр байх ёстой`);
      break;
    case 'write':
      // хоосон мөр зөвшөөрөгдөнө (байрлал тэмдэглэх «спейсер» алхам)
      if (typeof v !== 'string') errors.push(`${where}: write нь мөр байх ёстой`);
      if (!isPoint(step.at)) errors.push(`${where}: write.at нь [x, y] байх ёстой`);
      break;
    case 'lines':
      if (!Array.isArray(v) || !v.every(s => typeof s === 'string')) {
        errors.push(`${where}: lines нь мөрийн массив байх ёстой`);
      }
      if (!isPoint(step.at)) errors.push(`${where}: lines.at нь [x, y] байх ёстой`);
      break;
    case 'frac':
      if (!Array.isArray(v) || v.length !== 2 || !v.every(s => typeof s === 'string')) {
        errors.push(`${where}: frac нь [хүртвэр, хуваарь] байх ёстой`);
      }
      if (!isPoint(step.at)) errors.push(`${where}: frac.at нь [x, y] байх ёстой`);
      break;
    case 'pause':
      if (!isNum(v) || v <= 0) errors.push(`${where}: pause нь эерэг тоо байх ёстой`);
      break;
    case 'pen':
      if (typeof v !== 'string') errors.push(`${where}: pen нь өнгийн нэр байх ёстой`);
      break;
    case 'box':
      if (!isNumArray(v, 4)) errors.push(`${where}: box нь [x0, y0, x1, y1] байх ёстой`);
      break;
    case 'arrow': // [x0, y0, x1, y1] эсвэл [x0, y0, x1, y1, head]
      if (!(Array.isArray(v) && (v.length === 4 || v.length === 5) && v.every(isNum))) {
        errors.push(`${where}: arrow нь [x0, y0, x1, y1(, head)] байх ёстой`);
      }
      break;
    case 'ellipse': // [cx, cy, rx, ry]
      if (!isNumArray(v, 4)) errors.push(`${where}: ellipse нь [cx, cy, rx, ry] байх ёстой`);
      break;
    case 'rabbit': // [cx, cy, r]
      if (!isNumArray(v, 3)) errors.push(`${where}: rabbit нь [cx, cy, r] байх ёстой`);
      break;
    case 'dot':
      if (!isNumArray(v, 3)) errors.push(`${where}: dot нь [x, y, r] байх ёстой`);
      break;
    case 'vline': case 'hline':
      if (!isNumArray(v, 3)) errors.push(`${where}: ${kind} нь 3 тоо байх ёстой`);
      break;
    case 'line':
      if (!Array.isArray(v) || v.length < 2 || !v.every(isPoint)) {
        errors.push(`${where}: line нь ≥2 цэгийн массив байх ёстой`);
      }
      break;
    case 'image': {
      // {"image": {"src": "data:image/png;base64,…", "at": [x, y], "w": 240, "h": 240}} — шууд (зурахгүй) гарч ирнэ
      const s = v;
      if (!s || typeof s !== 'object') { errors.push(`${where}: image нь объект байх ёстой`); break; }
      if (typeof s.src !== 'string' || !/^data:image\/(png|jpeg|svg\+xml);base64,/.test(s.src)) errors.push(`${where}: image.src нь data:image/png|jpeg|svg+xml;base64 URL байх ёстой`);
      if (!isPoint(s.at)) errors.push(`${where}: image.at нь [x, y] байх ёстой`);
      if (!isNum(s.w) || s.w <= 0 || !isNum(s.h) || s.h <= 0) errors.push(`${where}: image.w, image.h нь эерэг тоо байх ёстой`);
      break;
    }
    case 'stroke': {
      const s = v;
      if (!s || typeof s !== 'object') { errors.push(`${where}: stroke нь объект байх ёстой`); break; }
      if (!Array.isArray(s.points) || s.points.length < 2 || !s.points.every(isPoint)) {
        errors.push(`${where}: stroke.points нь ≥2 [x, y] цэг байх ёстой`);
      }
      if (s.color !== undefined && typeof s.color !== 'string') errors.push(`${where}: stroke.color`);
      if (s.width !== undefined && typeof s.width !== 'string' && !isNum(s.width)) errors.push(`${where}: stroke.width`);
      Object.keys(s).forEach(k => {
        if (!['points', 'color', 'width'].includes(k)) errors.push(`${where}: stroke-д танигдахгүй талбар «${k}»`);
      });
      break;
    }
    case 'dots': // [[x, y(, r)], ...]
      if (!Array.isArray(v) || !v.every(p => Array.isArray(p) && (p.length === 2 || p.length === 3) && p.every(isNum))) {
        errors.push(`${where}: dots нь [[x, y(, r)], ...] байх ёстой`);
      }
      break;
    case 'grid': {
      const g = v;
      if (!g || typeof g !== 'object' || !isPoint(g.at) || !isNum(g.cols) || !isNum(g.rows) || !isNumArray(g.cell, 2)) {
        errors.push(`${where}: grid нь {at, cols, rows, cell} шаардана`);
      }
      break;
    }
    default:
      break;
  }
}

/**
 * Хичээлийн JSON-ыг шалгана.
 * @returns {{ok: boolean, version: number, errors: string[]}}
 */
export function validateLesson(lesson) {
  const errors = [];
  if (!lesson || typeof lesson !== 'object' || Array.isArray(lesson)) {
    return { ok: false, version: SCHEMA_VERSION, errors: ['хичээл нь объект биш'] };
  }
  const version = lesson.version === undefined ? SCHEMA_VERSION : lesson.version;
  if (!Number.isInteger(version) || version < 1) errors.push(`version нь эерэг бүхэл тоо байх ёстой: ${lesson.version}`);
  if (typeof lesson.title !== 'string' || !lesson.title) errors.push('title хоосон');
  if (lesson.autoplay !== undefined && typeof lesson.autoplay !== 'boolean') errors.push('autoplay нь true/false байх ёстой');
  if (lesson.boards !== undefined && !Array.isArray(lesson.boards)) errors.push('boards нь массив байх ёстой');
  const boards = lesson.boards || [];
  if (!boards.length) errors.push('boards хоосон');
  for (const board of boards) {
    if (!board || typeof board !== 'object') { errors.push('самбар нь объект биш'); continue; }
    if (!Number.isInteger(board.id)) errors.push(`самбар ${board.id}: id бүхэл тоо байх ёстой`);
    if (!Array.isArray(board.steps) || !board.steps.length) {
      errors.push(`самбар ${board.id}: steps хоосон`);
      continue;
    }
    for (const k of ['subtitle', 'audio', 'audioText']) {
      if (board[k] !== undefined && typeof board[k] !== 'string') errors.push(`самбар ${board.id}: ${k} нь мөр байх ёстой`);
    }
    for (const key of ['speed', 'gap', 'maxStrokeSeconds', 'hold']) {
      if (board[key] !== undefined && (!isNum(board[key]) || board[key] <= 0)) {
        errors.push(`самбар ${board.id}: ${key} нь эерэг тоо байх ёстой`);
      }
    }
    board.steps.forEach((step, i) => checkStep(step, `самбар ${board.id} алхам ${i + 1}`, errors));
  }
  const ids = boards.map(b => b?.id).filter(Number.isInteger);
  const dupes = ids.filter((id, i) => ids.indexOf(id) !== i);
  if (dupes.length) errors.push(`самбар давхардсан id: ${[...new Set(dupes)].join(', ')}`);
  // parts иш татсан board id-ууд байгаа эсэх
  if (lesson.parts) {
    if (!Array.isArray(lesson.parts)) errors.push('parts нь массив байх ёстой');
    else for (const part of lesson.parts) {
      if (!part || !Array.isArray(part.boards)) { errors.push(`хэсэг ${part?.id}: boards массив байх ёстой`); continue; }
      for (const id of part.boards) if (!ids.includes(id)) errors.push(`хэсэг ${part.id}: самбар ${id} олдсонгүй`);
    }
  }
  return { ok: errors.length === 0, version, errors };
}
