"""Самбарын хичээлийн JSON үүсгэгчдийн нийтлэг функцууд (gen_weekNN.py).

Координат нь самбарын CSS px (хүрээ x 250–1850, y 60–960; контент x ≥ 360, y ≤ ~790).
`w`/`ls`-ийн `y` нь суурь шугам, `size` нь жижиг үсгийн өндөр. Нэг тэмдэгт ≈ 0.9·size px өргөн.
"""
import datetime
import json
import math
from pathlib import Path

LESSONS = Path(__file__).resolve().parent.parent / 'public/lessons'
PROGRAM_52_START = datetime.date(2026, 9, 30)  # 1-р долоо хоногийн огноо


def week_date(week):
    return (PROGRAM_52_START + datetime.timedelta(days=7 * (week - 1))).strftime('%Y.%m.%d')


def pen(color, width=None):
    return {'pen': color, **({'width': width} if width else {})}


def w(text, x, y, size=16, **kw):
    return {'write': text, 'at': [round(x), round(y)], 'size': size, **kw}


def cue(sec, step):
    """Алхмыг самбарын дууны `sec` секундэд эхлүүлнэ (src/narration.js cueWarp)."""
    return {**step, 'cue': sec}


def show(step):
    """Алхмыг бичилгүй, самбарын эхнээс шууд харуулна (жишээ бодлогын өгүүлбэр)."""
    return {**step, 'sticky': True}


def said(x, y, size, *parts):
    """Нэг мөрийг хэсэгчлэн, хэлэх мөчид нь бичнэ: parts = (сек, текст), …; сек = None бол шууд харагдана"""
    from ma1b import width
    out, done = [], ''
    for sec, text in parts:
        body = text.lstrip(' ')
        lead = text[:len(text) - len(body)]
        step = w(body, x + (width(done + lead, size) if done + lead else 0), y, size)
        out.append(show(step) if sec is None else cue(sec, step))
        done += text
    return out


def said_grid(sec, at, cols, rows, cell, size, cells):
    """Хүснэгт: зураас `sec`-д, нүднүүд cells = [(сек эсвэл None, 'текст'), …] (мөр мөрөөр); None — өмнөхийн араас."""
    (x0, y0), (cw_, ch) = at, cell
    out = [cue(sec, {'grid': {'at': list(at), 'cols': cols, 'rows': rows, 'cell': list(cell), 'size': size, 'labels': []}})]
    for i, (t, text) in enumerate(cells):  # байрлал нь plan.js grid-ийн шошготой ижил
        x, y = x0 + i % cols * cw_ + (cw_ - len(text) * .8 * size) / 2, y0 + i // cols * ch + ch / 2 + size * .55
        out.append(w(text, x, y, size) if t is None else cue(t, w(text, x, y, size)))
    return out


def ls(lines, x, y, size=16, lh=40):
    return {'lines': lines, 'at': [round(x), round(y)], 'size': size, 'lh': lh}


def pause(ms):
    return {'pause': ms}


def cw(text, cx, cy, s=16):
    """Төв нь (cx, cy) байхаар бичнэ (тоо, богино шошго)."""
    return w(text, cx - len(text) * 0.45 * s, cy + 0.75 * s, s)


def line(*pts):
    return {'line': [[round(x, 1), round(y, 1)] for x, y in pts]}


def poly(*pts):
    """Битүү олон өнцөгт (гурвалжин, дөрвөн өнцөгт)."""
    return line(*pts, pts[0])


def arc_pts(cx, cy, r, a0, a1, n=16, ry=None):
    """Дэлгэцийн координатад нум: өнцөг градусаар, 0° = баруун, 90° = дээш (цагийн зүүний эсрэг)."""
    ry = r if ry is None else ry
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy - ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def arc(cx, cy, r, a0, a1, n=16, ry=None):
    return line(*arc_pts(cx, cy, r, a0, a1, n, ry))


def circle(cx, cy, r):
    return {'ellipse': [round(cx, 1), round(cy, 1), r, r]}


def angle_at(p, a, b, r=26):
    """p оройд pa, pb цацрагуудын хоорондох өнцгийн тэмдэг (нум)."""
    t1 = math.degrees(math.atan2(-(a[1] - p[1]), a[0] - p[0]))
    t2 = math.degrees(math.atan2(-(b[1] - p[1]), b[0] - p[0]))
    d = (t2 - t1) % 360
    if d > 180:
        t1, d = t2, 360 - d
    return arc(p[0], p[1], r, t1, t1 + d)


def label(text, p, dx=0, dy=0, s=16):
    """Цэгийн шошго: цэгээс (dx, dy) зайд төвлөрүүлж бичнэ."""
    return cw(text, p[0] + dx, p[1] + dy, s)


def tick(p, q, n=1, size=8):
    """pq хэрчмийн дунд тэнцүү хэрчмийн тэмдэг (n зураас)."""
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    out = []
    for k in range(n):
        off = (k - (n - 1) / 2) * 6
        cx, cy = mx + ux * off, my + uy * off
        out.append(line((cx - nx * size, cy - ny * size), (cx + nx * size, cy + ny * size)))
    return out


def tree(nodes, edges, primes=(), s=18, mark='red'):
    """Мод: nodes = {түлхүүр: (текст, cx, cy)}, edges = [(эцэг, хүү)]; primes-ийг дугуйлна."""
    steps = [pen('black')]
    for t, cx, cy in nodes.values():
        steps.append(cw(t, cx, cy, s))
    for a, b in edges:
        (_, x0, y0), (_, x1, y1) = nodes[a], nodes[b]
        steps.append(line((x0, y0 + 17), (x1, y1 - 17)))
    if primes:
        steps.append(pen(mark))
        for key in primes:
            _, cx, cy = nodes[key]
            steps.append(circle(cx + 2, cy, 18))
        steps.append(pen('black'))
    return steps


def problem(label_text, x, y, lines, size=16, lh=40, gap=None, color='green'):
    """«Жишээ N.» шошго + бодлогын мөрүүд (шошгоны доор)."""
    return [pen(color, 'bold'), w(label_text, x, y, 18), pen('black'),
            ls(lines, x, y + (gap or 50), size, lh)]


def opening(week, title, date):
    """1-р самбарын эхлэл: огноо + цэнхэр том гарчиг."""
    return [pen('black'), w(date, 1500, 135, 18), pause(500),
            pen('blue', 'bold'), w(f'{week}-р долоо хоног:  {title}', 360, 140, 26, underline=True),
            pause(900)]


def save(week, lesson, course='olympiad-beginner', label='Олимпиад анхан шат'):
    lesson.setdefault('version', 1)  # lesson schema хувилбар (schema-гүй хуучин файл = v1)
    out = LESSONS / f'{course}/week{week:02d}.json'
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():  # дахин үүсгэхэд унших текст, дууны холбоос алдагдахгүй
        old = {b['id']: b for b in json.loads(out.read_text(encoding='utf-8'))['boards']}
        for b in lesson['boards']:
            for k in ('audio', 'audioText'):
                if k in old.get(b['id'], {}):
                    b.setdefault(k, old[b['id']][k])
    out.write_text(json.dumps(lesson, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    idx_path = LESSONS / 'index.json'
    path = f'{course}/week{week:02d}'
    title = lesson.get('title') or f'{label} · {week}-р долоо хоног'
    # Хэд хэдэн үүсгэгч зэрэг ажиллахад index.json алдагдахгүйн тулд түгжээ (flock)
    import fcntl
    with open(idx_path.with_suffix('.json.lock'), 'w') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        idx = json.loads(idx_path.read_text(encoding='utf-8'))
        idx = [e for e in idx if e['path'] != path] + [{'path': path, 'title': title}]
        idx.sort(key=lambda e: e['path'])
        idx_path.write_text('[\n' + ',\n'.join('  ' + json.dumps(e, ensure_ascii=False) for e in idx) + '\n]\n',
                            encoding='utf-8')
        fcntl.flock(lock, fcntl.LOCK_UN)
    print('wrote', out)


SOURCES = {
    'Г': 'С. А. Генкин, И. В. Итенберг, Д. В. Фомин — Ленинградын математикийн дугуйлан (materials/genkin-leningrad-circles.pdf)',
    'Б': 'И. Л. Бабинская — Математикийн олимпиадуудын бодлогууд, 1981 (materials/babinskaya/babinskaya-full.pdf)',
}


def lesson(week, title, parts, boards):
    return {'title': f'Олимпиад анхан шат · {week}-р долоо хоног · {title}', 'program': 52, 'week': week,
            'date': week_date(week), 'parts': parts, 'boards': boards, 'sources': SOURCES}


def frac(num, den, cx, ybar, s=18):
    """Бутархай: хүртвэр зураасны дээр, хуваарь доор, төв нь cx; ybar нь зураасны y.
    Зураасны урт ба байрлалыг plan.js бодит хэмжээгээр тооцно."""
    return [{'frac': [num, den], 'at': [round(cx), round(ybar)], 'size': s}]


def sarrow(x0, y0, x1, y1, head=12):
    """Шулуун сум (тоон шулуун, тэнхлэгт; {'arrow'} нь муруй)."""
    a = math.atan2(y1 - y0, x1 - x0)
    return [line((x0, y0), (x1, y1)),
            line((x1 - head * math.cos(a - 0.45), y1 - head * math.sin(a - 0.45)), (x1, y1),
                 (x1 - head * math.cos(a + 0.45), y1 - head * math.sin(a + 0.45)))]


def axes(ox, oy, left, right, up, down, labels=True):
    """Координатын тэнхлэг: (ox, oy) эх, шулуун сум бүхий x, y тэнхлэг."""
    out = [pen('black'), *sarrow(ox - left, oy, ox + right, oy, 10), *sarrow(ox, oy + down, ox, oy - up, 10)]
    if labels:
        out += [w('х', ox + right - 6, oy + 26, 15), w('у', ox + 10, oy - up + 12, 15)]
    return out


def gline(ox, oy, unit, m, c, x0, x1):
    """у = m·х + c шулуун (x0..x1 нь нэгжээр), самбарын координатад."""
    return line((ox + unit * x0, oy - unit * (m * x0 + c)), (ox + unit * x1, oy - unit * (m * x1 + c)))
