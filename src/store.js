// Аппын төлөвийг localStorage-д хадгална (энэ апп-д backend байхгүй).
// Бүх хандалт try/catch-тай — private mode эсвэл хаалттай storage-д ч унахгүй.
const PREFIX = 'board:';

const read = (key, fallback) => {
  try {
    const raw = localStorage.getItem(PREFIX + key);
    return raw ? JSON.parse(raw) : fallback;
  } catch {
    return fallback;
  }
};
const write = (key, value) => {
  try {
    localStorage.setItem(PREFIX + key, JSON.stringify(value));
    return true;
  } catch {
    return false;
  }
};

// ---- тохиргоо (чанар, микрофон, дэвсгэр өнгө, далд таб) ----
export const DEFAULT_BG = '#fffcf5';

/** Бичлэгийн чанарын урьдчилан тохируулгууд */
export const QUALITIES = {
  '720p': { label: '720p · 30fps · 3 Mbps', width: 1280, height: 720, fps: 30, videoBitsPerSecond: 3_000_000 },
  '1080p': { label: '1080p · 30fps · 6 Mbps', width: 1920, height: 1080, fps: 30, videoBitsPerSecond: 6_000_000 },
  '1080p60': { label: '1080p · 60fps · 12 Mbps', width: 1920, height: 1080, fps: 60, videoBitsPerSecond: 12_000_000 },
};

export const DEFAULT_SETTINGS = {
  bg: DEFAULT_BG,
  quality: '1080p',
  micDeviceId: null,     // null = системийн анхдагч
  audioSource: 'mic',    // 'mic' | 'none' — 'none' = дуугүй бичих (сурталчилгаа: ая дараа нэмнэ)
  autoPauseHidden: true, // таб далд болоход зураасыг түр зогсоох
  countdown: true,       // бичлэгийн өмнө 3-2-1
  perBoard: false,       // самбар бүрийг тусдаа файл (take) болгож бичих
  narration: true,       // самбарын дууг (MP3) тоглуулах / бичлэгт нэгтгэх
  subtitles: true,       // «Тайлбар яриа»-аас .vtt субтитр гаргах
  uploadUrl: '',         // бичлэг оруулах endpoint (хоосон = оруулахгүй)
  uploadToken: '',       // Bearer token (JWT)
  uploadClub: '',        // ClubVideo үүсгэх клубын id (заавал биш)
};

export function getSettings() {
  const s = read('settings', {});
  return { ...DEFAULT_SETTINGS, ...(s && typeof s === 'object' ? s : {}) };
}
export function setSettings(patch) {
  const next = { ...getSettings(), ...patch };
  write('settings', next);
  return next;
}

// ---- үргэлжлүүлэх ба явц ----
export function getResume() {
  const r = read('resume', null);
  return r && typeof r === 'object' && r.lesson ? r : null;
}
export function setResume(state) {
  return write('resume', state);
}

/** @returns {{boards: Record<string, {recorded: boolean, at: string}>, total: number|null}} */
export function getProgress(lessonPath) {
  const p = read('progress:' + lessonPath, {});
  if (!p || typeof p !== 'object') return { boards: {}, total: null };
  return { boards: p.boards && typeof p.boards === 'object' ? p.boards : {}, total: p.total ?? null };
}

/** Аль самбарыг бичсэн гэж тэмдэглэнэ. `total` = хичээлийн нийт самбарын тоо (✓ тооцоход). */
export function setBoardRecorded(lessonPath, boardId, total = null, at = new Date().toISOString()) {
  const p = getProgress(lessonPath);
  p.boards[boardId] = { recorded: true, at };
  return write('progress:' + lessonPath, {
    boards: p.boards,
    total: total ?? p.total ?? null,
    updated: at,
  });
}

/** 'done' — бүх самбар бичигдсэн, 'partial' — зарим, 'none' — юу ч биш */
export function lessonStatus(lessonPath) {
  const { boards, total } = getProgress(lessonPath);
  const done = Object.values(boards).filter(b => b?.recorded).length;
  if (!done) return 'none';
  return total && done >= total ? 'done' : 'partial';
}

/** Тухайн самбар бичигдсэн эсэх (самбар тус бүрийн тэмдэг) */
export function boardRecorded(lessonPath, boardId) {
  return !!getProgress(lessonPath).boards[boardId]?.recorded;
}

// ---- бичлэгийн явцын тэмдэг (tab унасан/хаагдсан бол сэргээхэд) ----
export function getActiveRecording() {
  const r = read('recording', null);
  return r && typeof r === 'object' && r.lesson ? r : null;
}
export function setActiveRecording(info) {
  return info ? write('recording', info) : (() => { try { localStorage.removeItem(PREFIX + 'recording'); return true; } catch { return false; } })();
}

// ---- DSL засварлагчийн ноорог ----
export const getDslDraft = () => read('dsl-draft', '') || '';
export const setDslDraft = text => write('dsl-draft', String(text ?? ''));
