// Самбарын 16:9 хэсгийг (VIEW) + микрофоныг видео болгон бичнэ. OBS шаардлагагүй.
// Excalidraw-ийн static canvas-аас VIEW тэгш өнцөгтийг гаралтын canvas руу кадр бүр хуулна,
// тиймээс удирдлагын товч, тэмдэглэл, браузерын хэсгүүд бичлэгт орохгүй.
//
// Боломжууд: түр зогсоох/үргэлжлүүлэх, микрофон сонгох, түвшний хэмжилт, чанарын тохиргоо,
//   бүлэг тэмдэглэгээ (mark), File System Access-аар chunk-уудыг шууд диск рүү бичих.

const DEFAULTS = { width: 1920, height: 1080, fps: 30, videoBitsPerSecond: 6_000_000, audioBitsPerSecond: 128_000 };

function pickMime() {
  const candidates = [
    'video/mp4;codecs=avc1.640028,mp4a.40.2',
    'video/mp4;codecs=avc1.42E01E,mp4a.40.2',
    'video/mp4',
    'video/webm;codecs=vp9,opus',
    'video/webm;codecs=vp8,opus',
    'video/webm',
  ];
  return candidates.find(m => window.MediaRecorder?.isTypeSupported?.(m)) || '';
}

/** Микрофонуудын жагсаалт (нэр нь зөвхөн зөвшөөрлийн дараа харагдана). */
export async function listMicrophones() {
  try {
    const devices = await navigator.mediaDevices?.enumerateDevices?.() || [];
    return devices.filter(d => d.kind === 'audioinput').map((d, i) => ({
      deviceId: d.deviceId,
      label: d.label || `Микрофон ${i + 1}`,
    }));
  } catch {
    return [];
  }
}

export class Recorder {
  /**
   * @param getSource () => { canvas, rect: {x, y, w, h} } — rect нь canvas-ын пикселээр
   * @param background самбарын дэвсгэр өнгө
   */
  constructor(getSource, background = '#ffffff') {
    this.getSource = getSource;
    this.background = background;
    this.recording = false;
    this.paused = false;
    this.chapters = [];
    this.bytes = 0;
    this.micError = null;
  }

  // ---- цаг (pause-ыг хассан) ----
  get elapsed() {
    if (!this.recording) return this.finishedMs || 0;
    const now = Date.now();
    const paused = this.paused && this.pausedAt ? now - this.pausedAt : 0;
    return now - this.startedAt - (this.pausedMs || 0) - paused;
  }

  /** Микрофоны түвшин 0..1 (индикаторт) */
  level() {
    const analyser = this.analyser;
    if (!analyser) return 0;
    const buf = this.levelBuf || (this.levelBuf = new Uint8Array(analyser.fftSize));
    analyser.getByteTimeDomainData(buf);
    let sum = 0;
    for (const v of buf) { const x = (v - 128) / 128; sum += x * x; }
    return Math.min(1, Math.sqrt(sum / buf.length) * 3);
  }

  async start({ audio = true, deviceId = null, fileHandle = null, mix = null, ...quality } = {}) {
    if (this.recording) return { ok: false, reason: 'already-recording' };
    const { width, height, fps, videoBitsPerSecond, audioBitsPerSecond } = { ...DEFAULTS, ...quality };
    this.chapters = [];
    this.bytes = 0;
    this.micError = null;
    this.pausedMs = 0;
    this.finishedMs = 0;

    this.out = document.createElement('canvas');
    this.out.width = width;
    this.out.height = height;
    this.ctx = this.out.getContext('2d');

    const copy = () => {
      if (!this.recording) return;
      this.raf = requestAnimationFrame(copy);
      if (this.paused || !this.ctx) return; // түр зогссон үед кадр давхарлахгүй
      const { canvas, rect } = this.getSource();
      this.ctx.fillStyle = this.background;
      this.ctx.fillRect(0, 0, width, height);
      if (canvas) this.ctx.drawImage(canvas, rect.x, rect.y, rect.w, rect.h, 0, 0, width, height);
    };

    let video = null;
    try {
      video = this.out.captureStream?.(fps) || null;
    } catch { /* canvas API байхгүй орчин (тест) */ }
    const tracks = [...(video?.getVideoTracks?.() || [])];

    if (audio && navigator.mediaDevices?.getUserMedia) {
      try {
        this.mic = await navigator.mediaDevices.getUserMedia({
          audio: {
            deviceId: deviceId ? { exact: deviceId } : undefined,
            echoCancellation: true, noiseSuppression: true, autoGainControl: true,
          },
        });
        if (mix) {
          // микрофон + самбарын дуу (narration) НЭГ дуут урсгалд нэгтгэгдэнэ (MediaRecorder олон аудио трекийг сайн бичдэггүй)
          this.micSrc = mix.ctx.createMediaStreamSource(this.mic);
          this.micSrc.connect(mix.dest);
          this._attachAnalyser(this.mic, mix.ctx);
        } else {
          tracks.push(...this.mic.getAudioTracks());
          this._attachAnalyser(this.mic);
        }
      } catch (e) {
        console.warn('[recorder] microphone unavailable, recording without audio', e);
        this.micError = e;
      }
    }

    if (mix) tracks.push(...mix.dest.stream.getAudioTracks()); // нэгтгэсэн дуу (микрофон + narration)
    this.sharedCtx = !!mix;
    this.mime = pickMime();
    this.chunks = [];
    this.mr = new MediaRecorder(new MediaStream(tracks), {
      mimeType: this.mime || undefined,
      videoBitsPerSecond,
      audioBitsPerSecond,
    });
    this.writeQueue = Promise.resolve();
    this.fileHandle = fileHandle || null;
    if (fileHandle?.createWritable) {
      try {
        this.writable = await fileHandle.createWritable();
        this.fileName = fileHandle.name;
      } catch (e) {
        console.warn('[recorder] файл руу бичиж чадсангүй, санах ойд хадгална', e);
      }
    }
    this.mr.ondataavailable = e => {
      if (!e.data?.size) return;
      this.bytes += e.data.size;
      if (this.writable) {
        // chunk-уудыг дараалан бичнэ (зэрэгцээ бичих нь дараалал алдагдуулна)
        const chunk = e.data;
        this.writeQueue = this.writeQueue.then(() => this.writable.write(chunk)).catch(err => {
          console.warn('[recorder] диск рүү бичих алдаа', err);
          this.chunks.push(chunk); // нөөц: санах ойд үлдээж, татах боломжтой болгоно
        });
      } else {
        this.chunks.push(e.data);
      }
    };
    this.recording = true;
    this.startedAt = Date.now();
    copy();
    this.mr.start(1000);
    return { ok: true, mime: this.mime, mic: !!this.mic };
  }

  _attachAnalyser(stream, sharedCtx = null) {
    try {
      const Ctx = window.AudioContext || window.webkitAudioContext;
      if (!Ctx && !sharedCtx) return;
      this.audioCtx = sharedCtx || new Ctx();
      const src = this.audioCtx.createMediaStreamSource(stream);
      this.analyser = this.audioCtx.createAnalyser();
      this.analyser.fftSize = 1024;
      src.connect(this.analyser);
    } catch (e) {
      console.warn('[recorder] audio analyser unavailable', e);
    }
  }

  pause() {
    if (!this.recording || this.paused) return false;
    this.mr?.pause?.();
    this.paused = true;
    this.pausedAt = Date.now();
    return true;
  }

  resume() {
    if (!this.recording || !this.paused) return false;
    this.mr?.resume?.();
    this.pausedMs += Date.now() - this.pausedAt;
    this.pausedAt = null;
    this.paused = false;
    return true;
  }

  togglePause() { return this.paused ? this.resume() : this.pause(); }

  /** Бүлэг/цагийн тэмдэглэгээ (pause-ыг хассан секундээр). */
  mark(label, extra = {}) {
    if (!this.recording) return null;
    const mark = { t: this.elapsed / 1000, label, ...extra };
    this.chapters.push(mark);
    return mark;
  }

  /**
   * Бичлэгийг зогсооно.
   * @returns {Promise<{blob?: Blob, handle?: FileSystemFileHandle, size: number, mime: string, chapters: object[]}>}
   */
  stop() {
    if (!this.recording) {
      return Promise.resolve({ size: 0, mime: '', chapters: [] });
    }
    this.finishedMs = this.elapsed;
    return new Promise(resolve => {
      this.mr.onstop = async () => {
        this.recording = false;
        this.paused = false;
        cancelAnimationFrame(this.raf);
        this.mic?.getTracks().forEach(t => t.stop());
        try { this.micSrc?.disconnect(); } catch { /* аль хэдийн салсан */ }
        this.micSrc = null;
        if (!this.sharedCtx) this.audioCtx?.close?.().catch?.(() => {}); // нийтлэг ctx-ийг narration ашигладаг тул хаахгүй
        this.audioCtx = null;
        this.analyser = null;
        this.mic = null;
        const type = this.mr.mimeType || this.mime || 'video/webm';
        if (this.writable) {
          try {
            await this.writeQueue;
            await this.writable.close();
          } catch (e) {
            console.warn('[recorder] диск рүү бичихийг хааж чадсангүй', e);
          }
          const handle = this.fileHandle;
          this.writable = null;
          resolve({ handle, size: this.bytes, mime: type, chapters: this.chapters, seconds: this.finishedMs / 1000 });
        } else {
          resolve({ blob: new Blob(this.chunks, { type }), size: this.bytes, mime: type, chapters: this.chapters, seconds: this.finishedMs / 1000 });
        }
      };
      try {
        this.mr.stop();
      } catch (e) {
        this.recording = false;
        resolve({ size: 0, mime: '', chapters: [] });
      }
    });
  }
}

export function downloadBlob(blob, baseName) {
  const ext = blob.type.includes('mp4') ? 'mp4' : 'webm';
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `${baseName}.${ext}`;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 10_000);
}

/** Текст файлыг яг өгсөн нэрээр татна (өгөгдмөл нэмэлт хийхгүй) */
export function downloadText(text, fileName) {
  const url = URL.createObjectURL(new Blob([text], { type: 'text/plain;charset=utf-8' }));
  const a = document.createElement('a');
  a.href = url;
  a.download = fileName;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 10_000);
}
