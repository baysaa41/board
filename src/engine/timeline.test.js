import { describe, expect, it } from 'vitest';
import { TimelineRenderer } from './timeline.js';
import { buildBoardElements } from './elements.js';

const board = { id: 3, steps: [{ write: 'аб', at: [400, 300] }, { pause: 500 }, { box: [380, 250, 600, 340] }] };

describe('TimelineRenderer', () => {
  const tr = new TimelineRenderer(board, { date: '' });
  it('has positive total and ordered strokes', () => {
    expect(tr.total).toBeGreaterThan(1);
    for (let i = 1; i < tr.strokes.length; i++) expect(tr.strokes[i].start).toBeGreaterThanOrEqual(tr.strokes[i - 1].drawEnd);
  });
  it('is empty at t=0 start and complete at total', () => {
    expect(tr.at(0).length).toBeLessThanOrEqual(1);
    const full = tr.at(tr.total + 5);
    const ref = buildBoardElements(board, { date: '' });
    expect(full.length).toBe(ref.length);
    expect(full.map(e => e.points)).toEqual(ref.map(e => e.points));
    expect(full.map(e => e.seed)).toEqual(ref.map(e => e.seed));
  });
  it('is monotonic: more elements/points as time passes', () => {
    const count = t => tr.at(t).reduce((n, e) => n + e.points.length, 0);
    let prev = 0;
    for (let t = 0; t <= tr.total; t += tr.total / 25) {
      const c = count(t);
      expect(c).toBeGreaterThanOrEqual(prev);
      prev = c;
    }
  });
  it('partial stroke keeps stable id and bumps version', () => {
    const mid = tr.strokes[0];
    const t = (mid.start + mid.drawEnd) / 2;
    const [el] = tr.at(t);
    expect(el.id).toBe('b3-0');
    expect(el.points.length).toBeLessThan(mid.pts.length);
    expect(el.version).toBeGreaterThan(1);
  });
});
