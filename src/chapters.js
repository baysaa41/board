// Бичлэгийн бүлэг/цагийн тэмдэглэгээ (цэвэр функц — тестэд).
// marks = [{ t: секунд (float, pause-ыг хассан), label: 'Самбар 1 — Нээлт' }, ...]

const pad = (n, w = 2) => String(Math.floor(n)).padStart(w, '0');

/** 00:01:23.500 (VTT) */
export function vttTime(seconds) {
  const s = Math.max(0, seconds || 0);
  const ms = Math.round((s - Math.floor(s)) * 1000);
  const total = Math.floor(s);
  return `${pad(total / 3600)}:${pad((total % 3600) / 60)}:${pad(total % 60)}.${pad(ms, 3)}`;
}

/** 1:23 (хүний уншихад) */
export function shortTime(seconds) {
  const total = Math.max(0, Math.floor(seconds || 0));
  return `${Math.floor(total / 60)}:${pad(total % 60)}`;
}

const sorted = marks => [...(marks || [])].filter(m => m && typeof m.t === 'number').sort((a, b) => a.t - b.t);

/**
 * WebVTT — видеоны хажууд тавьбал YouTube/плеер бүлэг (chapter) болгож харуулна.
 * Сүүлийн бүлгийн төгсгөлийг 5 секундээр дуусгана.
 */
export function toVtt(marks) {
  const list = sorted(marks);
  if (!list.length) return '';
  const cues = list.map((m, i) => {
    const end = i + 1 < list.length ? list[i + 1].t : m.t + 5;
    return `${i + 1}\n${vttTime(m.t)} --> ${vttTime(end)}\n${(m.label || `Бүлэг ${i + 1}`).trim()}\n`;
  });
  return `WEBVTT\n\n${cues.join('\n')}`;
}

/** Энгийн бүлгийн жагсаалт (тайлбарт хуулах) */
export function toChapterList(marks) {
  return sorted(marks).map(m => `${shortTime(m.t)}  ${(m.label || '').trim()}`).join('\n');
}

/** «mathminds-c…-part1-2026-10-03-14-20.vtt» */
export function chaptersFilename(videoBaseName, ext) {
  return `${videoBaseName}-chapters.${ext}`;
}
