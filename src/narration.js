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

/**
 * `cue` тэмдэгтэй самбарын зураг ↔ дууны цагийн хувиргалт.
 * Тэмдэг бүр хэсэг эхлүүлнэ: тэр мөчийг хүлээж эхлээд, дараагийн тэмдэг хүртэл багтахаар хурдална (MIN…MAX×).
 * MAX-аар ч багтахгүй бол дараагийн хэсэг хоцорч эхэлнэ (зураас алгасахгүй).
 * @param tl TimelineRenderer ({strokes: [{start, drawEnd, sticky, cue}], total})
 * @returns {{segs, toDraw: (audio: number) => number, toAudio: (draw: number) => number}}
 */
export function cueWarp(tl, audioSeconds, { min = 0.8, max = tl.cueMax || 3, fill = 0.95 } = {}) {
  const groups = [];
  for (const s of tl.strokes) {
    if (s.sticky) continue;
    if (!groups.length || s.cue !== undefined) groups.push({ cue: s.cue ?? 0, d0: s.start, d1: s.drawEnd });
    else groups[groups.length - 1].d1 = s.drawEnd;
  }
  let free = 0;
  const segs = groups.map((g, i) => {
    const a0 = Math.max(g.cue, free);
    const room = ((groups[i + 1]?.cue ?? audioSeconds) - a0) * fill;
    const len = g.d1 - g.d0;
    const rate = room > 0 ? Math.min(max, Math.max(min, len / room)) : max;
    free = a0 + len / rate;
    return { ...g, a0, a1: free, rate, late: a0 - g.cue };
  });
  const toDraw = a => {
    let d = 0;
    for (const s of segs) {
      if (a < s.a0) return d;
      if (a < s.a1) return s.d0 + (a - s.a0) * s.rate;
      d = s.d1;
    }
    return tl.total;
  };
  const toAudio = d => {
    let a = 0;
    for (const s of segs) {
      if (d <= s.d0) return d <= 0 ? 0 : s.a0;
      if (d < s.d1) return s.a0 + (d - s.d0) / s.rate;
      a = s.a1;
    }
    return a;
  };
  return { segs, toDraw, toAudio };
}
