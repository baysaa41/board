"""Нийтлэг: зам, аргумент, дууны завсраар өгүүлбэр байрлуулах."""
import importlib.util, json, os, sys, tempfile
from pathlib import Path
R = Path(__file__).resolve().parents[4]
W = Path(os.environ.get('BV_WORK') or Path(tempfile.gettempdir()) / f'board-voice-{os.getuid()}')
for d in ('gaps', 'gapsold', 'oldmp3', 'pcm', 'sync'): (W / d).mkdir(parents=True, exist_ok=True)

def args():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    if not a: sys.exit('Хэрэглээ: <курс>/weekNN [самбар …]')
    return a[0], {int(x) for x in a[1:]}

def lesson(p): return json.loads((R / f'public/lessons/{p}.json').read_text(encoding='utf-8'))
def save(p, j): (R / f'public/lessons/{p}.json').write_text(json.dumps(j, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
def boards(p, ids): return [b for b in lesson(p)['boards'] if not ids or b['id'] in ids]
def key(p, n): return f"{p.replace('/', '-')}-{n}"
def gaps(p, n, d='gaps'): return json.loads((W / d / f'{key(p, n)}.json').read_text())

def drafts(p):
    """Ноорогийн текст: {самбар: текст}"""
    import re
    for f in sorted((R / 'scripts').glob('audio-texts*.md')):
        m = re.search(rf'(?ms)^## {re.escape(p)}\b[^\n]*\n(.*?)(?=^## |\Z)', f.read_text(encoding='utf-8'))
        if m: return f.name, {int(n): t.strip() for n, t in re.findall(r'(?ms)^### (\d+)\.[^\n]*\n+(.*?)(?=^### |\Z)', m[1])}
    return None, {}

def align(text, g):
    s = importlib.util.spec_from_file_location('al', R / 'scripts/audio-align.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m.align(text, g['duration'], g['gaps'])

def steps(b):
    """Алхмын жагсаалт. Дараалсан 3+ нэг мөртэй зураасыг (хүснэгтийн нүд, зураас) «20–35 line ×16» гэж нэгтгэнэ."""
    out = []
    for i, s in enumerate(b['steps']):
        k = next((x for x in ('pen', 'pause', 'header', 'lines', 'write', 'grid', 'dots', 'box', 'line', 'ellipse', 'dot', 'image') if x in s), '?')
        if k in ('pen', 'pause'): continue
        v = s.get(k, s)
        if k == 'grid': v = [v.get('cols'), v.get('rows'), v.get('at'), ' '.join(map(str, v.get('labels') or []))]
        if k == 'line' and len(v) > 2: v = [v[0], '..', v[-1]]
        t = f"{i} {k} {json.dumps(v, ensure_ascii=False)[:600]}{' ' + str(s['at']) if k in ('write', 'lines') and 'at' in s else ''}{' boxed' if s.get('boxed') else ''}"
        if k == 'line' and out and out[-1][0] == 'line': out[-1][1].append((i, t))
        else: out.append((k, [(i, t)]))
    for k, g in out:
        if len(g) > 3: yield f"{g[0][1]} … {g[-1][1]} (×{len(g)})"
        else: yield from (t for _, t in g)
