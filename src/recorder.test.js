import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { Recorder } from './recorder.js';

// --- jsdom-д байхгүй API-нуудыг дуурайна ---
class FakeStream {
  constructor(tracks = []) { this.tracks = tracks; }
  getTracks() { return this.tracks; }
  getVideoTracks() { return this.tracks.filter(t => t.kind === 'video'); }
  getAudioTracks() { return this.tracks.filter(t => t.kind === 'audio'); }
}
class FakeMediaRecorder {
  static isTypeSupported = () => true;
  constructor(stream, opts = {}) { this.stream = stream; this.opts = opts; this.state = 'inactive'; this.calls = []; }
  start() { this.state = 'recording'; this.calls.push('start'); }
  pause() { this.state = 'paused'; this.calls.push('pause'); }
  resume() { this.state = 'recording'; this.calls.push('resume'); }
  stop() { this.state = 'inactive'; this.calls.push('stop'); this.onstop?.(); }
}

const source = () => ({ canvas: null, rect: { x: 0, y: 0, w: 10, h: 10 } });

beforeEach(() => {
  vi.useFakeTimers();
  vi.setSystemTime(new Date('2026-10-03T09:00:00Z'));
  globalThis.MediaStream = FakeStream;
  globalThis.MediaRecorder = FakeMediaRecorder;
  globalThis.navigator.mediaDevices = {
    getUserMedia: vi.fn(async () => new FakeStream([{ kind: 'audio', stop() {} }])),
    enumerateDevices: vi.fn(async () => [
      { kind: 'audioinput', deviceId: 'a', label: 'Микрофон A' },
      { kind: 'videoinput', deviceId: 'v', label: 'Камер' },
    ]),
  };
});

afterEach(() => {
  vi.useRealTimers();
});

describe('Recorder', () => {
  it('start → recording, mime сонгогдоно', async () => {
    const r = new Recorder(source);
    const res = await r.start({ audio: true });
    expect(res.ok).toBe(true);
    expect(r.recording).toBe(true);
    expect(r.mr.state).toBe('recording');
  });

  it('pause нь elapsed-аас түр зогссон хугацааг хасна', async () => {
    const r = new Recorder(source);
    await r.start({ audio: false });
    vi.advanceTimersByTime(3000);
    expect(Math.round(r.elapsed / 1000)).toBe(3);

    r.pause();
    vi.advanceTimersByTime(10_000);       // түр зогссон 10 сек
    expect(Math.round(r.elapsed / 1000)).toBe(3);
    expect(r.mr.calls).toContain('pause');

    r.resume();
    vi.advanceTimersByTime(2000);
    expect(Math.round(r.elapsed / 1000)).toBe(5);
  });

  it('mark() нь pause-ыг хассан цагийг бичнэ', async () => {
    const r = new Recorder(source);
    await r.start({ audio: false });
    vi.advanceTimersByTime(1500);
    r.mark('Самбар 1');
    r.pause();
    vi.advanceTimersByTime(5000);
    r.resume();
    vi.advanceTimersByTime(500);
    r.mark('Самбар 2');
    expect(r.chapters.map(c => ({ t: c.t, label: c.label })))
      .toEqual([{ t: 1.5, label: 'Самбар 1' }, { t: 2, label: 'Самбар 2' }]);
  });

  it('stop() нь Blob (fallback зам) ба бүлгүүдийг буцаана', async () => {
    const r = new Recorder(source);
    await r.start({ audio: false });
    r.mark('Самбар 1');
    const out = await r.stop();
    expect(out.blob).toBeInstanceOf(Blob);
    expect(out.chapters).toHaveLength(1);
    expect(r.recording).toBe(false);
    expect(r.mr.calls).toContain('stop');
  });

  it('файлын handle өгвөл диск рүү бичиж, blob үүсгэхгүй', async () => {
    const written = [];
    const handle = {
      name: 'lesson.mp4',
      async createWritable() {
        return { write: async c => written.push(c), close: async () => written.push('closed') };
      },
    };
    const r = new Recorder(source);
    await r.start({ audio: false, fileHandle: handle });
    r.mr.ondataavailable?.({ data: new Blob(['abc'], { type: 'video/mp4' }) });
    const out = await r.stop();
    expect(out.blob).toBeUndefined();
    expect(out.handle).toBe(handle);
    expect(written.length).toBeGreaterThan(0);
  });

  it('микрофонгүй ч бичлэг эхэлнэ (micError тэмдэглэгдэнэ)', async () => {
    navigator.mediaDevices.getUserMedia = vi.fn(async () => { throw new Error('no mic'); });
    const r = new Recorder(source);
    const res = await r.start({ audio: true });
    expect(res.ok).toBe(true);
    expect(res.mic).toBe(false);
    expect(r.micError).toBeTruthy();
  });
});
