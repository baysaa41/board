// Самбарын дуу (narration, MP3): тоглуулах, зогсоох, хугацаа хэмжих, бичлэгт нэгтгэх.
// Нэг <audio> + нэг AudioContext-ийг бүх самбарт дахин ашиглана (createMediaElementSource нэг л удаа боломжтой).
// Графа: audio → gain → колонк;  audio → dest (бичлэгийн нэгтгэсэн дууны bus: Recorder-т `mix`-ээр өгнө).

export class Narrator {
  constructor() {
    this.audio = typeof Audio !== 'undefined' ? new Audio() : null;
    if (this.audio) this.audio.preload = 'auto';
    this.graph = null;
    this.monitor = true;
    this.started = false;
  }

  _graph() {
    if (!this.graph) {
      const Ctx = window.AudioContext || window.webkitAudioContext;
      const ctx = new Ctx();
      const src = ctx.createMediaElementSource(this.audio);
      const gain = ctx.createGain();
      const dest = ctx.createMediaStreamDestination();
      gain.gain.value = this.monitor ? 1 : 0;
      src.connect(gain);
      gain.connect(ctx.destination);
      src.connect(dest);
      this.graph = { ctx, src, gain, dest };
    }
    return this.graph;
  }

  /** Recorder-т өгөх нэгтгэсэн дууны bus: {ctx, dest} */
  get mix() {
    const { ctx, dest } = this._graph();
    return { ctx, dest };
  }

  /** Бичлэгийн үед колонкоор давхар сонсогдож микрофонд орохоос сэргийлж хаана. */
  setMonitor(on) {
    this.monitor = on;
    if (this.graph) this.graph.gain.gain.value = on ? 1 : 0;
  }

  /** @returns {Promise<number|null>} үргэлжлэх хугацаа (сек); ачаалж чадаагүй бол null */
  load(url) {
    const a = this.audio;
    if (!a) return Promise.resolve(null);
    this.started = false;
    return new Promise(resolve => {
      const done = v => { a.removeEventListener('loadedmetadata', ok); a.removeEventListener('error', bad); clearTimeout(t); resolve(v); };
      const ok = () => done(Number.isFinite(a.duration) ? a.duration : null);
      const bad = () => done(null);
      const t = setTimeout(() => done(Number.isFinite(a.duration) && a.duration > 0 ? a.duration : null), 5000);
      a.addEventListener('loadedmetadata', ok);
      a.addEventListener('error', bad);
      a.src = url;
      a.load();
    });
  }

  async play(from = 0) {
    const a = this.audio;
    if (!a || !a.src) return false;
    try {
      const { ctx } = this._graph();
      if (ctx.state === 'suspended') await ctx.resume();
      a.currentTime = from;
      await a.play();
      this.started = true;
      return true;
    } catch (e) {
      console.warn('[narration] тоглуулж чадсангүй', e);
      return false;
    }
  }

  stop() {
    const a = this.audio;
    if (!a) return;
    a.pause();
    try { a.currentTime = 0; } catch { /* metadata байхгүй */ }
    this.started = false;
  }

  pause() { this.audio?.pause(); }
  resume() { if (this.started && this.audio && this.audio.paused && !this.audio.ended) this.audio.play().catch(() => {}); }

  get playing() { return !!this.audio && this.started && !this.audio.paused && !this.audio.ended; }
  get time() { return this.audio?.currentTime || 0; }

  /** Дуусахад үлдсэн мс (тоглоогүй/дууссан бол 0) */
  remainingMs() {
    const a = this.audio;
    if (!a || !this.started || a.ended || !Number.isFinite(a.duration)) return 0;
    return Math.max(0, (a.duration - a.currentTime) * 1000);
  }
}

/** Хичээлийн замаас (`promo/week05`) самбарын дууны URL: `/lessons/promo/audio/week05-board1.mp3` */
export function audioUrl(lessonPath, rel) {
  const dir = (lessonPath || '').split('/').slice(0, -1).join('/');
  return `/lessons/${dir ? dir + '/' : ''}${rel}`;
}

/** Зургийг дууны хугацаанд багтаах хурдны үржүүлэгч: зураг ≈ дууны 90%. Хязгаар 0.5…3. */
export function fitScale(drawSeconds, audioSeconds) {
  if (!(drawSeconds > 0) || !(audioSeconds > 0)) return 1;
  return Math.min(3, Math.max(0.5, drawSeconds / (audioSeconds * 0.9)));
}
