"""6-р ангийн математик (program 24) курсын тохиргоо ба туслах зургууд (gen_g6_weekNN.py).

`ma1b.py`-ийн бүх функц (build, lim, curve, ...) энэ курсэд тохируулагдсан байдлаар ашиглагдана.
Нэр томьёо: «зохиомол тоо», «хуваагч», «цээжээр бодох», «параллель»; хувьсагчид «б» хэрэглэхгүй.
"""
import datetime
import math

import ma1b
from ma1b import *  # noqa: F401,F403

ma1b.configure(
    course='math-grade6', label='6-р ангийн математик', program=24, start=datetime.date(2026, 9, 1),
    topics_file='g6_topics.json', full_title='6-р ангийн математик', gen_prefix='gen_g6_',
    hours_tex='5 цаг (2 хэсэг)',
    source_tex='Ерөнхий боловсролын 6-р ангийн математикийн хөтөлбөр (curriculum program 24',
    sources={'program24': 'ЕБС-ийн 6-р ангийн математикийн хөтөлбөр (curriculum program 24)'},
)
wdate = ma1b.wdate


def numline(x0, y, lo, hi, u=60, s=15, labels=None, color='black'):
    """Тоон шулуун: lo..hi бүхэл тоонд зураас, x0 нь lo-гийн байрлал. Буцаах: (алхмууд, X(v) функц)."""
    X = lambda v: x0 + (v - lo) * u
    out = [pen(color), *sarrow(X(lo) - 30, y, X(hi) + 40, y, 10)]
    for v in range(lo, hi + 1):
        out.append(line((X(v), y - 9), (X(v), y + 9)))
        if labels is None or v in labels:
            out.append(cw(str(v), X(v), y + 30, s))
    return out, X


def hop(X, y, a, b, color='red', h=None, label=None, s=15):
    """Тоон шулуун дээр a-аас b рүү нуман сум (+/− алхам)."""
    xa, xb = X(a), X(b)
    h = h or min(70, 18 + abs(xb - xa) * 0.25)
    mid = (xa + xb) / 2
    pts = [(xa + (xb - xa) * t, y - 12 - h * 4 * t * (1 - t)) for t in [i / 16 for i in range(17)]]
    d = 1 if xb > xa else -1
    out = [pen(color), line(*pts), line((xb - d * 11, y - 26), (xb, y - 12), (xb - d * 3, y - 30))]
    if label:
        out.append(cw(label, mid, y - 12 - h - 18, s))
    return out


def fracbar(x, y, wbar, hbar, n, k, color='blue'):
    """Бутархайн тууз: n тэнцүү хэсэг, эхний k-г будна."""
    out = [pen('black'), {'box': [x, y, x + wbar, y + hbar]}]
    for i in range(1, n):
        out.append(line((x + wbar * i / n, y), (x + wbar * i / n, y + hbar)))
    out.append(pen(color))
    for i in range(k):
        for j in range(1, 6):
            xx = x + wbar * i / n + wbar / n * j / 6
            out.append(line((xx, y + 4), (xx, y + hbar - 4)))
    return out + [pen('black')]


def pie(cx, cy, r, n, k, color='orange'):
    """Дугуйг n тэнцүү хэсэгт хувааж, k хэсгийг будна."""
    out = [pen('black'), circle(cx, cy, r)]
    for i in range(n):
        a = math.radians(90 - 360 * i / n)
        out.append(line((cx, cy), (cx + r * math.cos(a), cy - r * math.sin(a))))
    out.append(pen(color))
    m = max(5, 48 // n)  # хэсгийн өнцөгт пропорциональ нягт
    for i in range(k):
        for j in range(1, m):
            a = math.radians(90 - 360 * (i + j / m) / n)
            out.append(line((cx, cy), (cx + r * 0.92 * math.cos(a), cy - r * 0.92 * math.sin(a))))
    return out + [pen('black')]


def column(x, y, rows, op, result, s=24, gap=None):
    """Баганаар бодох: таслалыг нэг босоо шугамд (баруун тийш тэгшилсэн)."""
    gap = gap or 2.3 * s
    wmax = max(width(r, s) for r in rows + [result])
    out = [pen('black')]
    for i, r in enumerate(rows):
        out.append(w(r, x + wmax - width(r, s), y + i * gap, s))
    ly = y + gap * (len(rows) - 1) + 0.6 * s
    out += [w(op, x - 44, y + gap * (len(rows) - 1) - gap / 2 + 0.3 * s, s), line((x - 10, ly), (x + wmax + 10, ly)),
            pen('red', 'bold'), w(result, x + wmax - width(result, s), ly + 1.8 * s, s)]
    return out


def task_list(items, x=360, y=260, gap=100, s=18):
    """Бие даалт / гэрийн даалгаврын жагсаалт: [(шошго, текст)]."""
    out = []
    for i, (lab, txt) in enumerate(items):
        yy = y + i * gap
        out += [pen('green', 'bold'), w(lab, x, yy, s), pen('black'), w(txt, x + 70 + (10 if '*' in lab else 0), yy, s), pause(500)]
    return out


def summary(ideas, hw, hw_title='Гэрийн даалгавар:'):
    """Дүгнэлтийн самбарын алхмууд: гол санаа + гэрийн даалгавар."""
    return [{'header': 'Дүгнэлт ба гэрийн даалгавар'},
            pen('green', 'bold'), w('Гол санаа:', 360, 235, 18),
            pen('black'), ls([f'{i + 1}.   {t}' for i, t in enumerate(ideas)], 380, 290, 17, 46),
            pause(1200),
            pen('orange', 'bold'), w(hw_title, 360, 300 + 46 * len(ideas) + 40, 20),
            pen('black'), ls(hw, 380, 300 + 46 * len(ideas) + 95, 17, 50)]


def parts2(t1, t2):
    return [{'id': 1, 'title': f'1-р хэсэг · {t1}', 'boards': [1, 2, 3, 4, 5]},
            {'id': 2, 'title': f'2-р хэсэг · {t2}', 'boards': [6, 7, 8, 9, 10]}]


def coord(ox, oy, xmin, xmax, ymin, ymax, u=45, s=14, grid=True):
    """Тор бүхий координатын хавтгай. Буцаах: (алхмууд, P(x, y) → дэлгэцийн цэг)."""
    P = lambda x, y: (ox + u * x, oy - u * y)
    out = []
    if grid:
        out.append(pen('gray'))
        for x in range(xmin, xmax + 1):
            if x:
                out.append(line(P(x, ymin), P(x, ymax)))
        for y in range(ymin, ymax + 1):
            if y:
                out.append(line(P(xmin, y), P(xmax, y)))
    out += [pen('black'), *sarrow(*P(xmin - 0.4, 0), *P(xmax + 0.7, 0), 10), *sarrow(*P(0, ymin - 0.4), *P(0, ymax + 0.7), 10),
            w('х', P(xmax + 0.6, 0)[0], oy + 26, 15), w('у', ox + 10, P(0, ymax + 0.6)[1] + 6, 15)]
    for x in range(xmin, xmax + 1):
        if x:
            out.append(cw(str(x), P(x, 0)[0], oy + 22, s))
    for y in range(ymin, ymax + 1):
        if y:
            out.append(cw(str(y), ox - 20, P(0, y)[1] - 6, s))
    out.append(cw('0', ox + 14 if ymin < 0 else ox - 14, oy + 22, s))  # сөрөг у байвал «-1»-тэй давхцахгүй
    return out, P


def pt(P, x, y, label=None, color='red', dx=14, dy=-12, s=16):
    """Координатын хавтгай дээр цэг ба шошго."""
    X, Y = P(x, y)
    out = [pen(color, 'bold'), {'dot': [X, Y, 7]}]
    if label:
        out.append(w(label, X + dx, Y + dy, s))
    return out + [pen('black')]
