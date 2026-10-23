import { mkdtempSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { resolveSavePath, saveLesson } from './dev-save-plugin.mjs';

const lesson = { title: 'T', boards: [{ id: 1, steps: [{ pause: 100 }] }] };
const tmp = () => {
  const root = mkdtempSync(join(tmpdir(), 'board-'));
  mkdirSync(join(root, 'public/lessons'), { recursive: true });
  writeFileSync(join(root, 'public/lessons/index.json'), '[\n]\n');
  return root;
};

describe('dev-save plugin', () => {
  it('rejects path traversal and bad week', () => {
    expect(() => resolveSavePath('/x', { course: '../etc', week: 1 })).toThrow();
    expect(() => resolveSavePath('/x', { course: 'a/b', week: 1 })).toThrow();
    expect(() => resolveSavePath('/x', { course: 'ok', week: 0 })).toThrow();
  });
  it('writes lesson and registers it in index.json once', () => {
    const root = tmp();
    const r = saveLesson(root, { course: 'demo', week: 3, lesson });
    expect(r.path).toBe('public/lessons/demo/week03.json');
    expect(JSON.parse(readFileSync(join(root, r.path), 'utf8')).version).toBe(1);
    expect(() => saveLesson(root, { course: 'demo', week: 3, lesson })).toThrow(/байна/);
    saveLesson(root, { course: 'demo', week: 3, lesson, overwrite: true });
    const idx = JSON.parse(readFileSync(join(root, 'public/lessons/index.json'), 'utf8'));
    expect(idx).toEqual([{ path: 'demo/week03', title: 'T' }]);
  });
  it('refuses invalid lessons', () => {
    expect(() => saveLesson(tmp(), { course: 'demo', week: 1, lesson: { title: 'x', boards: [] } })).toThrow(/schema/);
  });
});
