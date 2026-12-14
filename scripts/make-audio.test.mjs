import { describe, expect, it } from 'vitest';
import { audioTextOf, estimate, idempotencyKey } from './make-audio.mjs';

describe('make-audio', () => {
  it('текстийн эх: audioText → subtitle; notes-ийг өөрөө авахгүй', () => {
    expect(audioTextOf({ audioText: ' а  б ', subtitle: 'в' })).toBe('а б');
    expect(audioTextOf({ subtitle: 'в', notes: 'г' })).toBe('в');
    expect(audioTextOf({ notes: 'г' })).toBeNull();
    expect(audioTextOf({ notes: 'г' }, 'notes')).toBe('г');
  });
  it('кредит = тэмдэгт × 2 (Кирилл 1 тэмдэгт)', () => {
    const e = estimate({ boards: [{ id: 1, subtitle: 'Сайн байна уу' }, { id: 2 }, { id: 3, subtitle: 'аб' }] });
    expect(e.items.map(i => i.id)).toEqual([1, 3]);
    expect(e.chars).toBe(13 + 2);
    expect(e.credits).toBe(15 * 2);
    expect(estimate({ boards: [{ id: 1, subtitle: 'аа' }, { id: 2, subtitle: 'бб' }] }, { only: 2 }).chars).toBe(2);
  });
  it('idempotency key: тогтмол, UUID хэлбэртэй, хоолой/текстээр ялгаатай', () => {
    const a = idempotencyKey('v1', 'текст');
    expect(a).toMatch(/^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-8[0-9a-f]{3}-[0-9a-f]{12}$/);
    expect(idempotencyKey('v1', 'текст')).toBe(a);
    expect(idempotencyKey('v2', 'текст')).not.toBe(a);
    expect(idempotencyKey('v1', 'текст2')).not.toBe(a);
  });
});
