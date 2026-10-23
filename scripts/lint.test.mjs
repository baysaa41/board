import { describe, expect, it } from 'vitest';
import { lintLesson, segHitsRect } from './lib/lint.mjs';

const lesson = steps => ({ date: '', boards: [{ id: 1, steps }] });
const lint = steps => lintLesson(lesson(steps));

describe('segHitsRect', () => {
  const r = { x0: 0, y0: 0, x1: 10, y1: 10 };
  it('detects crossing, inside and miss', () => {
    expect(segHitsRect([[-5, 5], [15, 5]], r)).toBe(true);
    expect(segHitsRect([[2, 2], [4, 4]], r)).toBe(true);
    expect(segHitsRect([[-5, -5], [-1, 20]], r)).toBe(false);
    expect(segHitsRect([[-5, 15], [15, -5]], r)).toBe(true); // диагональ
  });
});

describe('lintLesson — шинэ шалгалтууд', () => {
  it('цэвэр самбар: асуудалгүй', () => {
    expect(lint([{ write: 'аб', at: [400, 300] }, { hline: [380, 600, 380] }])).toEqual([]);
  });
  it('хэвтээ шугам текстийг дайрвал', () => {
    const p = lint([{ write: 'абвг', at: [400, 300], size: 20 }, { hline: [380, 700, 292] }]);
    expect(p.join('\n')).toMatch(/hline текст дайрсан/);
  });
  it('сум текстийг дайрвал', () => {
    const p = lint([{ write: 'абвгд', at: [400, 300], size: 20 }, { arrow: [380, 250, 600, 340] }]);
    expect(p.join('\n')).toMatch(/arrow текст дайрсан/);
  });
  it('хүснэгтийн нүдний өндрөөс хэтэрсэн текст', () => {
    const p = lint([{ grid: { at: [300, 300], cols: 2, rows: 1, cell: [200, 24], labels: ['а', 'б'], size: 22 } }]);
    expect(p.join('\n')).toMatch(/нүдний өндрөөс/);
  });
  it('хүснэгтийн нүдний өргөнөөс хэтэрсэн текст', () => {
    const p = lint([{ grid: { at: [300, 300], cols: 2, rows: 2, cell: [60, 60], labels: ['абвгдежзийклмн', 'б', '', ''], size: 16 } }]);
    expect(p.join('\n')).toMatch(/нүднээс хэтэрсэн/);
  });
  it('хүснэгтийн шугам гаднах текстийг дайрвал', () => {
    const p = lint([
      { grid: { at: [300, 300], cols: 3, rows: 3, cell: [100, 60], labels: [] } },
      { write: 'шугам', at: [390, 330], size: 18 },
    ]);
    expect(p.join('\n')).toMatch(/хүснэгтийн шугам текст дайрсан/);
  });
  it('давхар язгуурын дээд зураас дээд мөртэй мөргөлдвөл (энгийн язгуур зүгээр)', () => {
    const upper = { write: 'абвгдеж', at: [400, 252], size: 20 };
    expect(lint([upper, { write: '√3', at: [400, 300], size: 20 }])).toEqual([]);
    expect(lint([upper, { write: '√(2 + √3)', at: [400, 300], size: 20 }]).join('\n')).toMatch(/давхцал/);
  });
});
