import { describe, expect, it } from 'vitest';
import { buildUploadForm, formatDuration, uploadConfigured } from './uploader.js';

describe('uploader', () => {
  it('formats duration', () => {
    expect(formatDuration(330)).toBe('5:30');
    expect(formatDuration(3909)).toBe('1:05:09');
    expect(formatDuration(0)).toBe('0:00');
  });
  it('builds form', () => {
    const f = buildUploadForm({ blob: new Blob(['x']), fileName: 'a.mp4', club: 7, title: 'T', subtitles: 'WEBVTT' });
    expect(f.get('club')).toBe('7');
    expect(f.get('title')).toBe('T');
    expect(f.get('video').name).toBe('a.mp4');
    expect(f.get('subtitles').name).toBe('subtitles.vtt');
    expect(f.has('description')).toBe(false);
  });
  it('requires url+token+club', () => {
    expect(uploadConfigured({ uploadUrl: 'u', uploadToken: 't', uploadClub: '1' })).toBe(true);
    expect(uploadConfigured({ uploadUrl: 'u', uploadToken: '', uploadClub: '1' })).toBe(false);
  });
});
