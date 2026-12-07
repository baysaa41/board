// lesson JSON → Excalidraw freedraw элемент болгох ЦЭВЭР функцууд.
// (React/Excalidraw-гүй тул Node-ийн скрипт ба тестүүд шууд импортолж чадна.)
import { generateNKeysBetween } from 'fractional-indexing';
import { planBoard } from './plan.js';

let uid = 0;

// Зургийн файлууд: fileId → dataURL (Excalidraw-д api.addFiles()-аар бүртгэнэ)
const IMAGE_FILES = new Map();
function hashStr(s) {
  let h = 2166136261 >>> 0;
  for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; }
  return h.toString(36);
}
const mimeOf = src => (src.match(/^data:([^;]+);/) || [])[1] || 'image/png';

/** Зураг гарч ирэх fade-in хугацаа (мс, 1× хурдад) */
export const IMAGE_FADE_MS = 800;

/** plan-ий `image` item → Excalidraw image элемент (файлыг IMAGE_FILES-д бүртгэнэ). */
export function imageElement(it, seed, index, id = null) {
  const fileId = `f${hashStr(it.src)}${it.src.length.toString(36)}`;
  if (!IMAGE_FILES.has(fileId)) IMAGE_FILES.set(fileId, it.src);
  return {
    id: id ?? newId(), type: 'image', x: it.x, y: it.y, width: it.w, height: it.h, angle: 0,
    strokeColor: 'transparent', backgroundColor: 'transparent', fillStyle: 'solid', strokeWidth: 1,
    strokeStyle: 'solid', roughness: 0, opacity: 100, groupIds: [], frameId: null, roundness: null,
    seed, version: 1, versionNonce: seed + 1, index, isDeleted: false, boundElements: null,
    updated: Date.now(), link: null, locked: false,
    status: 'saved', fileId, scale: [1, 1], crop: null,
  };
}

/** Элементүүдэд хэрэгтэй зургийн файлууд (Excalidraw BinaryFiles). `skip` — аль хэдийн нэмсэн id-ууд. */
export function filesFor(elements, skip = null) {
  const out = {};
  for (const el of elements) {
    if (el.type !== 'image' || (skip && skip.has(el.fileId))) continue;
    const dataURL = IMAGE_FILES.get(el.fileId);
    if (dataURL) out[el.fileId] = { id: el.fileId, dataURL, mimeType: mimeOf(dataURL), created: 0 };
  }
  return out;
}

/** plan item-ийг элемент болгох (зураас эсвэл зураг). */
export const isDrawable = it => it.kind === 'stroke' || it.kind === 'image';
const newId = () => `hw-${Date.now().toString(36)}-${(uid++).toString(36)}`;

/**
 * Нэг зураасыг Excalidraw freedraw элемент болгоно.
 * @param points scene координат дахь цэгүүд
 * @param id тогтвортой id (экспорт/тестэд); өгөхгүй бол цаг дээр суурилсан id
 */
export function freedraw(points, color, width, seed, index, version = 1, id = null) {
  const [x0, y0] = points[0];
  const rel = points.map(([x, y]) => [x - x0, y - y0]);
  const xs = rel.map(p => p[0]), ys = rel.map(p => p[1]);
  return {
    id: id ?? newId(),
    type: 'freedraw',
    x: x0,
    y: y0,
    width: Math.max(...xs) - Math.min(...xs),
    height: Math.max(...ys) - Math.min(...ys),
    angle: 0,
    strokeColor: color,
    backgroundColor: 'transparent',
    fillStyle: 'solid',
    strokeWidth: width,
    strokeStyle: 'solid',
    roughness: 1,
    opacity: 100,
    groupIds: [],
    frameId: null,
    roundness: null,
    seed,
    version,
    versionNonce: seed + version,
    index,
    isDeleted: false,
    boundElements: null,
    updated: Date.now(),
    link: null,
    locked: false,
    points: rel,
    // тогтмол даралт: simulatePressure нь удаан/нягт цэгийг хэт бүдүүн болгодог
    pressures: rel.map(() => PRESSURE),
    simulatePressure: false,
    lastCommittedPoint: null,
  };
}

// Excalidraw: radius = strokeWidth·4.25·sin(π/2·(0.5 − 0.6·(0.5 − pressure))); 0.05 ≈ 3px (medium)
export const PRESSURE = 0.05;

const seg = (a, b) => Math.hypot(b[0] - a[0], b[1] - a[1]);

/** Зураасны цэгүүдийг тогтмол алхамтай болгоно (жигд хурдтай зурахын тулд). */
export function resample(pts, step = 3) {
  const out = [pts[0]];
  for (let i = 1; i < pts.length; i++) {
    const n = Math.max(1, Math.ceil(seg(pts[i - 1], pts[i]) / step));
    for (let k = 1; k <= n; k++) {
      out.push([pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * k / n, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * k / n]);
    }
  }
  return out;
}

/** Excalidraw-ийн z-order индексүүд (fractional indexing). */
export const keysFor = n => generateNKeysBetween(null, null, Math.max(1, n));

/**
 * Самбарын бүх зураасыг элемент болгож хөрвүүлнэ. Детерминист: ижил самбар →
 * ижил seed/id/дараалал (тест, SVG/PDF экспорт, «шууд харуулах» горимд).
 */
export function buildBoardElements(board, lesson) {
  const strokes = planBoard(board, lesson).filter(isDrawable);
  const keys = keysFor(strokes.length);
  let seed = board.id * 1000;
  return strokes.map((it, k) => (it.kind === 'image'
    ? imageElement(it, ++seed, keys[k], `b${board.id}-${k}`)
    : freedraw(resample(it.points), it.color, it.width, ++seed, keys[k], 1, `b${board.id}-${k}`)));
}

/**
 * Зураасны хурд (px/сек): суурь хурд, гэхдээ хэт урт зураас `maxSeconds`-ээс
 * удаан үргэлжлэхгүй байхаар доод хязгаар тавина (resample алхам = 3px).
 */
export function strokeSpeed(pointCount, baseSpeed, maxSeconds = 8) {
  const lenPx = Math.max(0, pointCount - 1) * 3;
  if (!(maxSeconds > 0)) return baseSpeed;
  return Math.max(baseSpeed, lenPx / maxSeconds);
}

/** `time` үүртэй зураасны зурах хугацаа (мс): үүрийн 60%, ихдээ 600мс */
export const slotDraw = slot => Math.min(slot * 0.6, 600);
/** Зурсны дараах хүлээлт (мс) — gap-ийн оронд */
export const slotWait = slot => slot - slotDraw(slot);
/** Зураасыг slotDraw(slot) мс-д зурах хурд (px/сек; resample алхам = 3px) */
export const slotSpeed = (pointCount, slot) => (Math.max(1, pointCount - 1) * 3) / (slotDraw(slot) / 1000);

/** Элементүүдийн нийт цэгийн тоо (тест/диагностик). */
export const countPoints = els => els.reduce((n, el) => n + el.points.length, 0);
