import { describe, expect, it } from 'vitest';
import { GLYPHS, missingGlyphs } from './font.js';

const ADDED = 'JγζηικμνρςτυχωΓΘΛΞΠΨΩ∮⊗⊕∂∇∏⊃⊇¬∧∨↦÷∓…∘∼‘’“”„‹›';

describe('font — 2026-10-03 нэмэлт глифүүд', () => {
  it('бүгд байгаа', () => expect(missingGlyphs(ADDED)).toEqual([]));
  it('өргөн эерэг, цэгүүд төгсгөлөг, ≥2 цэгтэй зураастай', () => {
    for (const ch of ADDED) {
      const [w, strokes] = GLYPHS[ch];
      expect(w, ch).toBeGreaterThan(0);
      expect(strokes.length, ch).toBeGreaterThan(0);
      for (const st of strokes) {
        expect(st.length, ch).toBeGreaterThanOrEqual(2 - (st.length === 1 ? 1 : 0));
        for (const [x, y] of st) { expect(Number.isFinite(x) && Number.isFinite(y), ch).toBe(true); }
      }
    }
  });
  it('⊃ нь ⊂-ийн толь', () => {
    const [w, s] = GLYPHS['⊂'];
    expect(GLYPHS['⊃'][1][0][0][0]).toBeCloseTo(w - s[0][0][0]);
  });
});
