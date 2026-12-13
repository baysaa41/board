// Самбарын хөдөлгөөнт «цагийн шугам»: t (секунд, 1× хурд) цэг дэх элементүүдийг тооцно.
// Replay (сурагчийн горим) — гулсуураар урагш/хойш шилжүүлэх, дундаас нь тоглуулахад ашиглана.
// player.js-ийн `play()`-тэй ижил хурд/завсар/seed/id тооцоолол — ингэснээр дүрс яг ижил.
import { planBoard } from './plan.js';
import { IMAGE_FADE_MS, freedraw, imageElement, isDrawable, keysFor, resample, slotDraw, slotWait, strokeSpeed } from './elements.js';

export class TimelineRenderer {
  /**
   * @param opts.speed зурах хурд px/сек (board.speed-ээр дарагдана)
   * @param opts.gap зураас хоорондын завсар мс (board.gap-аар дарагдана)
   */
  constructor(board, lesson, { speed = 900, gap = 47 } = {}) {
    const items = planBoard(board, lesson);
    const baseSpeed = board.speed ?? speed;
    const gapS = (board.gap ?? gap) / 1000;
    const count = items.filter(isDrawable).length;
    const keys = keysFor(count);
    this.boardId = board.id;
    this.strokes = [];
    let t = 0, k = 0, seed = board.id * 1000;
    for (const it of items) {
      if (it.kind === 'pause') { t += it.ms / 1000; continue; }
      if (it.kind === 'image') {                                              // зураг: шууд гарч ирнэ
        const s = ++seed;
        const fade = IMAGE_FADE_MS / 1000;                                    // fade-in
        this.strokes.push({ start: t, drawEnd: t + fade, full: imageElement(it, s, keys[k], `b${board.id}-${k}`), index: k, sticky: false, image: true, cue: it.cue });
        k++; t += fade + gapS; continue;
      }
      const pts = resample(it.points);
      let draw, wait = gapS;
      if (it.sticky) { draw = 0; wait = 0; }                                  // огноо: шууд харагдана
      else if (it.slot) { draw = slotDraw(it.slot) / 1000; wait = slotWait(it.slot) / 1000; } // `time` үүр
      else draw = (pts.length - 1) / (strokeSpeed(pts.length, baseSpeed, board.maxStrokeSeconds) / 3);
      const pps = draw > 0 ? (pts.length - 1) / draw : 1;                                   // цэг/сек (алхам 3px)
      const s = ++seed;
      this.strokes.push({
        start: t, drawEnd: t + draw, pps, pts, color: it.color, width: it.width, seed: s, key: keys[k],
        full: freedraw(pts, it.color, it.width, s, keys[k], 1, `b${board.id}-${k}`),
        index: k, sticky: !!it.sticky, cue: it.cue,
      });
      k++;
      t += draw + wait;
    }
    this.total = t;
    this.cueMax = board.cueMax; // энэ самбарын зурах дээд хурд (нягт хүснэгтэд)
    /** Дууны цагийн тэмдэгтэй (`cue`) самбар уу? */
    this.cued = this.strokes.some(s => s.cue !== undefined);
  }

  /** t секунд дэх элементүүд (дууссан зураасууд + бичигдэж буй нэг зураас). */
  at(t) {
    const x = Math.max(0, Math.min(this.total, t));
    const out = [];
    for (const st of this.strokes) {
      if (st.sticky) { out.push(st.full); continue; }                         // огноо: үргэлж харагдана
      if (st.start > x) continue;
      if (x >= st.drawEnd) { out.push(st.full); continue; }
      if (st.image) {                                                          // fade-in-ий дунд
        const op = Math.max(1, Math.round(((x - st.start) / (st.drawEnd - st.start)) * 100));
        out.push({ ...st.full, opacity: op, version: 2 + Math.floor(x * 60) });
        continue;
      }
      const shown = Math.min(st.pts.length, Math.max(2, 1 + Math.floor((x - st.start) * st.pps)));
      out.push(freedraw(st.pts.slice(0, shown), st.color, st.width, st.seed, st.key, 2 + Math.floor(x * 60), `b${this.boardId}-${st.index}`));
    }
    return out;
  }
}
