#!/usr/bin/env python3
"""Унших текстийн хэсэг бүр (цэг/таслалаар) дууны хэддүгээр секундэд эхлэхийг олно (`cue` тавихад).
Ажиллуулах: python3 scripts/audio-align.py <хичээл.json> <самбар> <audio-silence-ийн гаралт.json>
Завсар бүрийг тэмдэг бүртэй дарааллаар тааруулна: хэсгийн урт ≈ үсгийн тоо, цэг дээр урт завсар."""
import json, re, sys

def align(text, dur, gaps):
    chunks = re.findall(r'[^.,?!:]+[.,?!:]+', text)
    chunks = [c.strip() for c in chunks]
    speech = dur - sum(g['len'] for g in gaps if g['len'] > .2)
    k = speech / sum(len(c) for c in chunks)          # сек/үсэг (завсаргүй)
    inner = [g for g in gaps if g['start'] > .3 and g['end'] < dur - .3]
    INF = 1e9
    # best[i][j] — i-р хэсгийн төгсгөл = j-р завсар
    n, m = len(chunks), len(inner)
    best = [[INF] * m for _ in range(n)]; prev = [[-1] * m for _ in range(n)]
    def cost(c, a, b):
        e = len(c) * k + .12 * (len(c) < 12)
        return ((b - a - e) / (.12 + .22 * e)) ** 2
    def gapcost(c, g):
        want = .5 if c[-1] in '.?!' else .28
        return max(0, want - g['len']) * 6
    for i in range(n - 1):
        for j in range(m):
            g = inner[j]
            for p in ([-1] if i == 0 else range(j)):
                base = 0 if p < 0 else best[i - 1][p]
                if base >= INF: continue
                a = 0 if p < 0 else inner[p]['end']
                # ашиглаагүй урт завсрыг шийтгэнэ
                skip = sum(max(0, inner[q]['len'] - .25) * 8 for q in range(p + 1, j))
                v = base + cost(chunks[i], a, g['start']) + gapcost(chunks[i], g) + skip
                if v < best[i][j]: best[i][j], prev[i][j] = v, p
    end = gaps[-1]['start'] if gaps and gaps[-1]['end'] > dur - .3 else dur
    j = min(range(m), key=lambda q: best[n - 2][q] + cost(chunks[-1], inner[q]['end'], end) + sum(max(0, inner[r]['len'] - .25) * 8 for r in range(q + 1, m)))
    cuts = []
    for i in range(n - 2, -1, -1): cuts.append(j); j = prev[i][j]
    cuts.reverse()
    out, a = [], 0
    for i, c in enumerate(chunks):
        b = inner[cuts[i]]['start'] if i < n - 1 else end
        out.append({'start': round(a, 2), 'end': round(b, 2), 'expect': round(len(c) * k, 2), 'gap': inner[cuts[i]]['len'] if i < n - 1 else 0, 'text': c})
        a = inner[cuts[i]]['end'] if i < n - 1 else end
    return out

if __name__ == '__main__':
    lesson, board, gj = sys.argv[1:4]
    b = next(x for x in json.load(open(lesson))['boards'] if x['id'] == int(board))
    g = json.load(open(gj))
    print(f"самбар {board}: {g['duration']} сек")
    for r in align(b['audioText'], g['duration'], g['gaps']):
        d, e = r['end'] - r['start'], r['expect']
        flag = ' ??' if not .6 < d / e < 1.6 and abs(d - e) > .35 else ''
        print(f"{r['start']:6.2f}-{r['end']:6.2f} ({d:.1f}/{e:.1f}) g{r['gap']:.2f} {r['text']}{flag}")
