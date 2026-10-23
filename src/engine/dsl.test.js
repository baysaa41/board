import { describe, expect, it } from 'vitest';
import { compileDsl, textWidth, wrapText } from './dsl.js';
import { planBoard } from './plan.js';

const SRC = `
title: Тест · 1-р долоо хоног · Сэдэв
program: 52
week: 1
date: 2026.11.04

== 1-р хэсэг · Эхлэл
-- Нээлт | 8
notes: Эхний өгүүлбэр.
  Үргэлжлэл.
header: Гарчиг
text: Бодлого 1. Энэ бол энгийн текст.
text[blue,24,underline]: Өнгөт текст
- жагсаалт нэг
gap: 20
frac: 1 / 2
hline: 360..900
box: 340,200,900,320
pause: 500
json: {"vline":[800,200,600]}
-- Хоёр
text: abc
`;

describe('compileDsl', () => {
  const { lesson, errors } = compileDsl(SRC);
  it('алдаагүй', () => expect(errors).toEqual([]));
  it('мета, хэсэг, самбар', () => {
    expect(lesson).toMatchObject({ version: 1, program: 52, week: 1, date: '2026.11.04' });
    expect(lesson.parts).toEqual([{ id: 1, title: '1-р хэсэг · Эхлэл', boards: [1, 2] }]);
    expect(lesson.boards.map(b => [b.id, b.title, b.minutes])).toEqual([[1, 'Нээлт', 8], [2, 'Хоёр', 10]]);
    expect(lesson.boards[0].notes).toBe('Эхний өгүүлбэр. Үргэлжлэл.');
  });
  it('мөр бүр доош явна, pen өөрчлөлт нэмэгдэнэ', () => {
    const ws = lesson.boards[0].steps.filter(s => s.write);
    expect(ws[0].at[1]).toBeLessThan(ws[1].at[1]);
    expect(ws[1]).toMatchObject({ size: 24, underline: true });
    expect(lesson.boards[0].steps.some(s => s.pen === 'blue')).toBe(true);
    expect(ws[2].write.startsWith('· ')).toBe(true);
  });
  it('гаралтыг planBoard зурна (зураас гарна)', () => {
    for (const b of lesson.boards) expect(planBoard(b, lesson).some(i => i.kind === 'stroke')).toBe(true);
  });
  it('урт мөрийг автоматаар шилжүүлнэ', () => {
    const long = Array(40).fill('бодлого').join(' ');
    const { lesson: l } = compileDsl(`title: T\n-- A\ntext: ${long}`);
    const ws = l.boards[0].steps.filter(s => s.write);
    expect(ws.length).toBeGreaterThan(1);
    for (const w of ws) expect(w.at[0] + textWidth(w.write, 20)).toBeLessThanOrEqual(1800);
  });
  it('header-ийн дараах текст харандааны өнгийг дахин тохируулна (header orange/bold үлдээдэг)', () => {
    const { lesson: l } = compileDsl('title: T\n-- A\nheader: H\ntext: хар\ntext[blue]: цэнхэр');
    const st = l.boards[0].steps;
    const iHeader = st.findIndex(s => s.header);
    const afterHeader = st.slice(iHeader + 1);
    expect(afterHeader[0]).toMatchObject({ pen: 'black' });          // header-ийн дараа хар руу буцна
    expect(afterHeader.find(s => s.pen === 'blue')).toBeTruthy();
  });
  it('жагсаалт: харандааны өнгө/хэмжээ сонгож болно; header-ийн орчинд хар болно', () => {
    const { lesson: l, errors } = compileDsl('title: T\n-- A\nheader: H\n- нэг\n-[red,30] хоёр');
    expect(errors).toEqual([]);
    const st = l.boards[0].steps;
    const w = st.filter(s => s.write);
    expect(w[0].size).toBe(20);
    expect(w[1].size).toBe(30);
    expect(st.findIndex(s => s.pen === 'black')).toBeLessThan(st.findIndex(s => s.write));
    expect(st.some(s => s.pen === 'red')).toBe(true);
  });
  it('pace: бүх самбарт speed/gap тавина; autoplay/subtitle/hold', () => {
    const { lesson: l, errors } = compileDsl('title: T\npace: 2500 15\nautoplay: yes\n-- A\nsubtitle: хадмал\nhold: 4000\ntext: x\n-- B\ntext: y');
    expect(errors).toEqual([]);
    expect(l.autoplay).toBe(true);
    expect(l.boards.map(b => [b.speed, b.gap])).toEqual([[2500, 15], [2500, 15]]);
    expect(l.boards[0]).toMatchObject({ subtitle: 'хадмал', hold: 4000 });
    expect(compileDsl('title: T\npace: 0 5\n-- A\ntext: x').errors.join()).toMatch(/pace/);
  });
  it('maxx: мөр шилжих хязгаарыг самбар бүрд тусад нь тохируулна; figure: бэлэн зураг оруулна', () => {
    const long = Array(12).fill('бодлого').join(' ');
    const figures = { fig: { steps: [{ pen: 'red', width: 'bold' }, { line: [[1, 1], [2, 2]] }] } };
    const { lesson: l, errors } = compileDsl(`title: T\n-- A\nmaxx: 900\ntext: ${long}\nfigure: fig\ntext: x\n-- B\ntext: ${long}`, { figures });
    expect(errors).toEqual([]);
    const a = l.boards[0].steps.filter(s => s.write && s.write !== 'x');
    const b = l.boards[1].steps.filter(s => s.write);
    expect(a.length).toBeGreaterThan(b.length);             // A нарийн хязгаартай тул илүү мөр болно
    const after = l.boards[0].steps.slice(l.boards[0].steps.findIndex(s => s.line) + 1);
    expect(after.some(s => s.pen === 'black')).toBe(true);  // зургийн улаан харандаа дараагийн текстэд дамжихгүй
    expect(compileDsl('title: T\n-- A\nfigure: nope').errors.join()).toMatch(/nope/);
  });
  it('алдааг мөрийн дугаартай буцаана', () => {
    const r = compileDsl('title: T\n-- A\ntext[zzz]: x\nfrac: 5\nhline: abc\nbogus: 1\npause: x');
    expect(r.lesson).toBeNull();
    expect(r.errors.join('\n')).toMatch(/мөр 3.*zzz/);
    expect(r.errors.join('\n')).toMatch(/мөр 4.*frac/);
    expect(r.errors.join('\n')).toMatch(/мөр 5.*hline/);
    expect(r.errors.join('\n')).toMatch(/мөр 6.*bogus/);
    expect(r.errors.join('\n')).toMatch(/мөр 7.*pause/);
  });
  it('title/самбаргүй бол алдаа', () => {
    expect(compileDsl('').errors.length).toBeGreaterThanOrEqual(2);
  });
  it('wrapText', () => {
    expect(wrapText('a b c', 20, 1000)).toEqual(['a b c']);
    expect(wrapText('', 20, 100)).toEqual(['']);
  });
});
