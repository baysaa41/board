import { describe, expect, it } from 'vitest';
import { readFileSync } from 'node:fs';
import { planBoard, boardText } from './plan.js';

const load = path => JSON.parse(readFileSync(`public/lessons/${path}.json`, 'utf8'));
// Курс бүрээс нэг жишээ (бүх 102-ыг уншиж удаашруулахгүй)
const SAMPLES = [
  'olympiad-beginner/week01',
  'math-grade6/week01',
  'math-analysis-1b/week01',
  'philosophy/week01',
].map(load);

describe('planBoard — гэрээ', () => {
  it('зөвхөн stroke | pause item буцаана', () => {
    // Олон мянган цэгтэй тул expect()-ийг цэг бүрд биш, нэгтгэн шалгана
    const bad = [];
    let strokes = 0;
    for (const lesson of SAMPLES) {
      for (const board of lesson.boards) {
        for (const item of planBoard(board, lesson)) {
          if (item.kind === 'ignore') continue;
          if (item.kind === 'pause') {
            if (!(item.ms > 0)) bad.push(`pause ms=${item.ms}`);
            continue;
          }
          if (item.kind !== 'stroke') { bad.push(`unknown kind ${item.kind}`); continue; }
          strokes++;
          if (item.points.length < 2) bad.push('points < 2');
          if (typeof item.color !== 'string') bad.push('color');
          if (!Number.isFinite(item.width)) bad.push('width');
          for (const p of item.points) {
            if (p.length !== 2 || !Number.isFinite(p[0]) || !Number.isFinite(p[1])) { bad.push(`point ${p}`); break; }
          }
          if (bad.length > 5) break;
        }
      }
    }
    expect({ bad: bad.slice(0, 5), strokes: strokes > 0 }).toEqual({ bad: [], strokes: true });
  });

  it('детерминист: ижил самбар → яг ижил зураас', () => {
    for (const lesson of SAMPLES) {
      for (const board of lesson.boards) {
        expect(planBoard(board, lesson)).toEqual(planBoard(board, lesson));
      }
    }
  });

  it('самбар бүр дор хаяж нэг зураастай', () => {
    for (const lesson of SAMPLES) {
      for (const board of lesson.boards) {
        expect(planBoard(board, lesson).filter(i => i.kind === 'stroke').length).toBeGreaterThan(0);
      }
    }
  });

  it('мэдэгдэхгүй алхам нь алгасагдана (унахгүй)', () => {
    const board = { id: 99, steps: [{ write: 'а', at: [360, 300], size: 16 }, { uldegdel: true }] };
    const items = planBoard(board, {});
    expect(items.filter(i => i.kind === 'stroke').length).toBeGreaterThan(0);
  });
});

describe('stroke алхам (гараар зурсан)', () => {
  const raw = { stroke: { points: [[400, 300], [420, 310], [440, 305]], color: 'red', width: 'bold' } };

  it('нэг stroke item үүсгэж, өнгө/зузааныг хүндэтгэнэ', () => {
    const items = planBoard({ id: 1, steps: [raw] }, {}).filter(i => i.kind === 'stroke');
    expect(items).toHaveLength(1);
    expect(items[0].points).toEqual(raw.stroke.points);
    expect(items[0].color).toBe('#e03131');
    expect(items[0].width).toBe(1.7);
  });

  it('pen төлөвийг өөрчлөхгүй (дараагийн текст хэвээр)', () => {
    const a = planBoard({ id: 2, steps: [{ pen: 'blue' }, { write: 'аб', at: [360, 300] }] }, {});
    const b = planBoard({ id: 2, steps: [{ pen: 'blue' }, raw, { write: 'аб', at: [360, 300] }] }, {});
    const injected = b.filter(i => i.kind === 'stroke' && i.points.length === 3 && i.points[0][0] === 400);
    const rest = b.filter(i => !injected.includes(i));
    expect(rest).toEqual(a);
  });

  it('гэмтсэн stroke нь юу ч үүсгэхгүй (унахгүй)', () => {
    expect(planBoard({ id: 3, steps: [{ stroke: { points: [[1, 1]] } }] }, {})).toEqual([]);
    expect(planBoard({ id: 3, steps: [{ stroke: {} }] }, {})).toEqual([]);
  });

  it('random() дуудалт нэмэхгүй: бусад зураас яг ижил хэвээр', () => {
    const a = planBoard({ id: 4, steps: [{ write: 'аб', at: [360, 300] }, { write: 'вг', at: [360, 400] }] }, {});
    const b = planBoard({ id: 4, steps: [{ write: 'аб', at: [360, 300] }, raw, { write: 'вг', at: [360, 400] }] }, {});
    expect(b.filter(i => i.points !== raw.stroke.points && !(i.points.length === 3 && i.points[0][0] === 400))).toEqual(a);
  });
});

describe('boardText', () => {
  it('write / lines / grid labels-ийг цуглуулна', () => {
    const board = {
      id: 1,
      steps: [
        { write: 'абв', at: [360, 300] },
        { lines: ['где', 'ёж'], at: [360, 400] },
        { grid: { at: [360, 500], cols: 2, rows: 1, cell: [80, 60], labels: ['1', '2'] } },
      ],
    };
    expect(boardText(board)).toBe('абвгдеёж12');
  });
});
