import { describe, expect, it } from 'vitest';
import { cueWarp } from './narration.js';
import { planBoard } from './engine/plan.js';
import { TimelineRenderer } from './engine/timeline.js';

const tl = { total: 10, strokes: [
  { start: 0, drawEnd: 2 }, { start: 3, drawEnd: 5, cue: 4 }, { start: 5, drawEnd: 9, cue: 8 }, { start: 9, drawEnd: 9.9, cue: 8.5 },
] };

describe('cueWarp', () => {
  const w = cueWarp(tl, 20);
  it('тэмдэглэсэн мөчийг хүлээж эхэлнэ', () => {
    expect(w.toDraw(3.9)).toBe(2);
    expect(w.toDraw(4)).toBe(3);
    expect(w.toDraw(8)).toBe(5);
  });
  it('багтахгүй хэсэг max хурдаар явж, дараагийнх хоцорно', () => {
    expect(w.segs[2].rate).toBe(3);
    expect(w.segs[3].late).toBeCloseTo(8 + 4 / 3 - 8.5);
  });
  it('буурахгүй бөгөөд төгсгөлд бүрэн зурагдана', () => {
    let p = 0;
    for (let a = 0; a <= 20; a += 0.05) { const d = w.toDraw(a); expect(d).toBeGreaterThanOrEqual(p); p = d; }
    expect(w.toDraw(20)).toBe(10);
  });
  it('toAudio нь toDraw-ийн урвуу', () => {
    for (const d of [0.5, 1.9, 3.5, 6, 9.2]) expect(w.toDraw(w.toAudio(d))).toBeCloseTo(d);
  });
});

describe('алхмын cue', () => {
  const steps = [{ write: 'аб', at: [400, 300] }, { pause: 500 }, { box: [380, 250, 600, 340] }];
  const cued = steps.map((s, i) => (i === 2 ? { ...s, cue: 3 } : s));
  it('зөвхөн алхмын эхний зураас тэмдэгтэй, зураас өөрчлөгдөхгүй', () => {
    const a = planBoard({ id: 1, steps }, { date: '' }), b = planBoard({ id: 1, steps: cued }, { date: '' });
    expect(b.filter(i => i.cue !== undefined)).toHaveLength(1);
    expect(b.map(({ cue, ...r }) => r)).toEqual(a);
  });
  it('TimelineRenderer.cued', () => {
    expect(new TimelineRenderer({ id: 1, steps }, { date: '' }).cued).toBe(false);
    expect(new TimelineRenderer({ id: 1, steps: cued }, { date: '' }).cued).toBe(true);
  });
});
