import { describe, expect, it } from 'vitest';
import { chaptersFilename, shortTime, toChapterList, toVtt, vttTime } from './chapters.js';

describe('vttTime / shortTime', () => {
  it('VTT цагийг 00:00:00.000 хэлбэрээр', () => {
    expect(vttTime(0)).toBe('00:00:00.000');
    expect(vttTime(62.5)).toBe('00:01:02.500');
    expect(vttTime(3600)).toBe('01:00:00.000');
    expect(vttTime(-5)).toBe('00:00:00.000');
  });
  it('богино цаг нь 1:05', () => {
    expect(shortTime(65)).toBe('1:05');
    expect(shortTime(0)).toBe('0:00');
  });
});

describe('toVtt', () => {
  it('хоосон бол хоосон мөр', () => {
    expect(toVtt([])).toBe('');
    expect(toVtt(null)).toBe('');
  });

  it('нэг бүлэг 5 секундээр дуусна', () => {
    const vtt = toVtt([{ t: 3, label: 'Нээлт' }]);
    expect(vtt.startsWith('WEBVTT\n\n')).toBe(true);
    expect(vtt).toContain('00:00:03.000 --> 00:00:08.000');
    expect(vtt).toContain('Нээлт');
  });

  it('бүлэг бүр дараагийнхаа эхлэлээр дуусаж, эрэмбэлэгдэнэ', () => {
    const vtt = toVtt([
      { t: 30, label: 'Б' },
      { t: 0, label: 'А' },
    ]);
    const [first] = vtt.split('\n\n').slice(1);
    expect(first).toContain('00:00:00.000 --> 00:00:30.000');
    expect(first).toContain('А');
    expect(vtt.indexOf('А')).toBeLessThan(vtt.indexOf('Б'));
  });
});

describe('toChapterList / chaptersFilename', () => {
  it('тайлбарт хуулах жагсаалт', () => {
    expect(toChapterList([{ t: 5, label: 'Нээлт' }, { t: 65, label: 'Хэсэг 2' }]))
      .toBe('0:05  Нээлт\n1:05  Хэсэг 2');
    expect(toChapterList([])).toBe('');
  });
  it('нэршил', () => {
    expect(chaptersFilename('mathminds-philosophy-week01-part1-2026-10-03', 'vtt'))
      .toBe('mathminds-philosophy-week01-part1-2026-10-03-chapters.vtt');
  });
});
