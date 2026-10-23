import { describe, expect, it } from 'vitest';
import { readFileSync } from 'node:fs';
import { planBoard } from './plan.js';
import { buildBoardElements, countPoints, resample, strokeSpeed } from './elements.js';

const lesson = JSON.parse(readFileSync('public/lessons/olympiad-beginner/week01.json', 'utf8'));

describe('resample', () => {
  it('төгсгөлийн цэгүүдээ хадгалж, алхамыг 3px-ээс хэтрүүлэхгүй', () => {
    const pts = [[0, 0], [30, 0], [30, 40]];
    const out = resample(pts);
    expect(out[0]).toEqual([0, 0]);
    expect(out[out.length - 1]).toEqual([30, 40]);
    for (let i = 1; i < out.length; i++) {
      expect(Math.hypot(out[i][0] - out[i - 1][0], out[i][1] - out[i - 1][1])).toBeLessThanOrEqual(3.0001);
    }
  });

  it('нэг цэгтэй оролтод ч унахгүй', () => {
    expect(resample([[5, 5]])).toEqual([[5, 5]]);
  });
});

describe('buildBoardElements', () => {
  const board = lesson.boards[0];

  it('зураас бүрд нэг freedraw элемент үүсгэнэ', () => {
    const strokes = planBoard(board, lesson).filter(i => i.kind === 'stroke');
    const els = buildBoardElements(board, lesson);
    expect(els).toHaveLength(strokes.length);
    for (const el of els) {
      expect(el.type).toBe('freedraw');
      expect(el.points.length).toBeGreaterThanOrEqual(2);
      expect(el.simulatePressure).toBe(false);
      expect(el.pressures).toHaveLength(el.points.length);
    }
  });

  it('детерминист: id, seed, цэгүүд ижил (экспорт/тестэд чухал)', () => {
    const a = buildBoardElements(board, lesson);
    const b = buildBoardElements(board, lesson);
    expect(a.map(e => e.id)).toEqual(b.map(e => e.id));
    expect(a.map(e => e.seed)).toEqual(b.map(e => e.seed));
    expect(countPoints(a)).toBe(countPoints(b));
  });

  it('цэгүүд нь элементийн эхлэлд харьцангуй (Excalidraw гэрээ)', () => {
    for (const el of buildBoardElements(board, lesson)) {
      expect(el.points[0]).toEqual([0, 0]);
      expect(el.width).toBeGreaterThanOrEqual(0);
      expect(el.height).toBeGreaterThanOrEqual(0);
    }
  });
});

describe('strokeSpeed — урт зураасны дээд хугацаа', () => {
  it('богино зураасанд суурь хурд хэвээр', () => {
    expect(strokeSpeed(50, 900, 8)).toBe(900);          // 147px ≈ 0.16 сек
  });

  it('урт зураасанд хурдыг өсгөж, дээд хугацааг барина', () => {
    const pts = 3001;                                    // ≈9000px
    const v = strokeSpeed(pts, 900, 8);
    expect(v).toBeGreaterThan(900);
    expect((pts - 1) * 3 / v).toBeLessThanOrEqual(8.0001);
  });

  it('maxSeconds 0/undefined-д суурь хурд', () => {
    expect(strokeSpeed(9999, 900, 0)).toBe(900);
    expect(strokeSpeed(1, 900)).toBe(900);
  });
});
