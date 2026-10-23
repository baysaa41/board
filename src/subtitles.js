// «Тайлбар яриа» (board.notes) → WebVTT субтитр (цэвэр функц — тестэд).
// Самбар бүрийн бичлэгийн хугацаа [эхлэх, дуусах] дотор өгүүлбэрүүдийг тэдний үсгийн
// тоогоор жигнэж хуваарилна (бодит яриаг таньдаггүй тул ойролцоо; багш засаж болно).
import { vttTime } from './chapters.js';

/** Тэмдэглэлийг өгүүлбэрүүдэд хуваана (. ! ? … ба шинэ мөрөөр). */
export function splitSentences(text) {
  return String(text || '')
    .replace(/\s+/g, ' ')
    .split(/(?<=[.!?…])\s+/)
    .map(s => s.trim())
    .filter(Boolean);
}

/** Урт өгүүлбэрийг 84 тэмдэгтийн мөрөнд (хоёр мөр хүртэл) задална. */
export function wrapCue(text, max = 42) {
  const words = text.split(' ');
  const lines = [];
  let cur = '';
  for (const w of words) {
    if (cur && (cur + ' ' + w).length > max) { lines.push(cur); cur = w; } else cur = cur ? `${cur} ${w}` : w;
  }
  if (cur) lines.push(cur);
  return lines.join('\n');
}

/**
 * @param segments [{ start, end, notes }] секундээр (pause-ыг хассан бичлэгийн цаг)
 * @returns {{start:number,end:number,text:string}[]}
 */
export function buildCues(segments, { maxCueChars = 84 } = {}) {
  const cues = [];
  for (const seg of segments) {
    const span = seg.end - seg.start;
    if (!(span > 0)) continue;
    let sentences = splitSentences(seg.notes);
    // хэт урт өгүүлбэрийг таслана
    sentences = sentences.flatMap(s => {
      if (s.length <= maxCueChars) return [s];
      const parts = [];
      let cur = '';
      for (const w of s.split(' ')) {
        if (cur && (cur + ' ' + w).length > maxCueChars) { parts.push(cur); cur = w; } else cur = cur ? `${cur} ${w}` : w;
      }
      if (cur) parts.push(cur);
      return parts;
    });
    const total = sentences.reduce((n, s) => n + s.length, 0);
    if (!total) continue;
    let t = seg.start;
    for (const s of sentences) {
      const d = (span * s.length) / total;
      cues.push({ start: t, end: t + d, text: s });
      t += d;
    }
  }
  return cues;
}

export function cuesToVtt(cues) {
  if (!cues.length) return '';
  const body = cues.map((c, i) => `${i + 1}\n${vttTime(c.start)} --> ${vttTime(c.end)}\n${wrapCue(c.text)}\n`);
  return `WEBVTT\n\n${body.join('\n')}`;
}

/**
 * Бичлэгийн бүлгүүд (chapters: [{t, label, boardId}]) ба нийт хугацаанаас сегмент гаргана.
 * Самбарын notes-ыг boardsById-аас авна.
 */
export function segmentsFromChapters(chapters, totalSeconds, boardsById) {
  const sorted = [...chapters].filter(c => c.boardId !== undefined).sort((a, b) => a.t - b.t);
  return sorted.map((c, i) => ({
    start: c.t,
    end: i + 1 < sorted.length ? sorted[i + 1].t : Math.max(totalSeconds, c.t + 1),
    notes: boardsById.get(c.boardId)?.notes || '',
  }));
}

export const subtitlesFilename = (videoBaseName) => `${videoBaseName}-subtitles.vtt`;
