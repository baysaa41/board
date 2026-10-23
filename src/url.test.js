import { describe, expect, it } from 'vitest';
import { buildSearch, readState, writeState } from './url.js';

describe('readState', () => {
  it('бүх параметрийг, course-ыг lesson-оос гаргаж авна', () => {
    expect(readState('?lesson=philosophy/week03&part=2&board=5'))
      .toEqual({ course: 'philosophy', lesson: 'philosophy/week03', part: 2, board: 5, watch: false });
    expect(readState('')).toEqual({ course: null, lesson: null, part: null, board: null, watch: false });
  });
  it('буруу тоог null болгоно', () => {
    expect(readState('?lesson=a/b&part=0&board=abc')).toMatchObject({ part: null, board: null });
  });
});

describe('watch (сурагчийн горим)', () => {
  it('?watch=1-ийг уншиж, бичнэ', () => {
    expect(readState('?lesson=a/b&watch=1').watch).toBe(true);
    expect(readState('?lesson=a/b&watch=0').watch).toBe(false);
    expect(buildSearch({ lesson: 'a/b', watch: true })).toBe('?lesson=a%2Fb&watch=1');
    expect(buildSearch({ lesson: 'a/b', watch: false })).toBe('?lesson=a%2Fb');
  });
});

describe('buildSearch', () => {
  it('зөвхөн бөглөгдсөн параметрийг бичнэ', () => {
    expect(buildSearch({ course: 'math-grade6', lesson: 'math-grade6/week02', part: 1, board: null }))
      .toBe('?course=math-grade6&lesson=math-grade6%2Fweek02&part=1');
    expect(buildSearch({})).toBe('');
  });
});

describe('writeState', () => {
  it('нэгтгэж бичээд, null-оор арилгана', () => {
    history.replaceState(null, '', '/?course=philosophy&lesson=philosophy/week01&part=1&board=3');
    writeState({ board: 7 });
    expect(readState()).toMatchObject({ part: 1, board: 7 });
    writeState({ board: null });
    expect(readState()).toMatchObject({ part: 1, board: null });
    expect(location.search).not.toContain('board=');
  });
});
