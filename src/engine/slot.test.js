import { describe, expect, it } from 'vitest';
import { planBoard } from './plan.js';
import { TimelineRenderer } from './timeline.js';
import { validateLesson } from './lesson-schema.js';
import { slotDraw, slotSpeed, slotWait } from './elements.js';

const mk = steps => ({ id: 5, title: 't', steps });
const lesson = { date: '' };

describe('`time` үүр (slot)', () => {
  it('зөвхөн time-тай алхмын зураасанд slot тавина; time-гүй гаралт хэвээр', () => {
    const plain = planBoard(mk([{ dot: [500, 500, 5] }, { dot: [600, 500, 5] }]), lesson);
    const timed = planBoard(mk([{ dot: [500, 500, 5], time: 1000 }, { dot: [600, 500, 5] }]), lesson);
    expect(plain.every(i => i.slot === undefined)).toBe(true);
    expect(timed[0].slot).toBe(1000);
    expect(timed[1].slot).toBeUndefined();
    // geometry яг ижил (random дуудлага өөрчлөгдөөгүй)
    expect(timed.map(i => i.points)).toEqual(plain.map(i => i.points));
  });
  it('олон зураастай алхмын үүрийг тэнцүү хуваана', () => {
    const items = planBoard(mk([{ box: [400, 300, 600, 400], time: 800 }]), lesson);
    expect(items.length).toBe(4);
    for (const it of items) expect(it.slot).toBeCloseTo(200);
  });
  it('n-р цэг 1/n хугацаа: эхлэлүүдийн зөрүү ≈ T/n', () => {
    const T = 2000;
    const steps = [];
    for (let n = 1; n <= 8; n++) steps.push({ dot: [400 + 100 * n, 500, 5], time: T / n });
    const tr = new TimelineRenderer(mk(steps), lesson);
    for (let n = 1; n < 8; n++) {
      const dt = (tr.strokes[n].start - tr.strokes[n - 1].start) * 1000;
      expect(dt).toBeCloseTo(T / n, 0);
    }
  });
  it('slot туслахууд: зурах ≤ 600мс, зурах + хүлээлт = үүр', () => {
    expect(slotDraw(10_000)).toBe(600);
    expect(slotDraw(100)).toBeCloseTo(60);
    expect(slotDraw(100) + slotWait(100)).toBeCloseTo(100);
    expect(slotSpeed(11, 100)).toBeCloseTo(30 / 0.06);
  });
  it('schema: time эерэг тоо', () => {
    const ok = { title: 't', boards: [mk([{ dot: [1, 1, 1], time: 50 }])] };
    expect(validateLesson(ok).ok).toBe(true);
    for (const bad of [0, -5, 'x']) {
      expect(validateLesson({ title: 't', boards: [mk([{ dot: [1, 1, 1], time: bad }])] }).ok).toBe(false);
    }
  });
});
