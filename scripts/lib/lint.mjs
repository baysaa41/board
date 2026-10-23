// Самбарын байрлалын шалгалт (нэг хичээл) — CLI ба check-all.mjs хоёулаа ашиглана.
// Шалгана: текст хоорондоо давхцах, босоо шугам текстийг дайрах, хүрээнээс гарах,
// доод хэсэгт (y > 840) хэт ойртох, хүснэгтийн нүднээс хэтрэх.
import { planBoard } from '../../src/engine/plan.js';
import { FRAME } from '../../src/engine/view.js';

function bbox(board, step, lesson) {
  const items = planBoard({ ...board, steps: [step] }, lesson).filter(it => it.kind === 'stroke');
  if (!items.length) return null;
  let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
  for (const it of items) for (const [x, y] of it.points) {
    x0 = Math.min(x0, x); y0 = Math.min(y0, y); x1 = Math.max(x1, x); y1 = Math.max(y1, y);
  }
  return { x0, y0, x1, y1 };
}
const hit = (a, b, pad = 1) => a.x0 < b.x1 - pad && b.x0 < a.x1 - pad && a.y0 < b.y1 - pad && b.y0 < a.y1 - pad;

// ---- шугам/хэлбэр ↔ текст: бодит зураасны сегментээр шалгана (bbox-оор биш) ----
// line (график, зураас дарах), ellipse (дугуйлах) нь зориудаар текст дайрдаг тул ОРООГҮЙ
const LINE_KINDS = ['hline', 'arrow'];

/** Цэгүүдийн polyline-ийн сегментүүд */
function segmentsOf(items) {
  const segs = [];
  for (const it of items) {
    if (it.kind !== 'stroke') continue;
    for (let i = 1; i < it.points.length; i++) segs.push([it.points[i - 1], it.points[i]]);
  }
  return segs;
}

/** Сегмент тэгш өнцөгтийн дотор орж/дайрч байна уу (Liang–Barsky) */
export function segHitsRect([[ax, ay], [bx, by]], r) {
  let t0 = 0, t1 = 1;
  const dx = bx - ax, dy = by - ay;
  const clip = (p, q) => {
    if (p === 0) return q >= 0;
    const t = q / p;
    if (p < 0) { if (t > t1) return false; if (t > t0) t0 = t; } else { if (t < t0) return false; if (t < t1) t1 = t; }
    return true;
  };
  return clip(-dx, ax - r.x0) && clip(dx, r.x1 - ax) && clip(-dy, ay - r.y0) && clip(dy, r.y1 - ay);
}

/** Текстийн бодит хэсгийг (захын хоосон зайгүйгээр) авна: ~12% өндрөөс, 4% өргөнөөс багасгана */
const core = t => {
  const mx = (t.x1 - t.x0) * 0.04, my = (t.y1 - t.y0) * 0.12;
  return { x0: t.x0 + mx, x1: t.x1 - mx, y0: t.y0 + my, y1: t.y1 - my };
};

const short = t => (t.length > 28 ? t.slice(0, 26) + '…' : t);

/**
 * @returns {string[]} асуудлын мөрүүд (хоосон бол алдаагүй)
 */
export function lintLesson(lesson) {
  const problems = [];
  for (const board of lesson.boards) {
    const texts = [], rules = [], boxes = [], shapes = [], cells = [];
    for (const step of board.steps) {
      if (step.write !== undefined) {
        const b = bbox(board, { ...step, underline: false, boxed: false }, lesson);
        if (b) texts.push({ t: step.write, ...b });
      } else if (step.lines) {
        const s = step.size || 16, lh = step.lh || s * 2.6;
        step.lines.forEach((t, i) => {
          const b = bbox(board, { write: t, at: [step.at[0], step.at[1] + i * lh], size: s }, lesson);
          if (b) texts.push({ t, ...b });
        });
      } else if (step.header !== undefined) {
        const b = bbox(board, step, lesson);
        if (b) texts.push({ t: '[гарчиг] ' + step.header, ...b });
      } else if (step.grid) {
        // хүснэгтийн нүдэнд текст багтаж байгаа эсэх (өргөн БА өндөр) + сүлжээний шугамууд
        const { at: [gx, gy], cols, rows, cell: [cwd, chd], labels = [], size = 16 } = step.grid;
        labels.forEach((t, k) => {
          if (!t) return;
          const c = k % cols, r = Math.floor(k / cols);
          const approxW = t.length * 0.8 * size; // plan.js grid()-тэй ижил байрлал
          const b = bbox(board, { write: t, at: [gx + c * cwd + (cwd - approxW) / 2, gy + r * chd + chd / 2 + size * 0.55], size }, lesson);
          if (!b) return;
          texts.push({ t, ...b, inGrid: true });
          if (b.x1 - b.x0 > cwd - 8) problems.push(`  самбар ${board.id}: хүснэгтийн нүднээс хэтэрсэн «${short(t)}»`);
          else if (b.y1 - b.y0 > chd - 4) problems.push(`  самбар ${board.id}: хүснэгтийн нүдний өндрөөс хэтэрсэн «${short(t)}»`);
        });
        const lines = planBoard({ ...board, steps: [{ grid: { ...step.grid, labels: [] } }] }, lesson);
        shapes.push({ kind: 'grid', segs: segmentsOf(lines), what: 'хүснэгтийн шугам' });
      } else if (step.frac) {
        const b = bbox(board, step, lesson);
        if (b) texts.push({ t: '[бутархай] ' + step.frac.join(' / '), ...b });
      } else if (step.box) {
        const [x0, y0, x1, y1] = step.box;
        boxes.push({ x0: Math.min(x0, x1), y0: Math.min(y0, y1), x1: Math.max(x0, x1), y1: Math.max(y0, y1) });
      } else if (step.vline) {
        const [x, y0, y1] = step.vline;
        rules.push({ x0: x - 3, x1: x + 3, y0, y1 });
      }
      for (const kind of LINE_KINDS) {
        if (step[kind]) {
          shapes.push({ kind, segs: segmentsOf(planBoard({ ...board, steps: [step] }, lesson)), what: kind });
        }
      }
      // `stroke` (гараар зурсан) нь текст биш — зөвхөн хүрээний шалгалтад орно
      const b = step.pen || step.pause !== undefined ? null : bbox(board, step, lesson);
      if (b && (b.x0 < FRAME.x0 || b.x1 > FRAME.x1 || b.y0 < FRAME.y0 || b.y1 > FRAME.y1)) {
        problems.push(`  самбар ${board.id}: хүрээнээс гарсан ${JSON.stringify(step).slice(0, 80)}`);
      } else if (b && b.y1 > 840 && !step.vline) {
        problems.push(`  самбар ${board.id}: доод хэсэгт ойр (y=${Math.round(b.y1)}) ${JSON.stringify(step).slice(0, 70)}`);
      }
    }
    // текст хүрээний хилийг дайрч байвал (хэсэгчлэн дотор)
    for (const t of texts) for (const bx of boxes) {
      const inside = t.x0 >= bx.x0 + 2 && t.x1 <= bx.x1 - 2 && t.y0 >= bx.y0 + 2 && t.y1 <= bx.y1 - 2;
      if (hit(t, bx, 0) && !inside) problems.push(`  самбар ${board.id}: хүрээний хил дайрсан «${short(t.t)}»`);
    }
    for (let i = 0; i < texts.length; i++) {
      for (let j = i + 1; j < texts.length; j++) {
        // ∫ тэмдэг ба түүний доод/дээд хязгаар (богино текст) — зориуд ойр байрлана
        const lim = (a, b) => a.t === '∫' && b.t.length <= 5;
        if (lim(texts[i], texts[j]) || lim(texts[j], texts[i])) continue;
        if (hit(texts[i], texts[j], 2)) {
          problems.push(`  самбар ${board.id}: давхцал «${short(texts[i].t)}» ↔ «${short(texts[j].t)}»`);
        }
      }
      for (const r of rules) if (hit(texts[i], r, 0)) {
        problems.push(`  самбар ${board.id}: босоо шугам дайрсан «${short(texts[i].t)}» (x=${r.x0 + 3})`);
      }
      // шугам/сум/зууван/хүснэгтийн шугам текстийг бодитоор дайрч байвал (диагональ ч барина)
      const c = core(texts[i]);
      for (const sh of shapes) {
        if (sh.kind === 'vline') continue; // дээрх rules-д шалгагдсан
        if (sh.segs.some(sg => segHitsRect(sg, c))) {
          problems.push(`  самбар ${board.id}: ${sh.what} текст дайрсан «${short(texts[i].t)}»`);
        }
      }
    }
  }
  return problems;
}
