// Зураасыг Excalidraw-ийн freedraw элемент болгож, updateScene()-ээр хөдөлгөөнтэй зурна.
// Хулгана дуурайхгүй тул тасрахгүй, байрлал нь яг таарна.
// Элемент үүсгэх цэвэр функцууд нь `elements.js`-д (тест/экспортод тусдаа).
import { CaptureUpdateAction } from '@excalidraw/excalidraw';
import { planBoard } from './plan.js';
import { IMAGE_FADE_MS, buildBoardElements, filesFor, freedraw, imageElement, isDrawable, keysFor, resample, slotSpeed, slotWait, strokeSpeed } from './elements.js';
import { TimelineRenderer } from './timeline.js';
import { cueWarp, fitScale } from '../narration.js';

const sleep = ms => new Promise(r => setTimeout(r, ms));
// Далд tab-д requestAnimationFrame зогсдог тул setTimeout-оор үргэлжлүүлнэ
const frame = () => new Promise(r => (document.hidden ? setTimeout(r, 16) : requestAnimationFrame(r)));

export class BoardPlayer {
  /**
   * @param api excalidrawAPI
   * @param opts.speed зурах хурд, px/сек (1× үед)
   * @param opts.gap зураас хоорондын завсар, мс (1× үед)
   */
  constructor(api, { speed = 900, gap = 47 } = {}) {
    this.api = api;
    this.base = { speed, gap };
    this.rate = 1;
    this.fit = 1; // самбарын дууны хугацаанд багтаах үржүүлэгч (narration)
    this.state = 'idle'; // idle | playing | paused
    this.token = 0;
    this.onChange = () => {};
  }

  setRate(rate) { this.rate = rate; }

  /** Хэрэглэгчийн хурд × дууны хугацаанд багтаах үржүүлэгч */
  get speedUp() { return this.rate * this.fit; }

  // Дууссан зураасны объектуудыг дахин үүсгэхгүй (Excalidraw хэлбэрийг нь cache-лдэг);
  // зөвхөн бичигдэж буй зураас кадр бүрд шинэ хувилбараар солигдоно.
  _set(elements) {
    // зураг (QR г.м.) байвал файлыг нь эхлээд бүртгэнэ (нэг удаа)
    this.files ??= new Set();
    const files = Object.values(filesFor(elements, this.files));
    if (files.length) { this.api.addFiles?.(files); files.forEach(f => this.files.add(f.id)); }
    this.api.updateScene({ elements, captureUpdate: CaptureUpdateAction.NEVER });
  }

  _emit(extra = {}) { this.onChange({ state: this.state, ...extra }); }

  clear() {
    this.stop();
    this._set([]);
  }

  /** Хадгалсан элементийн жагсаалтыг буцааж тавина (буцаах ↶). */
  restore(elements) {
    this.stop();
    this._set(elements || []);
    this._emit({ progress: 1 });
  }

  /** Самбарыг хөдөлгөөнгүйгээр шууд харуулна. */
  show(board, lesson) {
    this.stop();
    this._set(buildBoardElements(board, lesson));
    this._emit({ board: board.id, progress: 1 });
  }

  stop() {
    this.token++;
    this.state = 'idle';
    this._emit();
  }

  pause() { if (this.state === 'playing') { this.state = 'paused'; this._emit(); } }
  resume() { if (this.state === 'paused') { this.state = 'playing'; this._emit(); } }
  toggle() { this.state === 'paused' ? this.resume() : this.pause(); }

  async _waitWhilePaused(token) {
    while (this.state === 'paused' && token === this.token) await sleep(50);
    return token === this.token;
  }

  /** Самбарыг арчаад гараар бичиж байгаа мэт хөдөлгөөнтэй зурна. */
  async play(board, lesson, { fitSeconds = null, clock = null } = {}) {
    const probe = fitSeconds ? new TimelineRenderer(board, lesson, this.base) : null;
    // `cue` тэмдэгтэй самбар: дууны цагаар явна (цагийн шугамаар зурна)
    if (probe?.cued) return this.playTimeline(board, lesson, 0, { fitSeconds, clock });
    this.stop();
    const token = ++this.token;
    // дуутай самбар: зургийн нийт хугацааг дууны хугацаанд (≈90%) багтаана
    this.fit = probe ? fitScale(probe.total, fitSeconds) : 1;
    this.state = 'playing';
    const items = planBoard(board, lesson);
    const total = items.length;
    // Самбарын JSON-оос хурд/завсрыг дарж болно (жижиг/нягт самбарт хэрэгтэй)
    const baseSpeed = board.speed ?? this.base.speed;
    const gap = board.gap ?? this.base.gap;
    const keys = keysFor(items.filter(isDrawable).length);
    let k = 0;
    // Огнооны (sticky) зураасууд арилгалгүй, шууд харагдана; бусад нь хөдөлгөөнтэй зурагдана
    const done = [];
    {
      let sd = board.id * 1000, kk = 0;
      for (const it of items) {
        if (!isDrawable(it)) continue;
        const s0 = ++sd, key0 = keys[kk++];
        if (it.kind === 'image') continue;
        if (it.sticky) done.push(freedraw(resample(it.points), it.color, it.width, s0, key0, 1));
      }
    }
    let seed = board.id * 1000;
    this._set([...done]);
    this._emit({ board: board.id, progress: 0 });

    for (let i = 0; i < items.length; i++) {
      if (!(await this._waitWhilePaused(token))) return false;
      const it = items[i];
      if (it.kind === 'pause') {
        let left = it.ms / this.speedUp;
        while (left > 0) {
          await sleep(Math.min(50, left));
          left -= 50;
          if (!(await this._waitWhilePaused(token))) return false;
        }
        continue;
      }
      if (it.kind === 'image') {
        // fade-in: тунгалагаас бүрэн харагдах хүртэл (түр зогсоох/хурдыг дагана)
        const s = ++seed, key = keys[k++], id = `img-${board.id}-${k}`;
        const base = imageElement(it, s, key, id);
        let v = 1, el = 0, last = performance.now();
        while (el < IMAGE_FADE_MS) {
          await frame();
          if (!(await this._waitWhilePaused(token))) return false;
          const now = performance.now();
          el += Math.min(document.hidden ? 1000 : 64, now - last) * this.speedUp;
          last = now;
          const op = Math.max(1, Math.min(100, Math.round((el / IMAGE_FADE_MS) * 100)));
          this._set([...done, { ...base, opacity: op, version: ++v, versionNonce: s + v }]);
        }
        done.push({ ...base, opacity: 100, version: ++v, versionNonce: s + v });
        this._set([...done]);
        this._emit({ board: board.id, progress: (i + 1) / total });
        await sleep(gap / this.speedUp);
        continue;
      }
      const pts = resample(it.points);
      // урт зураас хэт удаан болохгүй (board.maxStrokeSeconds, анхдагч 8 сек)
      let speed = strokeSpeed(pts.length, baseSpeed, board.maxStrokeSeconds);
      // `time` үүр: зурах = үүрийн 60% (дээд тал нь 0.6 сек), үлдсэн хугацаа хүлээнэ (gap-ийн оронд)
      if (it.slot) speed = slotSpeed(pts.length, it.slot);
      const s = ++seed, key = keys[k++];
      if (it.sticky) continue; // аль хэдийн харагдаж байгаа
      let version = 1;
      let shown = 1, carry = 0, last = performance.now();
      while (shown < pts.length) {
        await frame();
        if (!(await this._waitWhilePaused(token))) return false;
        const now = performance.now();
        // харагдаж байхад кадрын үсрэлтийг хязгаарлана; далд tab-д бодит хугацаагаар явна
        const dt = Math.min(document.hidden ? 1000 : 64, now - last);
        last = now;
        // 3px алхамтай тул нэг кадрт нэмэх цэгийн тоо = хурд × хугацаа / 3
        carry += (speed * this.speedUp * dt) / 1000 / 3;
        const add = Math.floor(carry);
        if (add === 0) continue;
        carry -= add;
        shown = Math.min(pts.length, shown + add);
        this._set([...done, freedraw(pts.slice(0, Math.max(2, shown)), it.color, it.width, s, key, ++version)]);
      }
      done.push(freedraw(pts, it.color, it.width, s, key, ++version));
      this._set(done);
      this._emit({ board: board.id, progress: (i + 1) / total });
      await sleep((it.slot ? slotWait(it.slot) : gap) / this.speedUp);
    }
    if (token !== this.token) return false;
    this.state = 'idle';
    this._emit({ board: board.id, progress: 1, finished: true });
    return true;
  }

  // ---- Replay (сурагчийн горим): цагийн шугамтай, гулсуураар шилжүүлж болно ----
  _timeline(board, lesson) {
    if (!this.tl || this.tl.boardId !== board.id || this.tlLesson !== lesson) {
      this.tl = new TimelineRenderer(board, lesson, this.base);
      this.tlLesson = lesson;
      this.tlTime = 0;
    }
    return this.tl;
  }

  /** Одоогийн цаг, нийт хугацаа (секунд, 1× хурд) */
  get time() { return this.tlTime || 0; }

  /** Зургийн t секундэд тохирох дууны секунд */
  audioTime(t) { return this.tl?.warp ? this.tl.warp.toAudio(t) : t / (this.fit || 1); }

  /** Самбарыг t секундэд шилжүүлнэ (тоглуулж байгаа/зогссон/дууссан үед ч). */
  seek(board, lesson, t) {
    const tl = this._timeline(board, lesson);
    this.tlTime = Math.max(0, Math.min(tl.total, t));
    this.audioPos = this.audioTime(this.tlTime);
    this._set(tl.at(this.tlTime));
    this._emit({ board: board.id, time: this.tlTime, total: tl.total, progress: tl.total ? this.tlTime / tl.total : 1 });
  }

  /**
   * Самбарыг `from` секундээс эхлэн цагийн шугамаар тоглуулна. Тоглож байх үед `seek()`-ээр
   * шилжүүлж болно. @returns true — дуустал тоглосон
   */
  async playTimeline(board, lesson, from = 0, { fitSeconds = null, clock = null } = {}) {
    this.stop();
    const token = ++this.token;
    const tl = new TimelineRenderer(board, lesson, this.base);
    this.fit = fitSeconds ? fitScale(tl.total, fitSeconds) : 1;
    this.tl = tl;
    this.tlLesson = lesson;
    this.tlTime = Math.max(0, Math.min(tl.total, from));
    // `cue`: зургийн цаг = warp(дууны цаг). `clock()` — дууны одоогийн секунд (тоглоогүй бол null → өөрийн цагаар)
    tl.warp = fitSeconds && tl.cued ? cueWarp(tl, fitSeconds) : null;
    this.audioPos = this.audioTime(this.tlTime);
    this.state = 'playing';
    this._set(tl.at(this.tlTime));
    this._emit({ board: board.id, time: this.tlTime, total: tl.total, progress: tl.total ? this.tlTime / tl.total : 1 });
    let last = performance.now();
    while (this.tlTime < tl.total) {
      await frame();
      if (!(await this._waitWhilePaused(token))) return false;
      const now = performance.now();
      const dt = Math.min(document.hidden ? 1000 : 64, now - last);
      last = now;
      // түр зогссон үед `last`-ыг шинэчилнэ (үргэлжлүүлэхэд үсрэлт гарахгүй)
      if (this.state === 'paused') continue;
      if (tl.warp) {
        const heard = clock?.() ?? null;
        if (heard === null) this.audioPos += (dt / 1000) * this.rate;
        // жижиг хоцролтод зураас ухрахгүй (дууг хүлээнэ); их зөрвөл (шилжүүлсэн) шууд тааруулна
        else if (heard > this.audioPos || this.audioPos - heard > 0.3) this.audioPos = heard;
        this.tlTime = tl.warp.toDraw(this.audioPos);
      } else this.tlTime = Math.min(tl.total, this.tlTime + (dt / 1000) * this.speedUp);
      this._set(tl.at(this.tlTime));
      this._emit({ board: board.id, time: this.tlTime, total: tl.total, progress: this.tlTime / tl.total });
    }
    if (token !== this.token) return false;
    this.state = 'idle';
    this._emit({ board: board.id, time: tl.total, total: tl.total, progress: 1, finished: true });
    return true;
  }
}
