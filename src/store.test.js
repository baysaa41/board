import { describe, expect, it } from 'vitest';
import {
  DEFAULT_SETTINGS, boardRecorded, getProgress, getResume, getSettings, lessonStatus,
  setBoardRecorded, setResume, setSettings,
} from './store.js';

const P = 'philosophy/week01';

describe('store — тохиргоо', () => {
  it('анхдагч утгууд, дараа нь нэмэлт өөрчлөлт', () => {
    expect(getSettings()).toEqual(DEFAULT_SETTINGS);
    setSettings({ quality: '1080p60', bg: '#ffffff' });
    expect(getSettings()).toMatchObject({ quality: '1080p60', bg: '#ffffff', countdown: true });
  });
});

describe('store — үргэлжлүүлэх', () => {
  it('тойрог зам ба гэмтсэн JSON', () => {
    expect(getResume()).toBeNull();
    setResume({ course: 'philosophy', lesson: P, part: 2, board: 3 });
    expect(getResume()).toMatchObject({ lesson: P, part: 2, board: 3 });
    localStorage.setItem('board:resume', '{гэмтсэн');
    expect(getResume()).toBeNull();
  });
});

describe('store — явц', () => {
  it('дутуу → бүрэн гэж шилжинэ', () => {
    expect(lessonStatus(P)).toBe('none');
    setBoardRecorded(P, 1, 3);
    setBoardRecorded(P, 2, 3);
    expect(lessonStatus(P)).toBe('partial');
    expect(boardRecorded(P, 1)).toBe(true);
    expect(boardRecorded(P, 3)).toBe(false);
    setBoardRecorded(P, 3, 3);
    expect(lessonStatus(P)).toBe('done');
  });

  it('total мэдэгдэхгүй бол дахин бичихэд хадгална', () => {
    setBoardRecorded(P, 7, 10);
    setBoardRecorded(P, 8);           // total дамжуулаагүй
    expect(getProgress(P).total).toBe(10);
    expect(lessonStatus(P)).toBe('partial');
  });
});
