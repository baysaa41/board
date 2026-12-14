import { describe, expect, it } from 'vitest';
import { planBoard } from './plan.js';
import { TimelineRenderer } from './timeline.js';
import { cueWarp } from '../narration.js';
import { validateLesson } from './lesson-schema.js';

const date = '2026.11.04';
const lesson = {
  date,
  boards: [
    { id: 1, steps: [{ header: 'Нэг' }, { write: 'аб', at: [400, 300] }] },
    { id: 2, steps: [{ header: 'Хоёр' }, { write: 'вг', at: [400, 300] }] },
    { id: 3, steps: [{ write: date, at: [1500, 135], size: 18 }, { write: 'дэ', at: [400, 300] }] },
  ],
};
const stickyCount = items => items.filter(i => i.sticky).length;

describe('огноо — нэг удаа бичээд арилгахгүй', () => {
  it('эхний самбарт sticky байхгүй (анимацтайгаар бичнэ)', () => {
    expect(stickyCount(planBoard(lesson.boards[0], lesson))).toBe(0);
  });
  it('дараагийн самбарт зөвхөн огнооны зураас sticky', () => {
    const b2 = planBoard(lesson.boards[1], lesson);
    const n = stickyCount(b2);
    expect(n).toBeGreaterThan(5);
    expect(n).toBeLessThan(b2.filter(i => i.kind === 'stroke').length);
    // sticky зураасууд самбарын эхэнд (огноо header-ийн эхний зүйл)
    const firstNon = b2.findIndex(i => i.kind === 'stroke' && !i.sticky);
    expect(b2.slice(0, firstNon).filter(i => i.kind === 'stroke').every(i => i.sticky)).toBe(true);
  });
  it('write алхмаар бичсэн огноо ч sticky (текст нь огнооны утгатай тэнцүү бол)', () => {
    const b3 = planBoard(lesson.boards[2], lesson);
    expect(stickyCount(b3)).toBeGreaterThan(5);
  });
  it('геометр өөрчлөгдөөгүй — зөвхөн тэмдэг нэмэгдсэн', () => {
    const plain = planBoard({ ...lesson.boards[1] }, { date, boards: [{ id: 2 }] }); // тэр нь «эхний самбар» болж sticky-гүй
    const later = planBoard(lesson.boards[1], lesson);
    expect(later.map(i => i.points ?? i.ms)).toEqual(plain.map(i => i.points ?? i.ms));
  });
  it('цагийн шугам: sticky нь 0 хугацаатай, t=0 дээр харагдана', () => {
    const tr = new TimelineRenderer(lesson.boards[1], lesson);
    const st = tr.strokes.filter(s => s.sticky);
    expect(st.length).toBeGreaterThan(5);
    for (const s of st) expect(s.drawEnd).toBe(s.start);
    expect(tr.at(0).length).toBeGreaterThanOrEqual(st.length);
    const first = new TimelineRenderer(lesson.boards[0], lesson);
    expect(first.at(0).length).toBeLessThan(tr.at(0).length + 1);
    // эхний самбарын огноо хугацаа эзэлдэг, дараагийнх нь эзэлдэггүй (ижил агуулгатай хоёр самбарт)
    expect(first.total).toBeGreaterThan(tr.total);
  });
});

describe('`sticky: true` алхам — жишээ бодлогын өгүүлбэр шууд харагдана', () => {
  const steps = s => [{ write: 'аб', at: [400, 300], ...s }, { write: 'вг', at: [400, 400], cue: 2 }];
  const mk = s => ({ date, boards: [{ id: 1, steps: steps(s) }] });
  const shown = mk({ sticky: true }), drawn = mk({});
  it('эхний самбарт ч үйлчилнэ, зөвхөн тэр алхамд', () => {
    const items = planBoard(shown.boards[0], shown);
    const n = planBoard({ id: 1, steps: steps({}).slice(0, 1) }, drawn).length;
    expect(items.map(i => !!i.sticky)).toEqual(items.map((_, i) => i < n));
  });
  it('геометр өөрчлөгдөхгүй', () => {
    const pts = l => planBoard(l.boards[0], l).map(i => i.points);
    expect(pts(shown)).toEqual(pts(drawn));
  });
  it('t=0 дээр харагдаж, cue-ийн хугацаанаас зай эзлэхгүй', () => {
    const tl = new TimelineRenderer(shown.boards[0], shown);
    const n = tl.strokes.filter(s => s.sticky).length;
    expect(n).toBeGreaterThan(0);
    expect(tl.at(0).length).toBeGreaterThanOrEqual(n);
    const { segs } = cueWarp(tl, 10);
    expect(segs.map(s => s.cue)).toEqual([2]);
  });
  it('schema: sticky нь boolean, cue-тэй хамт байж болохгүй', () => {
    const ok = s => validateLesson({ title: 'т', ...mk(s) }).ok;
    expect(ok({ sticky: true })).toBe(true);
    expect(ok({ sticky: 1 })).toBe(false);
    expect(ok({ sticky: true, cue: 1 })).toBe(false);
  });
});
