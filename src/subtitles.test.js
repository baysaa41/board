import { describe, expect, it } from 'vitest';
import { buildCues, cuesToVtt, segmentsFromChapters, splitSentences, wrapCue } from './subtitles.js';

describe('subtitles', () => {
  it('splits sentences', () => {
    expect(splitSentences('Нэг. Хоёр! Гурав?  Дөрөв')).toEqual(['Нэг.', 'Хоёр!', 'Гурав?', 'Дөрөв']);
  });
  it('distributes cues over the segment proportional to length', () => {
    const cues = buildCues([{ start: 10, end: 20, notes: 'аааа. бб.' }]);
    expect(cues).toHaveLength(2);
    expect(cues[0].start).toBe(10);
    expect(cues[1].end).toBeCloseTo(20);
    expect(cues[0].end - cues[0].start).toBeGreaterThan(cues[1].end - cues[1].start);
  });
  it('skips empty notes / zero spans', () => {
    expect(buildCues([{ start: 0, end: 0, notes: 'x.' }, { start: 0, end: 5, notes: '' }])).toEqual([]);
  });
  it('wraps long lines', () => {
    expect(wrapCue('a '.repeat(40).trim()).split('\n').length).toBeGreaterThan(1);
  });
  it('emits valid VTT', () => {
    const vtt = cuesToVtt(buildCues([{ start: 0, end: 4, notes: 'Сайн байна уу.' }]));
    expect(vtt.startsWith('WEBVTT\n\n1\n00:00:00.000 --> 00:00:04.000')).toBe(true);
    expect(cuesToVtt([])).toBe('');
  });
  it('segments from chapters', () => {
    const boards = new Map([[1, { notes: 'A.' }], [2, { notes: 'B.' }]]);
    const segs = segmentsFromChapters([{ t: 0, boardId: 1 }, { t: 30, boardId: 2 }], 90, boards);
    expect(segs).toEqual([{ start: 0, end: 30, notes: 'A.' }, { start: 30, end: 90, notes: 'B.' }]);
  });
});
