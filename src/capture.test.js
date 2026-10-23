import { describe, expect, it } from 'vitest';
import { elementToStroke, makeLesson, sceneToSteps } from './capture.js';
import { validateLesson } from './engine/lesson-schema.js';

const el = (id, x, y, { color = '#1e1e1e', width = 2, points = [[0, 0], [20, 10]] } = {}) => ({
  id, type: 'freedraw', x, y, points, strokeColor: color, strokeWidth: width, isDeleted: false,
});

describe('elementToStroke', () => {
  it('харьцангуй цэгийг scene координат руу шилжүүлнэ', () => {
    const s = elementToStroke(el('a', 300, 200, { color: '#e03131', width: 1.7 }));
    expect(s.points).toEqual([[300, 200], [320, 210]]);
    expect(s.color).toBe('#e03131');
    expect(s.width).toBe(1.7);
  });
});

describe('sceneToSteps', () => {
  it('ижил өнгийн дараалсан зураасыг нэг pen-д нэгтгэнэ', () => {
    const steps = sceneToSteps([el('a', 0, 0), el('b', 50, 50), el('c', 90, 20, { color: '#1971c2' })]);
    expect(steps.filter(s => s.pen)).toHaveLength(2);
    expect(steps.filter(s => s.stroke)).toHaveLength(3);
    expect(steps[0]).toMatchObject({ pen: '#1e1e1e', width: 2 });
  });

  it('timeline-ийн завсраас pause үүсгэж, дээд хязгаарыг барина', () => {
    const steps = sceneToSteps([el('a', 0, 0), el('b', 10, 10)], {
      timeline: [{ id: 'a', t: 0 }, { id: 'b', t: 9000 }],
    });
    const pause = steps.find(s => s.pause);
    expect(pause.pause).toBe(3000);           // maxPause
  });

  it('богино завсраас pause үүсгэхгүй, устгасан элементийг алгасна', () => {
    const steps = sceneToSteps([el('a', 0, 0), { ...el('x', 5, 5), isDeleted: true }, el('b', 9, 9)], {
      timeline: [{ id: 'a', t: 0 }, { id: 'b', t: 100 }],
    });
    expect(steps.some(s => s.pause)).toBe(false);
    expect(steps.filter(s => s.stroke)).toHaveLength(2);
  });

  it('timeline байхгүй бол зурсан дарааллаараа', () => {
    const steps = sceneToSteps([el('a', 0, 0), el('b', 40, 0)]);
    expect(steps.filter(s => s.stroke)).toHaveLength(2);
  });
});

describe('makeLesson', () => {
  it('schema v1-д хүчинтэй lesson үүсгэнэ', () => {
    const steps = sceneToSteps([el('a', 0, 0), el('b', 40, 40)]);
    const lesson = makeLesson({ title: 'Миний самбар', week: 3, course: 'tests', steps });
    expect(lesson.version).toBe(1);
    expect(lesson.boards).toHaveLength(1);
    expect(lesson.parts).toEqual([{ id: 1, title: '1-р хэсэг', boards: [1] }]);
    expect(validateLesson(lesson)).toMatchObject({ ok: true });
  });
});
