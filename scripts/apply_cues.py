#!/usr/bin/env python3
"""Бэлэн самбарыг дууны цагтай холбоно: scripts/cues/<курс>-weekNN.txt → public/lessons/<курс>/weekNN.json

Ажиллуулах: python3 scripts/apply_cues.py olympiad-beginner/week01
Аль хэдийн cue-тэй самбарыг алгасна (алхмын дугаар нь cue-гүй эх самбарынх). gen_*.py дахин ажиллуулбал үүнийг бас дахин ажиллуулна.

Файлын бүтэц (| — тусгаарлагч, цаг — дууны секунд):
  # 3 [max=6] [show=4,6]   самбарын дугаар (max — зурах дээд хурд, анхдагч 3×; show — бичилгүй,
                      эхнээс нь шууд харуулах алхмууд: жишээ бодлогын өгүүлбэр.
                      Мөрийн @-аар таслаж цаг өгсөн хэсэг нь бичигдсэн хэвээр)
  9.06 11             11-р алхам 9.06 сек-д эхэлнэ
  10.5 14.1           14-р алхмын (lines/dots) 1-р мөр/цэг (0-ээс)
  15.2 14.1@⇒         мөрийн «⇒»-ээс цаашхи хэсэг (@@ — сүүлийн тохиолдол); write алхамд 7@=
  11.6 7[9]           хүснэгтийн 9-р нүд
Цаггүй алхам өмнөхөө дагана. Ижил цагтай нь нэг хэсэг болно. Хэсгүүд цагаар эрэмбэлэгдэнэ; үзэг (pen) автоматаар сэргэнэ."""
import json, re, sys
from pathlib import Path
from ma1b import width

ROOT = Path(__file__).resolve().parent.parent

def parse(text):
    out, cur = {}, None
    for ln in text.splitlines():
        if not ln.strip() or ln.startswith('//'): continue
        m = re.match(r'# (\d+)(?: max=(\d+))?(?: show=([\d,]+))?$', ln.strip())
        if m:
            cur = out[int(m[1])] = {'max': m[2] and int(m[2]), 'show': set(m[3].split(',')) if m[3] else set(), 'cues': {}}; continue
        for e in ln.split(' | '):
            t, key = e.strip().split(' ', 1)
            assert key not in cur['cues'], f'давхардсан: {key}'
            cur['cues'][key] = float(t)
    return out

def pieces(key, text, x, y, size, cues):
    """Мөрийг @-тэмдгүүдээр хуваана → [(key, write алхам)]"""
    cuts = [(0, key)]
    for k in cues:
        if k.startswith(key + '@'):
            sub = k[len(key) + 1:]
            i = text.rfind(sub[1:]) if sub.startswith('@') else text.find(sub)
            assert i > 0, f'олдсонгүй: {k!r} ← {text!r}'
            cuts.append((i, k))
    cuts.sort()
    res = []
    for n, (i, k) in enumerate(cuts):
        t = text[i:cuts[n + 1][0] if n + 1 < len(cuts) else None]
        body = t.strip()
        pre = text[:i + len(t) - len(t.lstrip())]
        if body: res.append((k, {'write': body, 'at': [round(x + (width(pre, size) if pre else 0), 1), y], 'size': size}))
    return res

def units(steps, cues):
    """Алхам → [(key, үзэг, алхам)]; үзэг = (өнгө, өргөн)"""
    pen = ('black', None)
    for i, s in enumerate(steps):
        k = str(i)
        if 'pen' in s: pen = (s['pen'], s.get('width')); continue
        if 'pause' in s: continue
        if 'header' in s:
            yield k, None, s; pen = (s.get('color', 'orange'), 'bold')
        elif 'lines' in s:
            size = s.get('size', 16); lh = s.get('lh') or size * 2.6
            for j, t in enumerate(s['lines']):
                for kk, st in pieces(f'{k}.{j}', t, s['at'][0], s['at'][1] + j * lh, size, cues):
                    yield (k if kk == f'{k}.0' and k in cues else kk), pen, st
        elif 'write' in s and any(c.startswith(k + '@') for c in cues):
            assert not s.get('boxed') and not s.get('underline'), k
            for kk, st in pieces(k, s['write'], *s['at'], s.get('size', 16), cues): yield kk, pen, st
        elif 'dots' in s and any(c.startswith(k + '.') for c in cues):
            for j, d in enumerate(s['dots']): yield f'{k}.{j}', pen, {'dot': d}
        elif 'grid' in s and any(c.startswith(k + '[') for c in cues):
            g = s['grid']; (x0, y0), (cw, ch), size = g['at'], g['cell'], g.get('size', 16)
            yield k, pen, {'grid': {**g, 'labels': []}}
            for j, t in enumerate(g['labels']):  # байрлал нь plan.js grid-ийн шошготой ижил
                if t: yield f'{k}[{j}]', pen, {'write': t, 'size': size, 'at': [
                    round(x0 + j % g['cols'] * cw + (cw - len(t) * .8 * size) / 2, 1), round(y0 + j // g['cols'] * ch + ch / 2 + size * .55, 1)]}
        else: yield k, pen, s

def apply(board, spec):
    cues = spec['cues']; used = set(); groups = [(0.0, [])]
    show = spec['show']; seen = set()
    for key, pen, step in units(board['steps'], cues):
        if (base := re.match(r'\d+', key)[0]) in show and '@' not in key:   # шууд харагдах: цаггүй, самбарын эхэнд
            assert key not in cues and pen, f'show ба цаг давхцсан: {key}'
            seen.add(base); groups[0][1].append((pen, {**step, 'sticky': True})); continue
        if key in cues: used.add(key); groups.append((cues[key], []))
        groups[-1][1].append((pen, step))
    assert used == set(cues), f"самбар {board['id']}: хэрэглэгдээгүй {set(cues) - used}"
    assert seen == show, f"самбар {board['id']}: show олдсонгүй {show - seen}"
    groups.sort(key=lambda g: g[0])
    out, cur, last = [], None, 0.0
    for t, items in groups:
        for n, (pen, step) in enumerate(items):
            if pen is None: cur = None
            elif pen != cur:
                out.append({'pen': pen[0], **({'width': pen[1]} if pen[1] else {})}); cur = pen
            if n == 0 and t != last: step = {**step, 'cue': t}; last = t
            out.append(step)
    board['steps'] = out
    if spec['max']: board['cueMax'] = spec['max']

if __name__ == '__main__':
    for path in sys.argv[1:]:
        f = ROOT / 'public/lessons' / f'{path}.json'
        lesson = json.loads(f.read_text(encoding='utf-8'))
        specs = parse((ROOT / 'scripts/cues' / (path.replace('/', '-') + '.txt')).read_text(encoding='utf-8'))
        for b in lesson['boards']:
            if b['id'] not in specs: continue
            if any('cue' in s for s in b['steps']): print(f"{path}#{b['id']}: аль хэдийн cue-тэй — алгаслаа"); continue
            apply(b, specs[b['id']])
        f.write_text(json.dumps(lesson, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
        print('✓', path)
