// Самбарын алхмуудыг (lesson JSON) зураасны жагсаалт болгон хувиргана.
// Санамсаргүй «гар чичрэлт»-ийг seed-тэй үүсгэдэг тул нэг самбар үргэлж яг адилхан
// харагдана — хөдөлгөөнтэй бичихэд ч, агшин зуур харуулахад ч.
import { GLYPHS, arc } from './font.js';
import { drawGlyphByHand } from './fallback.js';

export const COLORS = {
  black: '#1e1e1e', red: '#e03131', green: '#2f9e44', blue: '#1971c2',
  orange: '#f08c00', purple: '#9c36b5', gray: '#868e96',
};
export const WIDTHS = { thin: 0.7, medium: 1, bold: 1.7 };

function rng(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/**
 * @returns {{kind: 'stroke', points: number[][], color: string, width: number}
 *          | {kind: 'pause', ms: number}}[]
 */
export function planBoard(board, lesson = {}) {
  const random = rng(board.id * 7919 + 17);
  const rnd = a => (random() * 2 - 1) * a;
  const items = [];
  const pen = { color: COLORS.black, width: WIDTHS.medium };
  // Огноо: хичээлийн эхний самбарт НЭГ удаа бичнэ; дараагийн самбаруудад арилгалгүй (бичилтгүйгээр, шууд) харагдана.
  // Зөвхөн `sticky` тэмдэг тавина — random/pen хөндөхгүй, геометр өөрчлөгдөхгүй.
  const firstId = lesson.boards?.[0]?.id;
  const laterBoard = firstId !== undefined && board.id !== firstId;
  const markSticky = from => {
    if (!laterBoard) return;
    for (const it of items.slice(from)) if (it.kind === 'stroke') it.sticky = true;
  };

  const stroke = pts => {
    if (pts && pts.length >= 2) items.push({ kind: 'stroke', points: pts, color: pen.color, width: pen.width });
  };
  // items[from..]-ийн зураасуудын хүрээ
  function bboxFrom(from) {
    let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
    for (const it of items.slice(from)) if (it.kind === 'stroke') for (const [px, py] of it.points) {
      x0 = Math.min(x0, px); y0 = Math.min(y0, py); x1 = Math.max(x1, px); y1 = Math.max(y1, py);
    }
    return { x0, y0, x1, y1 };
  }
  // текстийг бичээд хүрээг нь буцаана; measureOnly бол зураасыг буцааж устгана
  function writeMeasured(text, x, y, s, measureOnly = false) {
    const from = items.length;
    write(text, x, y, s);
    const b = bboxFrom(from);
    if (measureOnly) items.length = from;
    return b;
  }
  const setPen = (color = 'black', width = 'medium') => {
    pen.color = COLORS[color] || color;
    pen.width = WIDTHS[width] ?? width;
  };

  const RADICAND = /[0-9A-Za-zА-Яа-яЁёӨөҮү.²³⁰¹⁴⁵⁶⁷⁸⁹ⁿ]/;
  // √-ийн дараах язгуур доорх хэсэг: «(...)» бол хаалтгүй дотор тал, эс бөгөөс үсэг/цифрийн цуваа
  function radicand(chars, i) {
    if (chars[i] === '(') {
      let depth = 0;
      for (let j = i; j < chars.length; j++) {
        if (chars[j] === '(') depth++;
        else if (chars[j] === ')' && --depth === 0) return [chars.slice(i + 1, j).join(''), j + 1];
      }
    }
    let j = i;
    while (j < chars.length && RADICAND.test(chars[j])) j++;
    return [chars.slice(i, j).join(''), j];
  }

  // нэг мөр бичээд төгсгөлийн x-ийг буцаана; (x, y) = суурь шугамын эхлэл
  function write(text, x, y, s, slant = 0.12, gap = 0.2) {
    let cx = x;
    const chars = [...text];
    for (let i = 0; i < chars.length; i++) {
      const ch = chars[i];
      // фонтод байхгүй бол системийн фонтоос араг ясыг нь гаргаж «гараар» зурна
      const g = GLYPHS[ch] || (GLYPHS[ch] = drawGlyphByHand(ch));
      if (!g) { console.warn('[board] missing glyph', JSON.stringify(ch)); cx += 0.6 * s; continue; }
      const [w, strokes] = g;
      const bob = rnd(0.04) * s, sc = 1 + rnd(0.04);
      for (const st of strokes) {
        const dx = rnd(0.03) * s, dy = rnd(0.03) * s;
        stroke(st.map(([gx, gy]) => [
          cx + (gx * sc + gy * slant) * s + dx + rnd(0.012) * s,
          y - gy * sc * s + bob + dy + rnd(0.012) * s,
        ]));
      }
      if (ch === '√') {
        // язгуурын дээд зураасыг доорх илэрхийллийн төгсгөл хүртэл гараар татна
        const [inner, next] = radicand(chars, i + 1);
        // доторх язгуурын зураастай давхцахгүйн тулд гадна язгуурыг өндөрсгөнө
        const top = inner.includes('√') ? 2.3 : 1.9;
        let x0 = cx + (0.8 + 1.9 * slant) * s;
        if (top > 1.9) {
          const xt = x0 + (0.12 + (top - 1.9) * slant) * s;
          stroke([[x0, y - 1.9 * s + bob], [xt, y - top * s + bob]]);
          x0 = xt;
        }
        const end = write(inner, cx + (w + 0.22) * s, y, s, slant, gap);
        const x1 = end - gap * s + (0.15 + top * slant) * s;
        stroke([[x0, y - top * s + bob], [(x0 + x1) / 2, y - top * s + rnd(0.02) * s], [x1, y - top * s + rnd(0.03) * s]]);
        cx = end + 0.15 * s;
        i = next - 1;
        continue;
      }
      cx += (w + gap) * s;
    }
    return cx;
  }
  const underline = (x0, x1, y) => stroke([[x0, y], [(x0 + x1) / 2, y + 3], [x1, y - 1]]);
  const vline = (x, y0, y1) => stroke([[x, y0], [x + 2, (y0 + y1) / 2], [x - 1, y1]]);
  const hline = (x0, x1, y) => stroke([[x0, y], [(x0 + x1) / 2, y + 2], [x1, y - 1]]);
  function box(x0, y0, x1, y1) {
    const j = 3;
    stroke([[x0 + rnd(j), y0 + rnd(j)], [x1 + 4 + rnd(j), y0 + rnd(j)]]);
    stroke([[x1 + rnd(j), y0 - 3], [x1 + rnd(j), y1 + 4]]);
    stroke([[x1 + 3, y1 + rnd(j)], [x0 - 2, y1 + rnd(j)]]);
    stroke([[x0 + rnd(j), y1 + 3], [x0 + rnd(j), y0 - 4]]);
  }
  const ellipse = (cx, cy, rx, ry, a0 = 100, a1 = 470) =>
    stroke(arc(cx, cy, rx, ry, a0, a1, 40).map(([px, py]) => [px + rnd(1), py + rnd(1)]));
  function arrow(x0, y0, x1, y1, head = 14) {
    const mx = (x0 + x1) / 2 + (y1 - y0) * 0.08, my = (y0 + y1) / 2 - (x1 - x0) * 0.08;
    const curve = [];
    for (let t = 0; t <= 1.0001; t += 0.05) {
      curve.push([(1 - t) ** 2 * x0 + 2 * (1 - t) * t * mx + t * t * x1, (1 - t) ** 2 * y0 + 2 * (1 - t) * t * my + t * t * y1]);
    }
    stroke(curve);
    const a = Math.atan2(y1 - my, x1 - mx);
    stroke([[x1 - head * Math.cos(a - 0.45), y1 - head * Math.sin(a - 0.45)], [x1, y1], [x1 - head * Math.cos(a + 0.45), y1 - head * Math.sin(a + 0.45)]]);
  }
  const dot = (x, y, r = 4) => ellipse(x, y, r, r);
  function rabbit(cx, cy, r) {
    ellipse(cx, cy, r, r * 0.9);
    stroke(arc(cx - r * 0.35, cy - r * 1.55, r * 0.22, r * 0.7, 0, 360, 24));
    stroke(arc(cx + r * 0.35, cy - r * 1.55, r * 0.22, r * 0.7, 0, 360, 24));
    stroke([[cx - r * 0.35, cy - r * 0.15], [cx - r * 0.33, cy - r * 0.12], [cx - r * 0.31, cy - r * 0.15]]);
    stroke([[cx + r * 0.3, cy - r * 0.15], [cx + r * 0.32, cy - r * 0.12], [cx + r * 0.34, cy - r * 0.15]]);
    stroke([[cx - r * 0.2, cy + r * 0.3], [cx, cy + r * 0.42], [cx + r * 0.2, cy + r * 0.3]]);
  }
  function grid({ at: [x0, y0], cols, rows, cell: [cw, ch], labels = [], size = 16 }) {
    box(x0, y0, x0 + cols * cw, y0 + rows * ch);
    for (let i = 1; i < cols; i++) vline(x0 + i * cw, y0, y0 + rows * ch);
    for (let j = 1; j < rows; j++) stroke([[x0, y0 + j * ch], [x0 + cols * cw, y0 + j * ch + 2]]);
    labels.forEach((t, k) => {
      const c = k % cols, r = Math.floor(k / cols);
      const approxW = t.length * 0.8 * size;
      write(t, x0 + c * cw + (cw - approxW) / 2, y0 + r * ch + ch / 2 + size * 0.55, size);
    });
  }

  // `time` (мс) — алхмын зураас(ууд)-ын «үүр»: зураас эхэлснээс дараагийн зураас эхлэх хүртэлх хугацаа.
  // Зөвхөн `slot` талбар нэмнэ (random/pen хөндөхгүй) → `time`-гүй хичээлийн гаралт өөрчлөгдөхгүй.
  // `cue` (сек) — алхмын эхний зураас самбарын дууны аль мөчид эхлэхийг заана (мөн л зөвхөн талбар нэмнэ).
  // `sticky: true` — алхмыг бичилгүй, самбарын эхнээс шууд харуулна (жишээ бодлогын өгүүлбэр).
  let tFrom = 0, tSlot = 0, tCue = null, tSticky = false;
  const applySlot = () => {
    if (tSticky) for (const it of items.slice(tFrom)) if (it.kind === 'stroke') it.sticky = true;
    if (tCue !== null) {
      const first = items.slice(tFrom).find(it => it.kind !== 'pause');
      if (first) first.cue = tCue;
    }
    if (!(tSlot > 0)) return;
    const ss = items.slice(tFrom).filter(it => it.kind === 'stroke');
    for (const it of ss) it.slot = tSlot / ss.length;
  };
  for (const step of board.steps) {
    applySlot();
    tFrom = items.length;
    tSlot = Number(step.time) > 0 ? Number(step.time) : 0;
    tCue = Number.isFinite(step.cue) ? step.cue : null;
    tSticky = step.sticky === true;
    if (step.pen !== undefined) { setPen(step.pen, step.width); continue; }
    if (step.pause !== undefined) { items.push({ kind: 'pause', ms: step.pause }); continue; }
    if (step.header !== undefined) {
      setPen('black');
      const dateFrom = items.length;
      write(lesson.date || '', 1560, 120, 16);
      markSticky(dateFrom);
      setPen(step.color || 'orange', 'bold');
      const x1 = write(step.header, 360, 135, 24);
      underline(360, x1, 162);
      items.push({ kind: 'pause', ms: 700 });
      continue;
    }
    if (step.write !== undefined) {
      const [x, y] = step.at;
      const s = step.size || 16;
      const from = items.length;
      const x1 = write(step.write, x, y, s);
      if (lesson.date && step.write === lesson.date) markSticky(from);
      if (step.underline) underline(x, x1, y + s * 1.1);
      if (step.boxed) {
        // хүрээг бичсэн зураасны бодит хэмжээгээр (язгуур, зэрэг, доод үсэг багтана)
        const b = bboxFrom(from), pad = Math.max(12, s * 0.65);
        box(b.x0 - pad, b.y0 - pad, b.x1 + pad, b.y1 + pad);
      }
      continue;
    }
    if (step.frac !== undefined) {
      // бутархай: хүртвэр/хуваарийг хэмжиж, зураасыг хамгийн урттай нь тааруулна
      const [num, den] = step.frac;
      const [cx, ybar] = step.at;
      const s = step.size || 18, gap = s * 0.35;
      const mn = writeMeasured(num, 0, 0, s, true), md = writeMeasured(den, 0, 0, s, true);
      const wn = mn.x1 - mn.x0, wd = md.x1 - md.x0;
      writeMeasured(num, cx - wn / 2 - mn.x0, ybar - gap - mn.y1, s);
      const half = Math.max(wn, wd) / 2 + s * 0.3;
      hline(cx - half, cx + half, ybar);
      writeMeasured(den, cx - wd / 2 - md.x0, ybar + gap - md.y0, s);
      continue;
    }
    if (step.lines !== undefined) {
      const [x, y] = step.at;
      const s = step.size || 16, lh = step.lh || s * 2.6;
      step.lines.forEach((t, i) => write(t, x, y + i * lh, s));
      continue;
    }
    if (step.box) { box(...step.box); continue; }
    if (step.ellipse) { ellipse(...step.ellipse); continue; }
    if (step.arrow) { arrow(...step.arrow); continue; }
    if (step.rabbit) { rabbit(...step.rabbit); continue; }
    if (step.vline) { vline(...step.vline); continue; }
    if (step.hline) { hline(...step.hline); continue; }
    if (step.line) { stroke(step.line); continue; }
    if (step.stroke) {
      // Гараар зурсан зураас (capture горим). Анхаар: pen төлөвийг өөрчлөхгүй,
      // random()/rnd() дуудахгүй — эс бөгөөс бүх хичээлийн детерминизм алдагдана.
      const s = step.stroke;
      if (s && Array.isArray(s.points) && s.points.length >= 2) {
        items.push({
          kind: 'stroke',
          points: s.points,
          color: COLORS[s.color] || s.color || pen.color,
          width: WIDTHS[s.width] ?? s.width ?? pen.width,
        });
      }
      continue;
    }
    if (step.image) {
      // Зураг (жишээ нь QR): гар чичрэлтгүй, хөдөлгөөнгүй шууд гарч ирнэ. random/pen хөндөхгүй.
      const im = step.image;
      items.push({ kind: 'image', src: im.src, x: im.at[0], y: im.at[1], w: im.w, h: im.h });
      continue;
    }
    if (step.dot) { dot(...step.dot); continue; }
    if (step.dots) { step.dots.forEach(p => dot(...p)); continue; }
    if (step.grid) { grid(step.grid); continue; }
    console.warn('[board] unknown step', step);
  }
  applySlot();
  return items;
}

/** Самбарын бүх текстэд хэрэглэгдсэн тэмдэгтүүд (фонт шалгахад). */
export function boardText(board) {
  return board.steps.flatMap(s => [s.write, s.header, ...(s.lines || []), ...(s.frac || []), ...((s.grid?.labels) || [])]).filter(Boolean).join('');
}
