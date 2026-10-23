// Хичээл/хэсэг/самбарын төлөвийг URL query-д хадгална (deep link, back/forward).
// Цэвэр функцууд — тестэд шууд ашиглана.

/** @returns {{course: string|null, lesson: string|null, part: number|null, board: number|null, watch: boolean}} */
export function readState(search = typeof location !== 'undefined' ? location.search : '') {
  const q = new URLSearchParams(search || '');
  const lesson = q.get('lesson') || null;
  const course = q.get('course') || (lesson ? lesson.split('/')[0] : null);
  const num = key => {
    const v = Number(q.get(key));
    return Number.isFinite(v) && v > 0 ? v : null;
  };
  return { course, lesson, part: num('part'), board: num('board'), watch: q.get('watch') === '1' };
}

/** {course, lesson, part, board} → '?course=…&lesson=…&part=1&board=3' */
export function buildSearch(state) {
  const q = new URLSearchParams();
  if (state.course) q.set('course', state.course);
  if (state.lesson) q.set('lesson', state.lesson);
  if (state.part) q.set('part', String(state.part));
  if (state.board) q.set('board', String(state.board));
  if (state.watch) q.set('watch', '1');
  const s = q.toString();
  return s ? `?${s}` : '';
}

/**
 * Одоогийн URL-д нэгтгэнэ. `null` утга нь тухайн параметрийг арилгана.
 * @param {object} patch
 * @param {boolean} replace pushState эсэх (үргэлж pushState биш)
 */
export function writeState(patch, { replace = true } = {}) {
  const next = { ...readState(), ...patch };
  for (const k of Object.keys(patch)) if (patch[k] === null || patch[k] === undefined) delete next[k];
  const url = new URL(location.href);
  url.search = buildSearch(next);
  if (replace) history.replaceState(null, '', url);
  else history.pushState(null, '', url);
  return next;
}

/** «olympiad-beginner/week01» → «olympiad-beginner» */
export const courseOf = path => (path || '').split('/')[0];
