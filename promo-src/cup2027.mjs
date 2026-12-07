// MathMinds Cup 2027 танилцуулга — дизайнтай самбарын үүсгэгч.
// Бичвэрийн өргөнийг самбарын хөдөлгүүрээр (planBoard) хэмжиж төвлөрүүлнэ, дүрсийг (цом, медаль, ном, зүрх…) гараар зурсан зураасаар.
// Ажиллуулах: node promo-src/cup2027.mjs  →  promo-src/mathminds-cup-2027.lesson.txt
//            node scripts/dsl-build.mjs promo-src/mathminds-cup-2027.lesson.txt --overwrite
import { execFileSync } from 'node:child_process';
import { writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';
import { planBoard } from '../src/engine/plan.js';

const HERE = dirname(fileURLToPath(import.meta.url));
const QR_URL = 'https://mathminds.club/olympiads'; // шууд холбоос (mmo.mn/cup дамжуулалт ч Xiaomi-д «risky» гэгдсэн)
const PY = '/var/www/mathminds/backend/venv/bin/python';

const C = {
  ink: 'black', red: 'red', blue: 'blue', green: 'green', orange: 'orange', gray: 'gray', purple: 'purple',
  gold: '#e8a400', silver: '#8d99a6', bronze: '#b5651d', teal: '#0c8599',
};

// ---- хэмжилт ----
const cache = new Map();
function measure(text, s) {
  const k = text + '|' + s;
  if (!cache.has(k)) {
    let x0 = Infinity, x1 = -Infinity;
    for (const it of planBoard({ id: 1, steps: [{ write: text, at: [0, 0], size: s }] }, {})) {
      if (it.points) for (const [x] of it.points) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); }
    }
    cache.set(k, { x0, x1, w: x1 - x0 });
  }
  return cache.get(k);
}

// ---- самбар бүтээгч ----
const r1 = v => Math.round(v * 10) / 10;
class Board {
  constructor(title, meta) { this.title = title; this.meta = meta; this.lines = []; this.pen = null; }
  raw(o) { this.lines.push('json: ' + JSON.stringify(o)); return this; }
  setPen(c = 'black', w = 'medium') {
    const k = c + '/' + w;
    if (this.pen !== k) { this.raw({ pen: c, width: w }); this.pen = k; }
  }
  header(t) { this.lines.push('header: ' + t); this.pen = null; return this; }
  pause(ms) { return this.raw({ pause: ms }); }
  // align: 'l' | 'c' | 'r' — x нь зүүн ирмэг / төв / баруун ирмэг
  text(t, x, y, s, c = 'black', w = 'medium', align = 'l', maxW = Infinity) {
    while (s > 14 && measure(t, s).w > maxW) s -= 1;
    const m = measure(t, s);
    const left = align === 'c' ? x - m.w / 2 - m.x0 : align === 'r' ? x - m.w - m.x0 : x;
    this.setPen(c, w);
    this.raw({ write: t, at: [r1(left), y], size: s });
    return { x0: left + m.x0, x1: left + m.x1 };
  }
  box(x0, y0, x1, y1, c = 'black', w = 'medium') { this.setPen(c, w); return this.raw({ box: [x0, y0, x1, y1].map(r1) }); }
  ellipse(cx, cy, rx, ry, c = 'black', w = 'medium') { this.setPen(c, w); return this.raw({ ellipse: [cx, cy, rx, ry].map(r1) }); }
  line(pts, c = 'black', w = 'medium') { this.setPen(c, w); return this.raw({ line: pts.map(p => p.map(r1)) }); }
  arrow(x0, y0, x1, y1, c = 'black', w = 'medium', head = 14) { this.setPen(c, w); return this.raw({ arrow: [x0, y0, x1, y1, head].map(r1) }); }
  image(step) { return this.raw(step); }
  render() {
    const m = this.meta;
    return [`-- ${this.title} | 1`, `subtitle: ${m.subtitle}`, `hold: ${m.hold}`, `audiotext: ${m.audio}`, `notes: ${m.notes}`, ...this.lines].join('\n');
  }
}

// ---- дүрсүүд ----
const arcPts = (cx, cy, rx, ry, a0, a1, n = 24) =>
  Array.from({ length: n + 1 }, (_, i) => {
    const a = (a0 + (a1 - a0) * i / n) * Math.PI / 180;
    return [cx + rx * Math.cos(a), cy + ry * Math.sin(a)];
  });

function heart(b, cx, cy, size, c = 'red', w = 'bold') {
  // cy = зүрхний төв; size ≈ өргөн
  const k = size / 34;
  const pts = Array.from({ length: 41 }, (_, i) => {
    const t = Math.PI * 2 * i / 40;
    return [cx + k * 16 * Math.sin(t) ** 3, cy - k * (13 * Math.cos(t) - 5 * Math.cos(2 * t) - 2 * Math.cos(3 * t) - Math.cos(4 * t)) - k * 1.5];
  });
  b.line(pts, c, w);
}

function trophy(b, cx, y0, k = 1) {
  const g = C.gold;
  b.line([[cx - 85 * k, y0], [cx + 85 * k, y0]], g, 'bold');
  b.line(arcPts(cx, y0, 85 * k, 135 * k, 0, 180, 30), g, 'bold');
  b.line(arcPts(cx - 82 * k, y0 + 45 * k, 38 * k, 42 * k, 80, 280, 18), g, 'bold');
  b.line(arcPts(cx + 82 * k, y0 + 45 * k, 38 * k, 42 * k, 260, 100, 18), g, 'bold');
  b.line([[cx - 14 * k, y0 + 132 * k], [cx - 16 * k, y0 + 178 * k]], g, 'bold');
  b.line([[cx + 14 * k, y0 + 132 * k], [cx + 16 * k, y0 + 178 * k]], g, 'bold');
  b.box(cx - 58 * k, y0 + 178 * k, cx + 58 * k, y0 + 204 * k, g, 'bold');
  b.box(cx - 80 * k, y0 + 204 * k, cx + 80 * k, y0 + 232 * k, g, 'bold');
  b.text('1', cx, y0 + 85 * k, 56 * k, C.red, 'bold', 'c');
  // гялбаа
  for (const [dx, dy, r] of [[-125, -30, 16], [128, -18, 13], [118, 105, 10]]) {
    const x = cx + dx * k, y = y0 + dy * k, q = r * k;
    b.line([[x - q, y], [x + q, y]], C.orange, 'medium');
    b.line([[x, y - q], [x, y + q]], C.orange, 'medium');
  }
}

function medal(b, cx, cy, c, label, r = 46) {
  b.line([[cx - 30, cy - r - 58], [cx - 10, cy - r + 4]], C.blue, 'bold');
  b.line([[cx + 30, cy - r - 58], [cx + 10, cy - r + 4]], C.red, 'bold');
  b.ellipse(cx, cy, r, r, c, 'bold');
  b.ellipse(cx, cy, r - 12, r - 12, c, 'thin');
  b.text(label, cx, cy + 15, 38, c, 'bold', 'c');
}

function book(b, x, y, w, h, c) {
  b.box(x, y, x + w, y + h, c, 'bold');
  b.line([[x + 12, y + 2], [x + 12, y + h - 2]], c, 'medium');
  b.line([[x + 24, y + h * 0.3], [x + w - 10, y + h * 0.3]], c, 'thin');
  b.line([[x + 24, y + h * 0.45], [x + w - 14, y + h * 0.45]], c, 'thin');
}

function person(b, cx, cy, c) {
  b.ellipse(cx, cy - 22, 13, 13, c, 'bold');
  b.line(arcPts(cx, cy + 22, 24, 22, 180, 360, 14), c, 'bold');
}

function clock(b, cx, cy, r, c) {
  b.ellipse(cx, cy, r, r, c, 'bold');
  b.line([[cx, cy], [cx, cy - r * 0.62]], c, 'bold');
  b.line([[cx, cy], [cx + r * 0.45, cy + r * 0.2]], c, 'bold');
}

function stairs(b, x, y, c) {
  // y = доод ирмэг
  b.line([[x, y], [x + 34, y], [x + 34, y - 28], [x + 68, y - 28], [x + 68, y - 56], [x + 102, y - 56], [x + 102, y - 84]], c, 'bold');
  b.arrow(x + 4, y - 40, x + 70, y - 96, C.red, 'medium', 12);
}

function qrStep(x, y, size) {
  const out = execFileSync(PY, [join(HERE, 'qr_steps.py'), QR_URL, String(x), String(y), String(size)], { encoding: 'utf8' });
  return JSON.parse(out.trim().split('\n').pop());
}

// ================= САМБАРУУД =================
const boards = [];
const L = 340, R = 1780, MID = (L + R) / 2;

// 1. Нүүр
{
  const b = new Board('MathMinds Cup 2027', {
    subtitle: 'MathMinds Cup 2027 — 10, 11, 12-р ангийн сурагчдад зориулсан онлайн математикийн тэмцээн. Бүртгэл нээгдлээ.',
    hold: 6000,
    audio: 'Мат Майндс Кап хоёр мянга хорин долоо. Арав, арван нэг, арван хоёрдугаар ангийн сурагчдад зориулсан онлайн математикийн тэмцээн. Раунд бүрд ижил түвшний нэг санамсаргүй оролцогчтой өрсөлдөнө. Гурав хожигдвол хасагдана, хасагдсан ч бэлтгэлээ үргэлжлүүлнэ. Хамгийн том ялалт бол тогтмол бэлтгэл юм. Бүртгэл нээгдлээ!',
    notes: 'Эхлэл (20 сек). MathMinds Cup 2027 — 10, 11, 12-р анги. Раунд бүрд ижил түвшний нэг санамсаргүй оролцогч; гурав хожигдвол хасагдана (Triple Elimination); хасагдсан ч бэлтгэлээ үргэлжлүүлнэ. Гол мессеж: хамгийн том ялалт бол тогтмол бэлтгэл юм.',
  });
  b.text('10 · 11 · 12-р анги', L + 4, 170, 28, C.blue, 'bold');
  const t = b.text('MathMinds Cup', L, 290, 66, C.red, 'bold');
  const t2 = b.text('2027', t.x1 + 30, 290, 66, C.orange, 'bold');
  b.line([[L + 4, 318], [(L + t2.x1) / 2, 326], [t2.x1, 314]], C.orange, 'bold');
  b.text('Онлайн математикийн тэмцээн', L + 4, 390, 34, C.ink, 'medium');
  trophy(b, 1630, 215, 0.95);
  // бүртгэлийн тууз
  const rb = b.text('Бүртгэл нээгдлээ!', L + 30, 484, 38, C.red, 'bold');
  b.box(L, 424, rb.x1 + 30, 508, C.red, 'bold');
  b.pause(400);
  // гурван онцлог
  const fy = [610, 700, 790];
  person(b, L + 26, fy[0] - 14, C.blue); person(b, L + 72, fy[0] - 14, C.purple);
  b.text('Раунд бүрд ижил түвшний санамсаргүй өрсөлдөгч', L + 130, fy[0], 30, C.ink, 'medium');
  heart(b, L + 18, fy[1] - 16, 26); heart(b, L + 52, fy[1] - 16, 26); heart(b, L + 86, fy[1] - 16, 26);
  b.text('Гурав хожигдвол хасагдана', L + 130, fy[1], 30, C.ink, 'medium');
  b.arrow(L + 30, fy[2] + 4, L + 80, fy[2] - 44, C.green, 'bold', 14);
  b.text('Хасагдсан ч бэлтгэлээ үргэлжлүүлнэ', L + 130, fy[2], 30, C.ink, 'medium');
  b.pause(300);
  const s = b.text('Хамгийн том ялалт бол тогтмол бэлтгэл юм', MID, 900, 34, C.green, 'bold', 'c');
  b.line([[s.x0, 922], [MID, 928], [s.x1, 918]], C.green, 'medium');
  boards.push(b);
}

// 2. Хугацаа
{
  const b = new Board('Хугацаа', {
    subtitle: 'Бүртгэл 2027.01.06 хүртэл. Бэлтгэлийн үе 2026.11.24-нөөс, үндсэн шат 2027.01.07-ноос, финал 05.09, шагнал гардуулах 05.16.',
    hold: 6500,
    audio: 'Бүртгэл хоёр мянга хорин долоон оны нэгдүгээр сарын зургааны өдөр хүртэл. Бэлтгэлийн долоон дасгалын тойрог арван нэгдүгээр сарын хорин дөрвөнөөс эхэлнэ. Үндсэн шат нэгдүгээр сарын долооноос, финал тавдугаар сарын есөнд, танхимд болно. Шагнал гардуулах ёслол тавдугаар сарын арван зургаанд.',
    notes: 'Хуанли (20 сек). Бүртгэл: 2027.01.06 хүртэл. Бэлтгэлийн үе: 7 дасгалын тойрог, Б1 (түвшин тогтоох) 11.24, Б2–Б7 12.01–01.05; нэгдсэн жагсаалт, сайтын урамшуулал. Үндсэн шат 2027.01.07-ноос. Финал 05.09 (20 хүртэлх сурагч, хөндлөнгийн хяналттай танхимд, 90 мин). Шагнал гардуулах 05.16.',
  });
  b.header('Хугацаа');
  const rb = b.text('Бүртгэл:  2027.01.06 хүртэл', MID, 268, 40, C.red, 'bold', 'c');
  b.box(rb.x0 - 36, 206, rb.x1 + 36, 296, C.red, 'bold');
  b.pause(300);
  const Y = 540;
  b.line([[L - 20, Y], [MID, Y + 3], [R + 20, Y - 1]], C.ink, 'bold');
  b.line([[R + 2, Y - 14], [R + 22, Y - 1], [R + 2, Y + 13]], C.ink, 'bold');
  const nodes = [
    { x: 445, c: C.green, date: '2026.11.24', title: 'Бэлтгэлийн үе', d: ['7 дасгалын тойрог', 'нэгдсэн жагсаалт', 'сайтын урамшуулал'] },
    { x: 830, c: C.blue, date: '2027.01.07', title: 'Үндсэн шат', d: ['тойрог бүрд', 'шинэ өрсөлдөгч', '3 зүрх'] },
    { x: 1215, c: C.red, date: '2027.05.09', title: 'Финал', d: ['20 хүртэлх сурагч', 'танхимд', '90 минут'] },
    { x: 1600, c: C.orange, date: '2027.05.16', title: 'Шагнал', d: ['гардуулах ёслол'] },
  ];
  for (const n of nodes) {
    b.ellipse(n.x, Y, 18, 18, n.c, 'bold');
    b.ellipse(n.x, Y, 7, 7, n.c, 'bold');
    b.text(n.date, n.x, Y - 50, 28, n.c, 'bold', 'c', 340);
    b.text(n.title, n.x, Y + 84, 32, n.c, 'bold', 'c', 360);
    n.d.forEach((t, i) => b.text(t, n.x, Y + 144 + i * 48, 24, C.ink, 'medium', 'c', 350));
    b.pause(250);
  }
  boards.push(b);
}

// 3. Формат
{
  const b = new Board('Формат', {
    subtitle: 'Ижил түвшний өрсөлдөгчийг санамсаргүй сонголтоор онооно. 7 хоног бүр 10 бодлого, 30–60 минут. Раунд ахих тусам бодлого хүндэрнэ. Гурав хожигдвол хасагдана.',
    hold: 7000,
    audio: 'Ижил түвшний өрсөлдөгчийг санамсаргүй сонголтоор онооно. Долоо хоног бүр арван бодлого, гучаас жаран минут. Раунд ахих тусам бодлого хүндэрнэ. Бодолтын өдөр өглөөний найман цагаас оройн арван цагийн хооронд хүссэн үедээ эхэлнэ. Хүн бүр гурван эрхтэй: гурав хожигдвол хасагдана. Хасагдсан ч хөгжлийн лигт үргэлжлүүлэн оролцоно.',
    notes: 'Формат (25 сек). Хослол: анги дотроо ижил хожилтой, ойролцоо түвшний өрсөлдөгчийг санамсаргүй сонголтоор онооно; нэр нь тойрог дуустал нууц. 7 хоног бүр 10 бодлого, 30–60 мин; раунд ахих тусам хүндэрнэ. Бодолтын өдөр 08:00–22:00, цаг нээгдсэн мөчөөс. 3 зүрх (Life): гурав хожигдвол хасагдана; хасагдвал Хөгжлийн лиг (нэмэлт төлбөргүй).',
  });
  b.header('Хэрхэн өрсөлдөх вэ?');
  const rows = [
    { icon: (x, y) => { person(b, x + 26, y + 6, C.blue); person(b, x + 76, y + 6, C.purple); }, c: C.blue, t: 'Ижил түвшний өрсөлдөгч', s: 'санамсаргүй сонголтоор онооно' },
    { icon: (x, y) => b.text('10', x + 52, y + 22, 54, C.purple, 'bold', 'c'), c: C.purple, t: '7 хоног бүр 10 бодлого', s: '30–60 минут' },
    { icon: (x, y) => stairs(b, x, y + 40, C.orange), c: C.orange, t: 'Раунд ахих тусам', s: 'бодлого хүндэрнэ' },
    { icon: (x, y) => clock(b, x + 50, y, 36, C.teal), c: C.teal, t: 'Бодолтын өдөр 08:00–22:00', s: 'хүссэн үедээ эхэлнэ' },
  ];
  const cw = 700, ch = 150, gx = 40, gy = 26, top = 205;
  rows.forEach((cd, i) => {
    const x = L + (i % 2) * (cw + gx), y = top + Math.floor(i / 2) * (ch + gy);
    b.box(x, y, x + cw, y + ch, C.gray, 'thin');
    cd.icon(x + 28, y + ch / 2);
    b.text(cd.t, x + 150, y + 66, 30, cd.c, 'bold', 'l', cw - 165);
    b.text(cd.s, x + 150, y + 120, 26, C.ink, 'medium', 'l', cw - 165);
    b.pause(250);
  });
  // гурван зүрх — улаан хүрээнд
  const hy = 640;
  b.box(L, hy - 70, R, hy + 70, C.red, 'bold');
  for (let i = 0; i < 3; i++) heart(b, L + 80 + i * 80, hy, 56);
  b.text('Гурав хожигдвол хасагдана', L + 330, hy + 22, 46, C.red, 'bold', 'l', R - L - 360);
  b.pause(300);
  b.arrow(L + 40, 760, L + 110, 835, C.green, 'bold', 14);
  b.text('Хасагдсан ч Хөгжлийн лигт үргэлжлүүлнэ (төлбөргүй)', L + 140, 850, 30, C.green, 'bold', 'l', R - L - 140);
  boards.push(b);
}

// 4. Мөнгөн шагнал
{
  const b = new Board('Мөнгөн шагнал', {
    subtitle: 'Мөнгөн шагналын сан — хураамжийн орлогын 30%: 100 оролцогчтой үед ангилал бүрд 1,500,000₮, 1-р байр 455,000₮; оролцогч ихсэх тусам нэмэгдэнэ.',
    hold: 7000,
    audio: 'Мөнгөн шагналын сан нь хураамжийн орлогын гучин хувь бөгөөд ангилал бүрд тусдаа. Зуун оролцогчтой үед ангилал бүрд нэг сая таван зуун мянган төгрөг, үүнээс нэгдүгээр байр дөрвөн зуун тавин таван мянган төгрөг авна. Оролцогчдын тоо ихсэх тусам шагналын хэмжээ нэмэгдэнэ.',
    notes: 'Мөнгөн шагнал (20 сек). Сан = хураамжийн 30%, ангилал бүрд тусдаа (хүснэгт нийтэд ил); 15,000₮ × оролцогч → 100 оролцогчтой үед 1.5 сая ₮ (k=10: 1-р байр 30.1% → 455,000₮ бөөрөнхийлөлтийн үлдэгдэлтэй), оролцогч ихсэх тусам өснө.',
  });
  b.header('Мөнгөн шагнал');
  // 1-р байрны карт
  b.box(L, 215, 1030, 600, C.orange, 'bold');
  trophy(b, 430, 262, 0.42);
  b.text('1-р байр', 540, 335, 44, C.orange, 'bold');
  b.text('455,000₮', 685, 480, 80, C.red, 'bold', 'c');
  b.text('100 оролцогчтой үед', 685, 560, 28, C.gray, 'medium', 'c');
  b.pause(400);
  // сан
  const rx = 1090, rw = R - rx;
  b.text('Шагналын сан', rx, 270, 34, C.ink, 'bold', 'l', rw);
  b.text('= хураамжийн 30%', rx, 330, 34, C.red, 'bold', 'l', rw);
  b.text('ангилал бүрд тусдаа', rx, 386, 26, C.gray, 'medium', 'l', rw);
  b.text('100 оролцогч → 1,500,000₮', rx, 480, 30, C.ink, 'bold', 'l', rw);
  b.pause(300);
  // өсөлтийн график
  const base = 870, bx = L + 40, bw = 110, gap = 60;
  const hs = [50, 90, 135, 185];
  const labels = ['100', '150', '200', '300'];
  b.line([[bx - 30, base], [bx + 4 * (bw + gap) - 20, base]], C.ink, 'medium');
  hs.forEach((h, i) => {
    const x = bx + i * (bw + gap);
    b.box(x, base - h, x + bw, base, C.green, 'bold');
    b.text(labels[i], x + bw / 2, base + 40, 24, C.gray, 'medium', 'c');
  });
  b.arrow(bx + 10, base - 85, bx + 3 * (bw + gap) + bw - 10, base - 225, C.red, 'bold', 18);
  const gx2 = bx + 4 * (bw + gap) + 40;
  b.text('Оролцогч ихсэх тусам', gx2, 760, 32, C.blue, 'bold', 'l', R - gx2);
  b.text('шагнал нэмэгдэнэ', gx2, 820, 32, C.blue, 'bold', 'l', R - gx2);
  boards.push(b);
}

// 5. Медаль ба өргөмжлөл
{
  const b = new Board('Медаль', {
    subtitle: 'Ангилал бүрд 1 алт, 2 мөнгө, 3 хүрэл медаль. Финалд шалгарсан сурагч бүрд батламж, бүх оролцогчдод гэрчилгээ. Шавь нь шагнал авсан багш давхар шагналтай. Хамгийн олон сурагч финалд шалгарсан сургуульд цом.',
    hold: 6500,
    audio: 'Ангилал бүрд нэг алт, хоёр мөнгө, гурван хүрэл медаль. Финалд шалгарсан сурагч бүр батламж, бүх оролцогч гэрчилгээ авна. Шавь нь шагнал авсан багш давхар шагналтай. Хамгийн олон сурагч финалд шалгарсан сургуульд цом олгоно. Бэлтгэлийн тойрог бүрийн шилдэг арван хувь сайтын урамшуулал авна.',
    notes: 'Медаль ба өргөмжлөл (20 сек). Ангилал бүрд 1 алт, 2 мөнгө, 3 хүрэл; финалд шалгарсан сурагч бүрд батламж; бүх оролцогчдод гэрчилгээ. Шавь нь шагнал авсан багш давхар шагналтай; хамгийн олон сурагч финалд шалгарсан сургуульд цом. Бэлтгэлийн тойрогт шилдэг 10% нь сайтын урамшуулал.',
  });
  b.header('Медаль ба өргөмжлөл');
  b.text('Ангилал бүрд', MID, 240, 32, C.orange, 'bold', 'c');
  const my = 400;
  const ms = [
    { x: 560, c: C.gold, n: '1', t: 'алт', k: '× 1' },
    { x: 1060, c: C.silver, n: '2', t: 'мөнгө', k: '× 2' },
    { x: 1560, c: C.bronze, n: '3', t: 'хүрэл', k: '× 3' },
  ];
  for (const m of ms) {
    medal(b, m.x, my, m.c, m.n, 58);
    b.text(`${m.t} ${m.k}`, m.x, my + 118, 34, m.c, 'bold', 'c');
    b.pause(200);
  }
  b.line([[L + 40, 568], [R - 40, 570]], C.gray, 'thin');
  const items = [
    { c: C.blue, t: 'Финалд шалгарсан сурагч бүрд батламж' },
    { c: C.blue, t: 'Бүх оролцогчдод гэрчилгээ' },
    { c: C.purple, t: 'Шавь нь шагнал авсан багш давхар шагналтай' },
    { c: C.orange, t: 'Хамгийн олон сурагч финалд шалгарсан сургуульд цом' },
    { c: C.green, t: 'Бэлтгэлийн тойрог бүрийн шилдэг 10% → сайтын урамшуулал' },
  ];
  items.forEach((it, i) => {
    const y = 652 + i * 60;
    b.text('✓', L + 40, y, 30, it.c, 'bold');
    b.text(it.t, L + 95, y, 30, C.ink, 'medium', 'l', R - L - 95);
  });
  boards.push(b);
}

// 6. Цахим ном ба PREMIUM
{
  const b = new Board('Цахим ном', {
    subtitle: 'Ялалт бүрд цахим ном: 1 ялалт — Зугаатай математик, 3 ялалт — ЭЕШ ном 1, 5 ялалт ба финалист — бүх ном + Ерөнхий ЭЕШ ном. Финалын 1–20-р байрт PREMIUM эрх.',
    hold: 7000,
    audio: 'Ялалт бүрд цахим ном авна. Нэг ялалтад Зугаатай математик, гурван ялалтад элсэлтийн ерөнхий шалгалтын бэлтгэл ном нэг нэмэгдэнэ. Таван ялалт авсан болон финалд шалгарсан сурагч бүх цахим ном, Ерөнхий элсэлтийн ерөнхий шалгалтын ном авна. Финалын нэгээс зургаадугаар байр арван хоёр сарын, долоогоос арван хоёрдугаар байр гурван сарын, арван гурваас хорьдугаар байр нэг сарын премиум эрх авна.',
    notes: 'Цахим ном ба эрх (20 сек). Дүрмийн 9.1: ялалтын тоогоор зөвхөн цахим ном (0 ялалт — байхгүй; 1 — Зугаатай математик; 3 — + ЭЕШ бэлтгэл ном 1; 5 — бүх ном + Ерөнхий ЭЕШ ном; финалист — бүх ном + Ерөнхий ЭЕШ ном). Ном автоматаар «Миний ном»-д орно. PREMIUM: 1–6-р байр 12 сар, 7–12 3 сар, 13–20 1 сар.',
  });
  b.header('Ялалт бүрд цахим ном');
  const cols = [
    { x: 560, n: '1 ялалт', t: ['Зугаатай математик'], c: C.green, books: 1 },
    { x: 1060, n: '3 ялалт', t: ['+ ЭЕШ бэлтгэл ном 1'], c: C.blue, books: 2 },
    { x: 1560, n: '5 ялалт', t: ['Бүх ном +', 'Ерөнхий ЭЕШ ном', '(финалист ч мөн)'], c: C.purple, books: 3 },
  ];
  cols.forEach((s, i) => {
    const bw = 54, w = s.books * 66 - 12;
    for (let k = 0; k < s.books; k++) book(b, s.x - w / 2 + k * 66, 215, bw, 95, s.c);
    b.text(s.n, s.x, 375, 36, s.c, 'bold', 'c');
    s.t.forEach((t, k) => b.text(t, s.x, 425 + k * 46, k === 2 ? 22 : 26, k === 2 ? C.gray : C.ink, 'medium', 'c', 440));
    if (i < 2) b.arrow(s.x + 165, 265, s.x + 315, 265, C.gray, 'bold', 14);
    b.pause(250);
  });
  b.line([[L + 40, 560], [R - 40, 562]], C.gray, 'thin');
  // PREMIUM
  b.text('PREMIUM эрх', L, 690, 38, C.orange, 'bold');
  b.text('финалын байраар', L, 750, 26, C.gray, 'medium');
  const pr = [['1–6-р байр', '12 сар'], ['7–12-р байр', '3 сар'], ['13–20-р байр', '1 сар']];
  pr.forEach(([a, m], i) => {
    const x = 760 + i * 345;
    b.box(x, 610, x + 315, 840, C.orange, 'bold');
    b.text(m, x + 157, 725, 54, C.red, 'bold', 'c');
    b.text(a, x + 157, 800, 26, C.ink, 'medium', 'c');
  });
  boards.push(b);
}

// 7. Бүртгэл
{
  const b = new Board('Бүртгэл', {
    subtitle: 'Түрүүлж бүртгүүлээд түрүүлж бэлдээрэй! Хураамж 50,000₮, эцсийн хугацаа 2027.01.06. Бүртгүүлэх: mathminds.club/olympiads',
    hold: 7500,
    audio: 'Түрүүлж бүртгүүлээд түрүүлж бэлдээрэй! Оролцогчийн хураамж тавин мянган төгрөг. Бүртгэл хоёр мянга хорин долоон оны нэгдүгээр сарын зургаанд хаагдана. Дэлгэц дээрх кью ар кодыг уншуулж, эсвэл мат майндс цэг клаб, олимпиадс хаягаар бүртгүүлээрэй.',
    notes: 'Төгсгөл (20 сек). Хураамж 50,000₮; нэг сурагч нэг ангилалд. Бүртгэл 2027.01.06 хүртэл. QR → mathminds.club/olympiads. Зохион байгуулагч Интеграл-Онлайн ХХК.',
  });
  b.header('Бүртгэл');
  b.text('Түрүүлж бүртгүүлээд', L, 262, 54, C.green, 'bold', 'l', 1060);
  b.text('түрүүлж бэлдээрэй!', L, 354, 54, C.green, 'bold', 'l', 1060);
  b.pause(300);
  const info = [['Хураамж', '50,000₮'], ['Эцсийн хугацаа', '2027.01.06']];
  info.forEach(([k, v], i) => {
    const x = L + i * 450;
    b.box(x, 420, x + 410, 585, C.gray, 'medium');
    b.text(k, x + 205, 466, 26, C.gray, 'medium', 'c');
    b.text(v, x + 205, 552, 44, C.red, 'bold', 'c', 370);
  });
  b.text('Нэг сурагч — нэг ангилал', L, 650, 28, C.ink, 'medium');
  b.pause(300);
  const u = b.text('mathminds.club/olympiads', L, 770, 50, C.blue, 'bold', 'l', 1060);
  b.line([[u.x0, 796], [(u.x0 + u.x1) / 2, 802], [u.x1, 792]], C.blue, 'bold');
  b.text('Зохион байгуулагч: Интеграл-Онлайн ХХК', L, 880, 22, C.gray, 'medium');
  // QR — баруун талд, бичиг доор нь
  const qx = 1470, qy = 230, qs = 290;
  b.box(qx - 16, qy - 16, qx + qs + 16, qy + qs + 16, C.blue, 'bold');
  b.image(qrStep(qx, qy, qs));
  b.text('QR уншуулж', qx + qs / 2, qy + qs + 72, 30, C.blue, 'bold', 'c');
  b.text('бүртгүүлээрэй', qx + qs / 2, qy + qs + 130, 30, C.blue, 'bold', 'c');
  boards.push(b);
}

const head = `// Сурталчилгааны самбар — MathMinds Cup 2027 танилцуулга (бүртгэл, хугацаа, формат, шагнал)
// ҮҮСГЭСЭН ФАЙЛ — гараар бүү зас: node promo-src/cup2027.mjs
// Эх сурвалж: Olympiad #2 (mathminds-cup-2027) тайлбар + ~/projects/contest/README.md
title: Сурталчилгаа · Cup · MathMinds Cup 2027 танилцуулга
course: promo
week: 1
date: 2026.11.19
autoplay: yes
pace: 2600 12
`;
writeFileSync(join(HERE, 'mathminds-cup-2027.lesson.txt'), head + '\n' + boards.map(b => b.render()).join('\n\n') + '\n');
console.log('ok', boards.length, 'самбар');
