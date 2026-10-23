// Багшийн гараар зурсан Excalidraw элементийг lesson JSON-ийн алхам болгоно (цэвэр функц).
// `timeline` нь зураас бүрийн цаг (мс): [{ id, t }] — завсраас `pause` алхам гаргана.
import { boardWorldPoint } from './engine/view.js';

/**
 * Excalidraw-ийн freedraw элемент → {points, color, width} (scene координат).
 * Зузааныг ТООГООР (Excalidraw-ийн нэгжээр) хадгална — ингэснээр дахин тоглуулахад
 * багшийн зурсан зузаан яг хэвээр гарна (plan.js тоон зузааныг шууд хүлээж авдаг).
 */
export function elementToStroke(el) {
  const pts = (el.points || []).map(p => boardWorldPoint(el, p));
  const width = Number(el.strokeWidth ?? 2);
  return { points: pts, color: el.strokeColor || '#1e1e1e', width: Number.isFinite(width) && width > 0 ? width : 2 };
}

/**
 * Зурсан элементүүдийг алхмууд болгоно.
 * @param elements api.getSceneElements() — freedraw элементүүд
 * @param opts.timeline [{id, t}] (мс) — pause тооцоход; байхгүй бол дараалал хэвээр
 * @returns {object[]} steps
 */
export function sceneToSteps(elements, { timeline = null, minPause = 250, maxPause = 3000 } = {}) {
  const times = new Map((timeline || []).map(e => [e.id, e.t]));
  const ordered = [...(elements || [])].filter(el => el?.type === 'freedraw' && !el.isDeleted);
  if (times.size) ordered.sort((a, b) => (times.get(a.id) ?? 0) - (times.get(b.id) ?? 0));

  const steps = [];
  let pen = null;
  let prevT = null;
  for (const el of ordered) {
    const t = times.get(el.id);
    if (t !== undefined && prevT !== null) {
      const gap = Math.min(maxPause, Math.max(0, Math.round(t - prevT)));
      if (gap >= minPause) steps.push({ pause: gap });
    }
    if (t !== undefined) prevT = t;

    const stroke = elementToStroke(el);
    if (!stroke.points.length) continue;
    const tag = `${stroke.color}|${stroke.width}`;
    if (tag !== pen) {
      steps.push({ pen: stroke.color, width: stroke.width });
      pen = tag;
    }
    steps.push({ stroke: { points: stroke.points, color: stroke.color, width: stroke.width } });
  }
  return steps;
}

/**
 * Бүрэн lesson JSON үүсгэнэ (schema v1).
 * @param opts {title, week, course, program, date, steps, parts, notes}
 */
export function makeLesson({ title, week = 1, course = '', program = null, date = null, steps = [], parts = null, notes = '' }) {
  const board = {
    id: 1,
    title: title || 'Самбар 1',
    minutes: 10,
    ...(notes ? { notes } : {}),
    steps,
  };
  const today = date || new Date().toISOString().slice(0, 10).replace(/-/g, '.');
  return {
    version: 1,
    title: `${course || 'Хичээл'} · ${week}-р долоо хоног · ${title || 'Шинэ хичээл'}`,
    ...(program ? { program } : {}),
    week,
    date: today,
    parts: parts || [{ id: 1, title: '1-р хэсэг', boards: [1] }],
    boards: [board],
  };
}
