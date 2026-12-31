"""E/F ангиллын (9–12-р анги) аймаг, дүүргийн олимпиадын хичээлүүдийн нийтлэг загвар.

Бодлого бүр = 2 самбар: «нөхцөл» (бодлого + зураг + санаа) ба «бодолт» (албан бодолтын товчлол + хариу).
`check()` нь бичвэр самбарын контентын хүрээнээс (x ≤ XMAX + 20, y ≤ 800) гарсан эсэхийг шалгана.
"""
from district import *

YMAX = 800


def cond_board(bid, code, title, text, idea, notes, minutes=5, author=None, fig=(), maxw=None, size=18, idea_y=None):
    """Бодлогын нөхцөл + (зураг) + «Санаа:». idea — мөрүүдийн жагсаалт."""
    st, y = statement(f'Бодлого {code}.', text, maxw=maxw, size=size, author=author)
    steps = [{'header': f'Бодлого {code} · {title}'}, *st, *fig]
    if idea:
        iy = idea_y or y + 40
        steps += [pause(800), pen('orange', 'bold'), w('Санаа:', 400, iy, 19),
                  pen('black'), ls(idea, 530, iy, 18, 48)]
    return {'id': bid, 'title': f'{code} · нөхцөл', 'minutes': minutes, 'notes': notes, 'steps': steps}


def sol_board(bid, code, chunks, ans, notes, minutes=15, fig=(), x=380, y=255, lh=46, size=18, title=None,
              ans_x=None, header=None):
    """Бодолт: chunks — мөрүүдийн бүлгүүд (бүлэг хооронд түр зогсолт); бүлгийн эхний мөр '#'-ээр эхэлбэл ногоон гарчиг."""
    steps = [{'header': header or f'{code} · Бодолт'}, *fig]
    for i, ch in enumerate(chunks):
        if i:
            steps.append(pause(700))
        for row in ch:
            if row.startswith('#'):
                steps += [pen('green', 'bold'), w(row[1:].strip(), x, y, size), pen('black')]
            elif row:
                steps += [pen('black'), w(row, x + 20, y, size)]
            y += lh
        y += 8
    if ans:
        steps += [pause(600), *answer(ans, ans_x or x + 20, y + 20, 22)]
    return {'id': bid, 'title': title or f'{code} · бодолт', 'minutes': minutes, 'notes': notes, 'steps': steps}


def summary_board(bid, rows, homework=(), minutes=5, notes=''):
    steps = [{'header': 'Дүгнэлт'}, pen('green', 'bold'), w('Хариу ба санаа:', 360, 240, 19),
             pen('black'), ls(rows, 380, 300, 17, 46)]
    if homework:
        y = 300 + 46 * len(rows) + 40
        steps += [pause(1000), pen('orange', 'bold'), w('Нэмэлт дасгал:', 360, y, 20),
                  pen('black'), ls(list(homework), 380, y + 60, 17, 46)]
    return {'id': bid, 'title': 'Дүгнэлт', 'minutes': minutes, 'notes': notes, 'steps': steps}


def intro_board(cat, grades, problems, olymp, date, notes, n_score=7):
    st = intro(cat, grades, problems, n_score=n_score, olymp=olymp, date=date)
    return {'id': 1, 'title': 'Танилцуулга', 'minutes': 5, 'notes': notes, 'steps': st}


def _extent(step):
    if 'write' in step:
        x, y = step['at']
        return [(x + width(step['write'], step['size']), y)]
    if 'lines' in step:
        x, y = step['at']
        return [(x + width(t, step['size']), y + i * step['lh']) for i, t in enumerate(step['lines'])]
    if 'line' in step:
        return [tuple(p) for p in step['line']]
    return []


def check(boards, xmax=XMAX + 20, ymax=YMAX):
    bad = []
    for b in boards:
        for s in b['steps']:
            for x, y in _extent(s):
                if x > xmax or y > ymax:
                    bad.append((b['id'], b['title'], round(x), round(y), (s.get('write') or str(s.get('lines', ''))[:40])))
    for row in bad:
        print('  ХҮРЭЭНЭЭС ГАРСАН:', row)
    return not bad


def save_ef(week, cat, grades, topic, parts, boards, year, olymp, src):
    ok = check(boards)
    save_district(week, lesson(week, cat, grades, topic, parts, boards, year=year, olymp=olymp, sources=src))
    print(f'week{week:02d}: {len(boards)} самбар', 'OK' if ok else '— ХҮРЭЭ ШАЛГА')


# ── Геометрийн туслах (зургийн координат тооцоолох) ───────────────────────
def foot(p, a, b):
    """p цэгээс ab шулуунд буулгасан перпендикулярын суурь."""
    ax, ay = a; bx, by = b; px, py = p
    dx, dy = bx - ax, by - ay
    t = ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)
    return (ax + t * dx, ay + t * dy)


def reflect(p, a, b):
    f = foot(p, a, b)
    return (2 * f[0] - p[0], 2 * f[1] - p[1])


def circumcenter(a, b, c):
    ax, ay = a; bx, by = b; cx, cy = c
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax**2 + ay**2) * (by - cy) + (bx**2 + by**2) * (cy - ay) + (cx**2 + cy**2) * (ay - by)) / d
    uy = ((ax**2 + ay**2) * (cx - bx) + (bx**2 + by**2) * (ax - cx) + (cx**2 + cy**2) * (bx - ax)) / d
    return (ux, uy)


def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def mid(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def second_on_circle(p, d, o, r):
    """p цэгээс d чиглэлд гарсан шулуун (o, r) тойргийг p-ээс өөр цэгт огтлох цэг (p тойрог дээр)."""
    dx, dy = d
    n = dx * dx + dy * dy
    t = -2 * ((p[0] - o[0]) * dx + (p[1] - o[1]) * dy) / n
    return (p[0] + t * dx, p[1] + t * dy)


def line_cross(a, b, c, d):
    """ab ба cd шулуунуудын огтлолцол."""
    x1, y1 = a; x2, y2 = b; x3, y3 = c; x4, y4 = d
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    px = ((x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)) / den
    py = ((x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)) / den
    return (px, py)


def fit(pts, box):
    """Математик координат (y дээш) → самбарын координат, box = (x0, y0, x1, y1) дотор багтаана."""
    xs = [p[0] for p in pts.values()]; ys = [p[1] for p in pts.values()]
    x0, y0, x1, y1 = box
    s = min((x1 - x0) / (max(xs) - min(xs)), (y1 - y0) / (max(ys) - min(ys)))
    ox = x0 + ((x1 - x0) - s * (max(xs) - min(xs))) / 2
    oy = y0 + ((y1 - y0) - s * (max(ys) - min(ys))) / 2
    return {k: (ox + (p[0] - min(xs)) * s, oy + (max(ys) - p[1]) * s) for k, p in pts.items()}, s


def dot(p, r=5):
    return {'dot': [round(p[0], 1), round(p[1], 1), r]}


def labels(P, spec, s=17):
    """spec = {нэр: (dx, dy)} — P[нэр] цэгийн шошго."""
    return [label(k, P[k], dx, dy, s) for k, (dx, dy) in spec.items()]


def circles_meet(o1, r1, o2, r2):
    """Хоёр тойргийн огтлолцлын хоёр цэг."""
    d = dist(o1, o2)
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(max(r1 * r1 - a * a, 0))
    mx, my = o1[0] + a * (o2[0] - o1[0]) / d, o1[1] + a * (o2[1] - o1[1]) / d
    return ((mx + h * (o2[1] - o1[1]) / d, my - h * (o2[0] - o1[0]) / d),
            (mx - h * (o2[1] - o1[1]) / d, my + h * (o2[0] - o1[0]) / d))


# ── E6/F6 (ММО-62): зайтай домино ба 4 өнгө ───────────────────────────
def piece(x, y, cell, vertical=False):
    """Хоёр хар квадрат + хоёр холбох хэрчим (дүрс)."""
    dx, dy = (0, 2 * cell) if vertical else (2 * cell, 0)
    out = [pen('black', 'bold')]
    for ox, oy in ((0, 0), (dx, dy)):
        out += hatch(x + ox, y + oy, x + ox + cell, y + oy + cell, 5)
        out.append(poly((x + ox, y + oy), (x + ox + cell, y + oy), (x + ox + cell, y + oy + cell), (x + ox, y + oy + cell)))
    if vertical:
        out += [line((x, y + cell), (x, y + 2 * cell)), line((x + cell, y + cell), (x + cell, y + 2 * cell))]
    else:
        out += [line((x + cell, y), (x + 2 * cell, y)), line((x + cell, y + cell), (x + 2 * cell, y + cell))]
    return out


def color_grid(x0, y0, rows, cols, cell):
    """4 өнгөөр: (мөрийн тэгш сондгой, баганын тэгш сондгой)."""
    names = {(0, 0): ('red', 'у'), (0, 1): ('green', 'н'), (1, 0): ('blue', 'х'), (1, 1): ('orange', 'ш')}
    out = []
    for r in range(rows):
        for c in range(cols):
            col, ch = names[(r % 2, c % 2)]
            out += [pen(col, 'bold'), cw(ch, x0 + c * cell + cell / 2, y0 + r * cell + cell / 2 - 11, 15)]
    out.append(pen('gray'))
    for r in range(rows + 1):
        out.append(line((x0, y0 + r * cell), (x0 + cols * cell, y0 + r * cell)))
    for c in range(cols + 1):
        out.append(line((x0 + c * cell, y0), (x0 + c * cell, y0 + rows * cell)))
    return out


# ── ММО-58 E2/F1: шатрын хөлөг, 2 × 2 квадрат, хүү, шатлал зам ───────────
def chess(x0, y0, n, cell, pawns=(), path=None):
    out = [pen('gray')]
    for r in range(n):
        for c in range(n):
            if (r + c) % 2:
                out += hatch(x0 + c * cell, y0 + r * cell, x0 + (c + 1) * cell, y0 + (r + 1) * cell, 10)
    out.append(pen('black'))
    out.append(poly((x0, y0), (x0 + n * cell, y0), (x0 + n * cell, y0 + n * cell), (x0, y0 + n * cell)))
    out += [pen('blue', 'bold')]
    for i in range(0, n + 1, 2):
        out += [line((x0 + i * cell, y0), (x0 + i * cell, y0 + n * cell)), line((x0, y0 + i * cell), (x0 + n * cell, y0 + i * cell))]
    for r, c in pawns:
        out += [pen('black', 'bold'), circle(x0 + (c + .5) * cell, y0 + (r + .5) * cell, cell * .28)]
    if path:
        out += [pen('red', 'bold'), line(*[(x0 + c * cell, y0 + r * cell) for r, c in path])]
    return out
