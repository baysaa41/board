import { describe, expect, it } from 'vitest';
import { readFileSync } from 'node:fs';
import { SCHEMA_VERSION, validateLesson } from './lesson-schema.js';

const load = p => JSON.parse(readFileSync(`public/lessons/${p}.json`, 'utf8'));
const good = { title: 'Т', boards: [{ id: 1, steps: [{ write: 'а', at: [360, 300] }] }] };

describe('validateLesson', () => {
  it('бодит хичээлүүдийг хүлээн авна (курс бүрээс нэг)', () => {
    for (const p of ['olympiad-beginner/week01', 'math-grade6/week01', 'math-analysis-1b/week01', 'philosophy/week01']) {
      const r = validateLesson(load(p));
      expect(r.errors).toEqual([]);
      expect(r.ok).toBe(true);
    }
  });

  it('version байхгүй бол v1 гэж үзнэ (хуучин хичээл хүчинтэй)', () => {
    const r = validateLesson(good);
    expect(r.ok).toBe(true);
    expect(r.version).toBe(SCHEMA_VERSION);
  });

  it('танигдахгүй алхам ба давхар үйлдлийг барьж авна', () => {
    expect(validateLesson({ ...good, boards: [{ id: 1, steps: [{ uldegdel: 1 }] }] }).ok).toBe(false);
    expect(validateLesson({ ...good, boards: [{ id: 1, steps: [{ write: 'а', at: [1, 2], box: [1, 2, 3, 4] }] }] }).ok).toBe(false);
  });

  it('stroke алхмыг шалгана (цэгүүд ≥2, зөвхөн points/color/width)', () => {
    const mk = stroke => ({ ...good, boards: [{ id: 1, steps: [{ stroke }] }] });
    expect(validateLesson(mk({ points: [[0, 0], [10, 10]], color: 'red', width: 'bold' })).ok).toBe(true);
    expect(validateLesson(mk({ points: [[0, 0]] })).ok).toBe(false);
    expect(validateLesson(mk({ points: [[0, 0], [1, 'a']] })).ok).toBe(false);
    expect(validateLesson(mk({ points: [[0, 0], [1, 1]], extra: 1 })).ok).toBe(false);
  });

  it('самбарын давхар id, эзгүй board руу заасан part-ыг барьж авна', () => {
    const dup = { ...good, boards: [{ id: 3, steps: [{ write: 'а', at: [0, 0] }] }, { id: 3, steps: [{ write: 'б', at: [0, 0] }] }] };
    expect(validateLesson(dup).errors.join()).toContain('давхардсан');
    const badPart = { ...good, parts: [{ id: 1, title: 'х', boards: [1, 9] }] };
    expect(validateLesson(badPart).errors.join()).toContain('самбар 9');
  });

  it('board.speed/gap эерэг тоо байх ёстой', () => {
    expect(validateLesson({ ...good, boards: [{ ...good.boards[0], speed: 1200, gap: 40 }] }).ok).toBe(true);
    expect(validateLesson({ ...good, boards: [{ ...good.boards[0], speed: 0 }] }).ok).toBe(false);
  });
});
