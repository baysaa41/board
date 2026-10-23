// Фонтод (font.js) байхгүй тэмдэгтийг «гараар зурах» нөөц арга.
// Тэмдэгтийг жижиг canvas дээр системийн фонтоор зурж, Zhang–Suen аргаар нимгэн араг яс
// (skeleton) болгоод, пикселийн мөрүүдийг зураас болгон задалж font.js-ийн нэгж рүү хувиргана.
// Зөвхөн браузерт ажиллана (Node-д canvas байхгүй).

const SIZE = 96;          // canvas-ын хэмжээ
const FONT_PX = 64;       // тэмдэгтийн фонтын хэмжээ
const BASE = 74;          // суурь шугамын y
const UNIT = FONT_PX * 0.47; // font.js-ийн 1 нэгж (x-height) ≈ пиксел

function thin(img, w, h) {
  // Zhang–Suen thinning; img: Uint8Array(0/1)
  const at = (x, y) => (x < 0 || y < 0 || x >= w || y >= h ? 0 : img[y * w + x]);
  let changed = true;
  while (changed) {
    changed = false;
    for (const pass of [0, 1]) {
      const del = [];
      for (let y = 0; y < h; y++) {
        for (let x = 0; x < w; x++) {
          if (!img[y * w + x]) continue;
          const p = [at(x, y - 1), at(x + 1, y - 1), at(x + 1, y), at(x + 1, y + 1),
            at(x, y + 1), at(x - 1, y + 1), at(x - 1, y), at(x - 1, y - 1)];
          const b = p.reduce((s, v) => s + v, 0);
          if (b < 2 || b > 6) continue;
          let a = 0;
          for (let i = 0; i < 8; i++) if (!p[i] && p[(i + 1) % 8]) a++;
          if (a !== 1) continue;
          if (pass === 0 ? (p[0] * p[2] * p[4] || p[2] * p[4] * p[6]) : (p[0] * p[2] * p[6] || p[0] * p[4] * p[6])) continue;
          del.push(y * w + x);
        }
      }
      if (del.length) changed = true;
      for (const i of del) img[i] = 0;
    }
  }
  return img;
}

const ORTHO = [[1, 0], [-1, 0], [0, 1], [0, -1]];
const DIAG = [[1, 1], [-1, -1], [1, -1], [-1, 1]];

function trace(img, w, h) {
  const on = (x, y) => x >= 0 && y >= 0 && x < w && y < h && img[y * w + x] === 1;
  // диагональ хөршийг зөвхөн хоёр талын ортогональ пиксел хоосон үед тооцно —
  // эс тэгвээс араг ясны «шат» уулзвар мэт харагдаж зураас тасарна
  const nb = (x, y) => [
    ...ORTHO.filter(([dx, dy]) => on(x + dx, y + dy)),
    ...DIAG.filter(([dx, dy]) => on(x + dx, y + dy) && !on(x + dx, y) && !on(x, y + dy)),
  ].map(([dx, dy]) => [x + dx, y + dy]);
  const id = (x, y) => y * w + x;
  const ek = (a, b) => (a < b ? `${a}|${b}` : `${b}|${a}`);
  const used = new Set();
  const paths = [];
  const walk = (sx, sy) => {
    const path = [[sx, sy]];
    let [cx, cy] = [sx, sy];
    for (;;) {
      const next = nb(cx, cy).find(([x, y]) => !used.has(ek(id(cx, cy), id(x, y))));
      if (!next) break;
      used.add(ek(id(cx, cy), id(next[0], next[1])));
      [cx, cy] = next;
      path.push(next);
      if (nb(cx, cy).length > 2) break; // уулзвар
    }
    if (path.length >= 2) paths.push(path);
  };
  const pixels = [];
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (on(x, y)) pixels.push([x, y]);
  const free = p => nb(...p).some(([x, y]) => !used.has(ek(id(p[0], p[1]), id(x, y))));
  for (const pred of [p => nb(...p).length === 1, p => nb(...p).length > 2, () => true]) {
    for (const p of pixels) if (pred(p)) while (free(p)) walk(p[0], p[1]);
  }
  return merge(paths);
}

// уулзвар дээр тасарсан хэсгүүдийг үзүүрээр нь үргэлжлүүлэн нийлүүлнэ (чиглэл нь ойролцоо бол)
function merge(paths) {
  const key = p => `${p[0]},${p[1]}`;
  const dir = (a, b) => Math.atan2(b[1] - a[1], b[0] - a[0]);
  let merged = true;
  while (merged) {
    merged = false;
    outer: for (let i = 0; i < paths.length; i++) {
      for (let j = 0; j < paths.length; j++) {
        if (i === j) continue;
        const a = paths[i], b = paths[j];
        if (key(a[a.length - 1]) !== key(b[0])) continue;
        const k = Math.min(4, a.length - 1, b.length - 1);
        const turn = Math.abs(((dir(a[a.length - 1 - k], a[a.length - 1]) - dir(b[0], b[k]) + 3 * Math.PI) % (2 * Math.PI)) - Math.PI);
        if (turn > 1.1) continue; // огцом эргэлт — тусдаа зураас хэвээр
        paths[i] = [...a, ...b.slice(1)];
        paths.splice(j, 1);
        merged = true;
        break outer;
      }
    }
    // урвуу чиглэлтэй хэсгийг эргүүлж дахин оролдоно
    if (!merged) {
      for (let i = 0; i < paths.length && !merged; i++) {
        for (let j = i + 1; j < paths.length && !merged; j++) {
          const a = paths[i], b = paths[j];
          if (key(a[a.length - 1]) === key(b[b.length - 1]) || key(a[0]) === key(b[0])) {
            const rb = [...b].reverse();
            const cand = key(a[a.length - 1]) === key(rb[0]) ? [a, rb] : [[...a].reverse(), b];
            const [x, y] = cand;
            const k = Math.min(4, x.length - 1, y.length - 1);
            const turn = Math.abs(((dir(x[x.length - 1 - k], x[x.length - 1]) - dir(y[0], y[k]) + 3 * Math.PI) % (2 * Math.PI)) - Math.PI);
            if (turn <= 1.1) { paths[i] = [...x, ...y.slice(1)]; paths.splice(j, 1); merged = true; }
          }
        }
      }
    }
  }
  const len = p => p.slice(1).reduce((s, q, i) => s + Math.hypot(q[0] - p[i][0], q[1] - p[i][1]), 0);
  const kept = paths.filter(p => len(p) >= 3);
  return kept.length ? kept : paths;
}

function simplify(pts, eps = 0.8) {
  // Ramer–Douglas–Peucker
  if (pts.length < 3) return pts;
  const [a, b] = [pts[0], pts[pts.length - 1]];
  if (Math.hypot(b[0] - a[0], b[1] - a[1]) < 1.5) {
    // битүү хүрээ: хамгийн алс цэгээр хоёр хувааж тус тусад нь хялбарчилна
    let far = 1, fd = -1;
    pts.forEach((p, i) => { const d = Math.hypot(p[0] - a[0], p[1] - a[1]); if (d > fd) { fd = d; far = i; } });
    if (far <= 0 || far >= pts.length - 1) return pts;
    return [...simplify(pts.slice(0, far + 1), eps).slice(0, -1), ...simplify(pts.slice(far), eps)];
  }
  const dx = b[0] - a[0], dy = b[1] - a[1], len = Math.hypot(dx, dy) || 1;
  let best = -1, bi = 0;
  for (let i = 1; i < pts.length - 1; i++) {
    const d = Math.abs(dy * pts[i][0] - dx * pts[i][1] + b[0] * a[1] - b[1] * a[0]) / len;
    if (d > best) { best = d; bi = i; }
  }
  if (best <= eps) return [a, b];
  return [...simplify(pts.slice(0, bi + 1), eps).slice(0, -1), ...simplify(pts.slice(bi), eps)];
}

let ctx = null;

/** Тэмдэгтийн glyph-ийг [өргөн, зураасууд] хэлбэрээр буцаана, эсвэл null. */
export function drawGlyphByHand(ch) {
  if (typeof document === 'undefined') return null;
  try {
    return draw(ch);
  } catch (e) {
    // jsdom/headless орчинд canvas API байхгүй (getContext → null) — зүгээр null буцаана
    console.warn('[board] fallback glyph failed', ch, e?.message || e);
    return null;
  }
}

function draw(ch) {
  if (!ctx) {
    const c = document.createElement('canvas');
    c.width = SIZE; c.height = SIZE;
    ctx = c.getContext('2d', { willReadFrequently: true });
  }
  if (!ctx) return null;
  ctx.clearRect(0, 0, SIZE, SIZE);
  ctx.font = `${FONT_PX}px "Noto Sans", "DejaVu Sans", "Segoe UI Symbol", sans-serif`;
  ctx.textBaseline = 'alphabetic';
  ctx.fillStyle = '#000';
  const left = 12;
  ctx.fillText(ch, left, BASE);
  const advance = ctx.measureText(ch).width;
  const { data } = ctx.getImageData(0, 0, SIZE, SIZE);
  const img = new Uint8Array(SIZE * SIZE);
  let any = false;
  for (let i = 0; i < img.length; i++) if (data[i * 4 + 3] > 110) { img[i] = 1; any = true; }
  if (!any) return null;
  const strokes = trace(thin(img, SIZE, SIZE), SIZE, SIZE)
    .map(p => simplify(p))
    .filter(p => p.length >= 2)
    .map(p => p.map(([x, y]) => [(x - left) / UNIT, (BASE - y) / UNIT]));
  if (!strokes.length) return null;
  return [Math.max(0.3, advance / UNIT), strokes];
}
