"""1–5-р ангийн математик (curriculum program 19–23): нийтлэг тохиргоо ба бага ангийн зургууд.

`gen_g<N>_weekNN.py` нь `from g<N> import *` хийнэ. Агуулгын дараалал, арга, нэр томьёо нь хөтөлбөр ба
сурах бичгийг (~/textbooks/<N>) дагана; жишээ, бодлого, зургийг шинээр зохионо (сурах бичгээс хуулахгүй).
"""
import datetime

import ma1b
from g6 import *  # noqa: F401,F403

PROGRAMS = {1: 19, 2: 20, 3: 21, 4: 22, 5: 23}


def setup(grade):
    p = PROGRAMS[grade]
    ma1b.configure(
        course=f'math-grade{grade}', label=f'{grade}-р ангийн математик', program=p,
        start=datetime.date(2026, 9, 1), topics_file=f'g{grade}_topics.json',
        full_title=f'{grade}-р ангийн математик', gen_prefix=f'gen_g{grade}_', hours_tex='2 хэсэг',
        source_tex=f'Ерөнхий боловсролын {grade}-р ангийн математикийн хөтөлбөр (curriculum program {p}',
        sources={f'program{p}': f'ЕБС-ийн {grade}-р ангийн математикийн хөтөлбөр (curriculum program {p})',
                 'textbook': f'Математик {grade}: ЕБС-ийн {grade}-р ангийн сурах бичиг (агуулгын дараалал, арга)'})


def wdate(week):
    return ma1b.wdate(week)


# ── Юмсын зураг: f(cx, cy, r) → алхмууд ──────────────────────────────────

def apple(cx, cy, r, color='red'):
    return [pen(color, 'medium'), circle(cx, cy + r * .1, r * .85),
            pen('green', 'medium'), line((cx, cy - r * .75), (cx + r * .15, cy - r * 1.2), (cx + r * .6, cy - r * 1.15), (cx + r * .1, cy - r * .9))]


def ball(cx, cy, r, color='blue'):
    return [pen(color, 'medium'), circle(cx, cy, r * .9), arc(cx, cy - r * .55, r * .95, 215, 325), arc(cx, cy + r * .55, r * .95, 35, 145)]


def star(cx, cy, r, color='orange'):
    p = [(cx + (r if i % 2 == 0 else r * .45) * math.sin(math.pi * i / 5),
          cy - (r if i % 2 == 0 else r * .45) * math.cos(math.pi * i / 5)) for i in range(10)]
    return [pen(color, 'medium'), poly(*p)]


def flower(cx, cy, r, color='purple'):
    out = [pen('orange', 'medium'), circle(cx, cy, r * .28), pen(color, 'medium')]
    for i in range(5):
        a = 2 * math.pi * i / 5 - math.pi / 2
        out.append(circle(cx + r * .62 * math.cos(a), cy + r * .62 * math.sin(a), r * .33))
    return out


def fish(cx, cy, r, color='blue'):
    return [pen(color, 'medium'), {'ellipse': [round(cx - r * .15, 1), round(cy, 1), round(r * .75, 1), round(r * .45, 1)]},
            poly((cx + r * .58, cy), (cx + r, cy - r * .42), (cx + r, cy + r * .42)), {'dot': [round(cx - r * .55), round(cy - r * .1), 3]}]


def pencil(cx, cy, r, color='green'):
    a, b = r * .22, r
    return [pen(color, 'medium'), line((cx - a, cy - b * .55), (cx, cy - b), (cx + a, cy - b * .55)),
            {'box': [round(cx - a), round(cy - b * .55), round(cx + a), round(cy + b)]}]


def mushroom(cx, cy, r, color='red'):
    return [pen(color, 'medium'), line(*arc_pts(cx, cy, r * .9, 0, 180, 14), (cx + r * .9, cy)),
            pen('black', 'medium'), line((cx - r * .25, cy), (cx - r * .3, cy + r * .85), (cx + r * .3, cy + r * .85), (cx + r * .25, cy))]


def cube(cx, cy, r, color='blue'):
    return [pen(color, 'medium'), {'box': [round(cx - r * .8), round(cy - r * .8), round(cx + r * .8), round(cy + r * .8)]}]


def disc(cx, cy, r, color='red'):
    """Тоолуур (өнгөлсөн дугуй)."""
    return [pen(color, 'medium'), circle(cx, cy, r * .85), circle(cx, cy, r * .5), {'dot': [round(cx), round(cy), 5]}]


def items(icon, n, x, y, r=28, gap=None, per=5, color=None, vgap=None):
    """n ширхэг зургийг мөр бүрт per-ээр байрлуулна; (x, y) нь эхнийх нь төв."""
    gap, out, kw = gap or r * 2.5, [], ({'color': color} if color else {})
    for i in range(n):
        out += icon(x + i % per * gap, y + i // per * (vgap or r * 2.7), r, **kw)
    return out


# ── Тооны загварууд ──────────────────────────────────────────────────────

def digit(text, cx, cy, s=60, color='black'):
    """Том цифр, төв нь (cx, cy)."""
    return [pen(color, 'bold'), w(str(text), cx - (ma1b.width(str(text), s) - .2 * s) / 2, cy + .75 * s, s)]


def sq(cx, cy, text='', a=56, color='blue', s=None, tc='black'):
    """Дөрвөлжин нүд; text хоосон бол сурагч нөхнө."""
    out = [pen(color, 'medium'), {'box': [round(cx - a / 2), round(cy - a / 2), round(cx + a / 2), round(cy + a / 2)]}]
    if not str(text):
        return out
    s = min(s or round(a * (.4 if len(str(text)) < 3 else .3)), int((a - 14) / (ma1b.width(str(text), 10) / 10 - .2)))
    return out + digit(text, cx, cy, s, tc)


def sqrow(vals, x, y, a=60, gap=None, color='blue', s=None):
    """Дараалсан нүднүүд: vals-ийн '' нь хоосон."""
    return [st for i, v in enumerate(vals) for st in sq(x + i * (gap or a * 1.25), y, v, a, color, s)]


def bond(cx, cy, whole, a, b, k=1.0, color='orange', down=True):
    """Тооны бүтэц: бүхэл → хоёр хэсэг ('' — хоосон нүд)."""
    d, e = (95 if down else -95) * k, 58 * k
    q, h = 56 * k, (28 if down else -28) * k
    return [pen('gray', 'medium'), line((cx, cy + h), (cx - e, cy + d - h)), line((cx, cy + h), (cx + e, cy + d - h)),
            *sq(cx, cy, whole, q, color), *sq(cx - e, cy + d, a, q, color), *sq(cx + e, cy + d, b, q, color)]


def tenframe(x, y, n, c=62, m=0, color='red', color2='blue'):
    """Арвын хүрээ 2×5: n улаан, дараа нь m цэнхэр тоолуур."""
    out = [pen('black', 'medium'), {'grid': {'at': [x, y], 'cols': 5, 'rows': 2, 'cell': [c, c], 'labels': []}}]
    for i in range(n + m):
        out += [pen(color if i < n else color2, 'bold'), circle(x + (i % 5 + .5) * c, y + (i // 5 + .5) * c, c * .3),
                circle(x + (i % 5 + .5) * c, y + (i // 5 + .5) * c, c * .14)]
    return out


def train(x, y, vals, cw_=108, h=66, colors=('blue', 'green', 'orange', 'purple')):
    """Галт тэрэг: зүтгүүр ба дугаартай вагонууд ('' — хоосон)."""
    out = [pen('red', 'medium'), {'box': [x, y - 20, x + 80, y + h]}, {'box': [x + 14, y - 58, x + 44, y - 20]},
           circle(x + 20, y + h + 14, 13), circle(x + 60, y + h + 14, 13)]
    for i, v in enumerate(vals):
        x0 = x + 98 + i * cw_
        out += [pen('gray', 'medium'), line((x0 - 18, y + h - 12), (x0, y + h - 12)), pen(colors[i % len(colors)], 'medium'),
                {'box': [x0, y, x0 + cw_ - 18, y + h]}, circle(x0 + 20, y + h + 14, 13), circle(x0 + cw_ - 38, y + h + 14, 13)]
        if str(v):
            out += digit(v, x0 + (cw_ - 18) / 2, y + h / 2, 25)
    return out


def numcard(y, n, icon, word, x=360, r=26, per=5, color=None):
    """Нэг тооны мөр: юмс → шоо → цифр → үг."""
    rows = (n - 1) // per + 1
    y0 = y - (rows - 1) * r * 1.35
    return [*items(icon, n, x + 30, y0, r, per=per, color=color), pause(400),
            *items(cube, n, x + 440, y - (rows - 1) * 25, 20, gap=48, per=5, vgap=50), pause(400),
            *digit(n, x + 810, y, 62, 'red'), pen('black', 'medium'), w(word, x + 960, y + 14, 26)]


def ask(text, y=790, x=380, s=22):
    s = min(s, int((1765 - x) / ma1b.width(str(text), 1)))
    return [pen('orange', 'bold'), w(text, x, y, s)]


def compare(cx, cy, a, b, sign='', q=78):
    """a □ b: sign хоосон бол сурагч тэмдгийг нөхнө."""
    return [*digit(a, cx - 1.4 * q, cy, round(q * .58)), *(digit(sign, cx, cy, round(q * .62), 'red') if sign else sq(cx, cy, '', q, 'orange')),
            *digit(b, cx + 1.4 * q, cy, round(q * .58))]


def pairs(icon1, n1, icon2, n2, x, y, r=30, gap=100, dy=130):
    """Хоёр мөр юмсыг хосолж шугамаар холбоно (аль нь олон бэ?)."""
    m = min(n1, n2)
    return [*items(icon1, n1, x, y, r, gap, per=10), *items(icon2, n2, x, y + dy, r, gap, per=10), pen('gray', 'medium'),
            *[line((x + i * gap, y + r * 1.15), (x + i * gap, y + dy - r * 1.3)) for i in range(m)]]


def bar2(x, y, a, b, c=62, color='red', color2='blue'):
    """Хоёр өнгийн шоон тууз a + b."""
    return [s for i in range(a + b) for s in sq(x + i * c, y, '', c - 6, color if i < a else color2)]


# ── Долоо хоног бичих товч хэлбэр ────────────────────────────────────────

def _t(s):
    """Энгийн текст → LaTeX."""
    for a, b in (('\\', ''), ('&', r'\&'), ('%', r'\%'), ('#', r'\#'), ('_', r'\_'), ('^', ''), ('<', '$<$'), ('>', '$>$'), ('□', r'$\square$'),
                 ('→', r'$\to$'), ('≈', r'$\approx$'), ('≤', r'$\le$'), ('≥', r'$\ge$'), ('△', r'$\triangle$'), ('○', r'$\circ$'), ('−', '$-$'), ('·', r'$\cdot$'), ('×', r'$\times$'), ('²', '$^2$'), ('³', '$^3$'), ('°', r'$^\circ$')):
        s = s.replace(a, b)
    return s


def _flat(xs):
    out = []
    for x in xs:
        out += _flat(x) if isinstance(x, list) else [x]
    return out


class Week:
    """W = Week(n, гарчиг, 1-р хэсэг, 2-р хэсэг); W.b(гарчиг, яриа, *алхмууд) × 9; W.end(санаа, даалгавар, хариу)."""

    def __init__(self, n, title, p1, p2):
        self.n, self.title, self.parts, self.boards = n, title, parts2(p1, p2), []

    def b(self, title, notes, *steps, m=7, short=None):
        i = len(self.boards) + 1
        flat = _flat(steps)
        head = ma_opening(self.n, self.title, wdate(self.n)) if i == 1 else [{'header': title}]
        self.boards.append({'id': i, 'title': 'Нээлт' if i == 1 else (short or title), 'full': _t(title), 'minutes': m, 'row': _t(title),
                            'tex': _t(notes), 'notes': notes, 'steps': head + flat})

    def end(self, ideas, hw, answers, extra=()):
        assert len(self.boards) == 9, f'{self.n}: {len(self.boards)} самбар'
        self.boards.append({'id': 10, 'title': 'Дүгнэлт', 'full': 'Дүгнэлт ба гэрийн даалгавар', 'minutes': 6, 'row': 'Гол санаа, гэрийн даалгавар',
                            'tex': _t('; '.join(ideas) + '.'), 'notes': 'Гол санаа: ' + '; '.join(ideas) + '. Гэрийн даалгаврын хариу (багшид): ' + answers,
                            'steps': summary(ideas, [f'Г{i + 1}.   {h}' for i, h in enumerate(hw)]) + list(extra)})
        ma1b.build(self.n, self.title, self.parts, self.boards,
                   homework_tex=r' \ '.join(rf'\textbf{{Г{i + 1}.}} ' + _t(h) for i, h in enumerate(hw)), answers_tex=_t(answers))


def t(text, x, y, s=24, c='black', b=False, **kw):
    """Текст: өнгө, зузаантай нь."""
    s = min(s, int((1765 - x) / ma1b.width(str(text), 1))) if x < 1600 and ma1b.width(str(text), 1) else s
    return [pen(c, 'bold' if b else 'medium'), w(text, x, y, s, **kw)]


def pic(x, y, names, vals, icon, r=32, gap=85, rh=120, lw=260, wd=1100, cols=None):
    """Пиктограмм: мөр бүрд нэр ба vals ширхэг дүрс."""
    n = len(names)
    return [pen('gray', 'medium'), {'box': [x, y, x + wd, y + rh * n]}, line((x + lw, y), (x + lw, y + rh * n)), *[line((x, y + rh * i), (x + wd, y + rh * i)) for i in range(1, n)],
            *[t(m, x + 25, y + rh * i + rh * .6, 32) for i, m in enumerate(names)],
            *[icon(x + lw + 65 + k * gap, y + rh * i + rh / 2, r, *([cols[i]] if cols else [])) for i, v in enumerate(vals) for k in range(v)]]


def eqs(rows, x=420, y=300, dx=480, dy=110, cols=3, s=32, c='black'):
    """Жишээнүүдийг cols баганаар байрлуулна."""
    s = min(s, int((dx - 45) / max(ma1b.width(e, 1) for e in rows)))
    return [pen(c, 'medium'), *[w(e, x + i % cols * dx, y + i // cols * dy, s) for i, e in enumerate(rows)]]


def rod(x, y, n=10, a=20, color='blue'):
    """Аравтын савх (босоо, n шоо)."""
    return [pen(color, 'medium'), {'box': [x, y, x + a, y + n * a]}, *[line((x, y + i * a), (x + a, y + i * a)) for i in range(1, n)]]


def rods(x, y, tens, ones, a=20, gap=None, crosst=0, crosso=0):
    """Аравт (цэнхэр савх) ба нэгж (улаан шоо, 5-аар багана). cross… — сүүлийн хэдийг хасаж зурах."""
    gap, out = gap or a * 1.8, []
    for i in range(tens):
        out += rod(round(x + i * gap), y, 10, a)
    xo = x + tens * gap + (a if tens else 0)
    pos = [(xo + i // 5 * a * 1.7, y + i % 5 * a * 1.7) for i in range(ones)]
    for px, py in pos:
        out += [pen('red', 'medium'), {'box': [round(px), round(py), round(px + a), round(py + a)]}]
    out.append(pen('black', 'bold'))
    out += [line((x + i * gap - 6, y + 10 * a + 6), (x + i * gap + a + 6, y - 6)) for i in range(tens - crosst, tens)]
    return out + [line((px - 5, py + a + 5), (px + a + 5, py - 5)) for px, py in pos[ones - crosso:] if crosso]


def pv(x, y, tens, ones, k=1.0, digits=True):
    """«аравт | нэгж» хүснэгт: савх, шоо, доор нь цифр."""
    c, h = 200 * k, 260 * k
    out = [pen('gray', 'medium'), {'box': [round(x), round(y), round(x + 2 * c), round(y + h + 120 * k)]}, line((x + c, y), (x + c, y + h + 120 * k)),
           line((x, y + 50 * k), (x + 2 * c, y + 50 * k)), line((x, y + h + 40 * k), (x + 2 * c, y + h + 40 * k)),
           pen('black', 'medium'), cw('аравт', x + c / 2, y + 22 * k, round(18 * k)), cw('нэгж', x + 1.5 * c, y + 22 * k, round(18 * k))]
    a = 18 * k
    for i in range(tens):
        out += rod(round(x + c / 2 - tens * a * .95 + i * a * 1.9 + a * .4), round(y + 72 * k), 10, round(a), 'blue')
    for i in range(ones):
        px, py = x + 1.5 * c - (a * 1.6 if ones > 5 else a * .5) + i // 5 * a * 2, y + 80 * k + i % 5 * a * 1.8
        out += [pen('red', 'medium'), {'box': [round(px), round(py), round(px + a), round(py + a)]}]
    if digits:
        out += digit(tens, x + c / 2, y + h + 80 * k, round(32 * k)) + digit(ones, x + 1.5 * c, y + h + 80 * k, round(32 * k), 'red')
    return out


def nl(x, y, lo, hi, u, s=20, step=1, labels=None, pts=(), hops=()):
    """Тоон шулуун; pts = [(v, өнгө)], hops = [(a, b, шошго)]; step — шошгоны алхам."""
    X = lambda v: x + (v - lo) * u
    out = [pen('black', 'medium'), *sarrow(X(lo) - 25, y, X(hi) + 40, y, 12)]
    for v in range(lo, hi + 1):
        big = (v - lo) % step == 0 if labels is None else v in labels
        out.append(line((X(v), y - (12 if big else 7)), (X(v), y + (12 if big else 7))))
        if big:
            out.append(cw(str(v), X(v), y + 34, s))
    for v, c in pts:
        out += [pen(c, 'bold'), circle(X(v), y, 12), circle(X(v), y, 5)]
    for a, b, lab in hops:
        out += hop(X, y, a, b, 'red' if b > a else 'purple', None if abs(b - a) * u < 300 else 90, lab, 20)
    return out


def chart100(x, y, c=58, blank=(), mark=None, lo=1, hi=100, s=17):
    """Зуугийн хүснэгт; blank — хоосон, mark = {тоо: өнгө}."""
    mark, rows = mark or {}, (hi - lo) // 10 + 1
    out = [pen('gray', 'thin'), {'grid': {'at': [x, y], 'cols': 10, 'rows': rows, 'cell': [c, round(c * .8)], 'labels': []}}]
    for v in range(lo, hi + 1):
        i = v - lo
        cx, cy = x + (i % 10 + .5) * c, y + (i // 10 + .5) * round(c * .8)
        if v in mark:
            out += [pen(mark[v], 'bold'), {'ellipse': [round(cx), round(cy), round(c * .42), round(c * .36)]}]
        if v not in blank:
            out += [pen('black', 'thin'), cw(str(v), cx, cy, s)]
    return out


def split(a, b, x, y, op, p, q, s=40, color='orange'):
    """a op b, b-г p ба q болгон салаалж задлах."""
    wa = ma1b.width(f'{a} {op} ', s)
    bx = x + wa + ma1b.width(str(b), s) / 2
    return [pen('black', 'bold'), w(f'{a} {op} {b}', x, y, s), pen(color, 'medium'), line((bx - 8, y + 18), (bx - 55, y + 62)), line((bx + 8, y + 18), (bx + 55, y + 62)),
            circle(bx - 62, y + 96, 34), circle(bx + 62, y + 96, 34), *digit(p, bx - 62, y + 96, 24), *digit(q, bx + 62, y + 96, 24)]


def clock(cx, cy, r, h=None, m=0, nums=True):
    """Цаг; h=None бол зүүгүй."""
    out = [pen('blue', 'bold'), circle(cx, cy, r), pen('black', 'medium')]
    for i in range(1, 13):
        a = math.radians(90 - 30 * i)
        if nums:
            out.append(cw(str(i), cx + r * .8 * math.cos(a), cy - r * .8 * math.sin(a), max(11, round(r * .13))))
        else:
            out.append(line((cx + r * .85 * math.cos(a), cy - r * .85 * math.sin(a)), (cx + r * .97 * math.cos(a), cy - r * .97 * math.sin(a))))
    if h is not None:
        ah, am = math.radians(90 - 30 * (h + m / 60)), math.radians(90 - 6 * m)
        out += [pen('red', 'bold'), *sarrow(cx, cy, cx + r * .42 * math.cos(ah), cy - r * .42 * math.sin(ah), 14),
                pen('black', 'bold'), *sarrow(cx, cy, cx + r * .63 * math.cos(am), cy - r * .63 * math.sin(am), 12)]
    return out


def money(x, y, v, k=1.0):
    """Мөнгөн дэвсгэрт (загвар)."""
    c = {1: 'orange', 5: 'red', 10: 'green', 20: 'orange', 50: 'gray', 100: 'purple', 500: 'green', 1000: 'blue'}.get(v, 'blue')
    return [pen(c, 'medium'), {'box': [round(x), round(y), round(x + 170 * k), round(y + 80 * k)]}, {'box': [round(x + 7 * k), round(y + 7 * k), round(x + 163 * k), round(y + 73 * k)]},
            *digit(f'{v} ₮', x + 85 * k, y + 40 * k, min(round(24 * k), int(140 * k / ma1b.width(f'{v} ₮', 1))), c)]


def ruler(x, y, n, u=60, start=0):
    """Шугам (см): 0..n."""
    out = [pen('orange', 'medium'), {'box': [x - 20, y, x + n * u + 20, y + 80]}, pen('black', 'thin')]
    for i in range(n * 2 + 1):
        out.append(line((x + i * u / 2, y), (x + i * u / 2, y + (26 if i % 2 == 0 else 14))))
    return out + [cw(str(i + start), x + i * u, y + 48, 17) for i in range(n + 1)]


def balance(cx, cy, tilt=0, k=1.0):
    """Тавган жинлүүр: tilt>0 — баруун тал хүнд. Тавгуудын төв: (cx∓190k, cy±tilt)."""
    L, d = 190 * k, tilt * k
    out = [pen('black', 'bold'), line((cx, cy), (cx - 50 * k, cy + 150 * k), (cx + 50 * k, cy + 150 * k), (cx, cy)), line((cx - L, cy - d), (cx + L, cy + d))]
    for s_, dd in ((-1, -d), (1, d)):
        out.append(line((cx + s_ * L - 75 * k, cy + dd - 6), (cx + s_ * L + 75 * k, cy + dd - 6)))
    return out


def jar(x, y, wd, h, level=.6, color='blue'):
    """Сав: level — усны түвшин (0..1); (x, y) — зүүн дээд өнцөг."""
    ly = y + h * (1 - level)
    out = [pen('black', 'bold'), line((x, y), (x, y + h), (x + wd, y + h), (x + wd, y))]
    if level:
        out += [pen(color, 'medium'), line((x + 4, ly), (x + wd - 4, ly)), *[line((x + 8, ly + i * 16), (x + wd - 8, ly + i * 16)) for i in range(1, int((h * level - 6) / 16) + 1)]]
    return out


def shape(kind, cx, cy, r, color='blue', fill=False):
    """tri, sq, circ, rect; fill — зураасаар будна."""
    out = [pen(color, 'bold')]
    if kind == 'circ':
        out.append(circle(cx, cy, r))
        rows = [(yy, math.sqrt(max(0, r * r - yy * yy))) for yy in range(-r + 8, r - 4, 11)]
    elif kind == 'tri':
        out.append(poly((cx, cy - r), (cx - r, cy + r * .8), (cx + r, cy + r * .8)))
        rows = [(yy, (yy + r) / (1.8 * r) * r) for yy in range(-r + 14, int(r * .8) - 4, 11)]
    else:
        hw = r * (1.5 if kind == 'rect' else .9)
        hh = r * (.8 if kind == 'rect' else .9)
        out.append({'box': [round(cx - hw), round(cy - hh), round(cx + hw), round(cy + hh)]})
        rows = [(yy, hw) for yy in range(int(-hh) + 9, int(hh) - 4, 11)]
    if fill:
        out += [pen(color, 'thin'), *[line((cx - ww + 5, cy + yy), (cx + ww - 5, cy + yy)) for yy, ww in rows if ww > 7]]
    return out


def tally(x, y, n, h=50, color='black'):
    """Тоолох зураас: тав тутам хөндлөн."""
    out, gx = [pen(color, 'bold')], x
    for i in range(n):
        k = i % 5
        out.append(line((gx + k * 15, y), (gx + k * 15, y + h)) if k < 4 else line((gx - 10, y + h * .8), (gx + 56, y + h * .2)))
        if k == 4:
            gx += 90
    return out


def table(x, y, cells, cw_=(200,), ch=70, s=22, head=True, c='gray'):
    """Хүснэгт: cells — мөрүүд; cw_ — багана бүрийн өргөн. '' — хоосон."""
    n = len(cells[0])
    ws = list(cw_) + [cw_[-1]] * (n - len(cw_))
    xs = [x + sum(ws[:i]) for i in range(n + 1)]
    out = [pen(c, 'medium'), {'box': [x, y, xs[-1], y + ch * len(cells)]}, *[line((x, y + ch * i), (xs[-1], y + ch * i)) for i in range(1, len(cells))],
           *[line((q, y), (q, y + ch * len(cells))) for q in xs[1:-1]]]
    for r, row in enumerate(cells):
        for i, v in enumerate(row):
            if str(v):
                z = min(s, int((ws[i] - 24) / ma1b.width(str(v), 1)))
                tw = ma1b.width(str(v), z) - .2 * z
                out += [pen('blue' if head and r == 0 else 'black', 'medium'), w(str(v), (xs[i] + xs[i + 1] - tw) / 2, y + ch * r + ch / 2 + z * .6, z)]
    return out


def tree1(cx, cy, r, color='green'):
    return [pen(color, 'medium'), circle(cx, cy - r * .4, r * .75), pen('orange', 'medium'), line((cx - r * .12, cy + r * .35), (cx - r * .12, cy + r)), line((cx + r * .12, cy + r * .35), (cx + r * .12, cy + r))]


def ger(cx, cy, r, color='blue'):
    return [pen(color, 'medium'), {'box': [round(cx - r), round(cy), round(cx + r), round(cy + r * .7)]}, line((cx - r, cy), (cx - r * .25, cy - r * .6), (cx + r * .25, cy - r * .6), (cx + r, cy)),
            pen('red', 'medium'), {'box': [round(cx - r * .2), round(cy + r * .15), round(cx + r * .2), round(cy + r * .7)]}]


def kid(cx, cy, r, color='blue'):
    return [pen(color, 'medium'), circle(cx, cy - r * .7, r * .3), line((cx, cy - r * .4), (cx, cy + r * .35)), line((cx - r * .4, cy + r * .05), (cx, cy - r * .2), (cx + r * .4, cy + r * .05)),
            line((cx - r * .32, cy + r), (cx, cy + r * .35), (cx + r * .32, cy + r))]


def shirt(cx, cy, r, color='red'):
    return [pen(color, 'medium'), poly((cx - r * .4, cy - r * .8), (cx - r, cy - r * .4), (cx - r * .8, cy), (cx - r * .5, cy - r * .15), (cx - r * .5, cy + r * .8),
                                       (cx + r * .5, cy + r * .8), (cx + r * .5, cy - r * .15), (cx + r * .8, cy), (cx + r, cy - r * .4), (cx + r * .4, cy - r * .8), (cx, cy - r * .55))]


def pants(cx, cy, r, color='green'):
    return [pen(color, 'medium'), poly((cx - r * .5, cy - r * .8), (cx + r * .5, cy - r * .8), (cx + r * .6, cy + r * .8), (cx + r * .15, cy + r * .8), (cx, cy - r * .1), (cx - r * .15, cy + r * .8), (cx - r * .6, cy + r * .8))]


def flat100(x, y, a=110, color='green'):
    """Зуутын хавтан: 10×10 тор."""
    return [pen(color, 'medium'), {'box': [round(x), round(y), round(x + a), round(y + a)]}, pen(color, 'thin'),
            *[line((x + a * i / 10, y), (x + a * i / 10, y + a)) for i in range(1, 10)], *[line((x, y + a * i / 10), (x + a, y + a * i / 10)) for i in range(1, 10)]]


def pv3(x, y, h, t_, o, k=1.0, digits=True):
    """«зуут | аравт | нэгж» хүснэгт: хавтан (3-аар мөрлөнө), савх, шоо, доор нь цифр."""
    c, hh = 300 * k, 270 * k
    H = hh + (120 * k if digits else 0)
    out = [pen('gray', 'medium'), {'box': [round(x), round(y), round(x + 3 * c), round(y + H)]}, *[line((x + i * c, y), (x + i * c, y + H)) for i in (1, 2)], line((x, y + 55 * k), (x + 3 * c, y + 55 * k)),
           *([line((x, y + hh + 40 * k), (x + 3 * c, y + hh + 40 * k))] if digits else []), pen('black', 'medium'),
           *[cw(s_, x + (i + .5) * c, y + 26 * k, round(20 * k)) for i, s_ in enumerate(('зуут', 'аравт', 'нэгж'))]]
    n = 2 if h <= 4 else 3
    a = (100 if h <= 4 else 66) * k
    for i in range(h):
        out += flat100(x + 25 * k + i % n * (a + 12 * k) + (30 * k if n == 2 else 0), y + 72 * k + i // n * (a + 10 * k), a)
    b = 19 * k
    for i in range(t_):
        out += rod(round(x + 1.5 * c - t_ * b * .75 + i * b * 1.5), round(y + 80 * k), 10, round(b), 'blue')
    for i in range(o):
        px, py = x + 2.5 * c - (b * 1.6 if o > 5 else b * .5) + i // 5 * b * 2, y + 85 * k + i % 5 * b * 1.8
        out += [pen('red', 'medium'), {'box': [round(px), round(py), round(px + b), round(py + b)]}]
    if digits:
        for i, (v, cl) in enumerate(((h, 'green'), (t_, 'blue'), (o, 'red'))):
            out += digit(v, x + (i + .5) * c, y + hh + 80 * k, round(34 * k), cl)
    return out


def arr(rows, cols, x, y, gap=60, r=18, color='red', icon=None):
    """rows мөр × cols багана дугуй."""
    return [pen(color, 'bold'), *([circle(x + j * gap, y + i * gap, r) for i in range(rows) for j in range(cols)] if not icon else [s_ for i in range(rows) for j in range(cols) for s_ in icon(x + j * gap, y + i * gap, r)])]


def qs(rows, x=440, y=320, s=34, dy=120, c='black'):
    """Асуулт, жишээний багана."""
    s = min(s, int((1745 - x) / max(ma1b.width(r, 1) for r in rows)))
    return [pen(c, 'medium'), ls(rows, x, y, s, dy)]


def named(y, a, op, b, c, names, colors=('blue', 'blue', 'red'), s=76, ns=34):
    """a op b = c том бичиж, гишүүн бүрийн доор нэрийг нь төвлүүлнэ."""
    xs = (580, 1020, 1460)
    out = [st for v, x in zip((a, b, c), xs) for st in digit(v, x, y, s)] + digit(op, 800, y, s) + digit('=', 1240, y, s)
    return out + [st for n, x, cl in zip(names, xs, colors) for st in digit(n, x, y + s + 55, ns, cl)]


def cubes(cells, x, y, a=60, color='blue'):
    """Шоон биет (кавальер проекц): cells = {(баруун, гүн, өндөр)}; (x, y) — урд доод зүүн орой. Зөвхөн харагдах талуудыг зурна."""
    C, d = set(cells), a * .45
    P = lambda i, j, k: (x + i * a + j * d, y - k * a - j * d)
    out = [pen(color, 'medium')]
    for i, j, k in sorted(C, key=lambda c: (-c[1], c[2], c[0])):
        # урд, дээд, баруун тал: тухайн чиглэлд, мөн проекцийн дагуу өөр шоо халхлаагүй бол
        if not any((i, jj, k) in C for jj in range(-1, j)):
            out.append(poly(P(i, j, k), P(i + 1, j, k), P(i + 1, j, k + 1), P(i, j, k + 1)))
        if (i, j, k + 1) not in C:
            out.append(poly(P(i, j, k + 1), P(i + 1, j, k + 1), P(i + 1, j + 1, k + 1), P(i, j + 1, k + 1)))
        if (i + 1, j, k) not in C:
            out.append(poly(P(i + 1, j, k), P(i + 1, j + 1, k), P(i + 1, j + 1, k + 1), P(i + 1, j, k + 1)))
    return out


def die(cx, cy, v, a=100, color='blue'):
    """Шооны нэг тал, v нүдтэй."""
    d, r = a * .27, max(6, round(a * .08))
    P = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
         5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}[v]
    return [pen(color, 'bold'), {'box': [round(cx - a / 2), round(cy - a / 2), round(cx + a / 2), round(cy + a / 2)]},
            pen('black', 'bold'), *[{'dot': [round(cx + i * d), round(cy + j * d), r]} for i, j in P]]


def tree(x, y, roots, leaves, dx=330, dy=110, s=42, gap=30, c1='blue', c2='red'):
    """Модны загвар: roots[i]-гээс leaves[i] салаална. (x, y) — эхний навчны өндөр."""
    out, yy = [], y
    for r, ls_ in zip(roots, leaves):
        ys = [yy + k * dy for k in range(len(ls_))]
        ym = sum(ys) / len(ys)
        wr = ma1b.width(str(r), s) / 2
        out += [digit(r, x, ym, s, c1)]
        for l, v in zip(ls_, ys):
            wl = ma1b.width(str(l), s) / 2
            out += [pen('gray', 'medium'), line((x + wr + 18, round(ym)), (x + dx - wl - 22, round(v))), digit(l, x + dx, v, s, c2)]
        yy = ys[-1] + dy + gap
    return out


def axis(x, y, wd, lo, hi, step, every=1, s=28, pts=(), labels=None, c='black'):
    """Хуваарьтай тоон шулуун: lo..hi, хуваарь step, шошго every хуваарь тутам (labels: {i: текст}); pts = [(утга, өнгө, шошго)]."""
    X = lambda v: x + (v - lo) / (hi - lo) * wd
    n = round((hi - lo) / step)
    out = [pen(c, 'medium'), *sarrow(x - 25, y, x + wd + 45, y, 14)]
    for i in range(n + 1):
        xx, big = round(X(lo + i * step)), i % every == 0
        out.append(line((xx, y - (16 if big else 9)), (xx, y + (16 if big else 9))))
        lab = labels.get(i, '') if labels is not None else (f'{lo + i * step}'.replace('-', '−') if big else '')
        if lab != '':
            out.append(cw(str(lab), xx, y + 48, s))
    for v, cl, lab in pts:
        out += [pen(cl, 'bold'), {'dot': [round(X(v)), y, 11]}] + (t(lab, X(v) - ma1b.width(lab, s + 4) / 2, y - 34, s + 4, cl, True) if lab else [])
    return out


def abacus(x, y, ds, k=1.0, names=('мян', 'з', 'а', 'н')):
    """Сампин: ds — орны цифрүүд."""
    n, g, h = len(ds), 75 * k, 250 * k
    out = [pen('gray', 'medium'), {'box': [round(x), round(y + h), round(x + g * n), round(y + h + 50 * k)]}]
    for i, (d, nm) in enumerate(zip(ds, names[-n:])):
        cx, c = x + g * (i + .5), ('orange', 'green', 'blue', 'red')[-n:][i]
        out += [pen('gray', 'medium'), line((round(cx), y), (round(cx), round(y + h))), pen(c, 'bold'),
                *[{'ellipse': [round(cx), round(y + h - 13 * k - j * 26 * k), round(24 * k), round(12 * k)]} for j in range(d)],
                *digit(nm, cx, y + h + 25 * k, round(24 * k))]
    return out


def places(x, y, rows, wd=230, ch=95, s=46, names=('мянгат', 'зуут', 'аравт', 'нэгж')):
    """Тооны орны хүснэгт: rows — цифрийн мөрүүд."""
    n = len(rows[0])
    return table(x, y, [list(names[-n:])] + [list(r) for r in rows], (wd,), ch, s)


def fx(text, x, y, s=44, c='black', bold=False):
    """Бутархайтай мөр: «3/5 + 1/5 = □/5» — хоосон зайгаар салгасан a/b хэсгийг босоо бутархайгаар зурна; y — суурь шугам."""
    def total(s):
        z = round(s * .8)
        return sum((max(ma1b.width(q, z) for q in k.split('/', 1)) + .6 * s) if '/' in k and all(k.split('/', 1)) else ma1b.width(k, s) + .35 * s if k else .5 * s for k in text.split(' '))
    while x + total(s) > 1775 and s > 20:
        s -= 1
    out, z = [pen(c, 'bold' if bold else 'medium')], round(s * .8)
    for tok in text.split(' '):
        if '/' in tok and all(tok.split('/', 1)):
            a, b = tok.split('/', 1)
            wd = max(ma1b.width(a, z), ma1b.width(b, z))
            yb = round(y - .36 * s)
            out += frac(a, b, x + (wd - .2 * z) / 2, yb, z)
            x += wd + .6 * s
        elif tok:
            out.append(w(tok, x, y, s))
            x += ma1b.width(tok, s) + .35 * s
        else:
            x += .5 * s
    return out


def fxs(rows, x=440, y=330, dx=600, dy=170, cols=2, s=46, c='black'):
    """Бутархайтай жишээнүүд баганаар; мөр, баганандаа багтахгүй бол жижигрүүлнэ."""
    def wd(r):
        return sum((max(ma1b.width(q, .8) for q in k.split('/')) if '/' in k and k != '/' else ma1b.width(k, 1)) + .4 for k in str(r).split())
    if len(rows) > cols and any('/' in r for r in rows):
        s = min(s, int(dy / 3.3))
    s = min(s, int(((dx if cols > 1 else 1745 - x) - 30) / max(wd(r) for r in rows)))
    return [st for i, r in enumerate(rows) for st in fx(r, x + i % cols * dx, y + i // cols * dy, s, c)]


def thermo(x, y, v, lo=-20, hi=30, h=420, k=1.0, lab=True):
    """Босоо термометр: v — заалт (°C); (x, y) — хуваарийн дээд үзүүр."""
    Y = lambda q: round(y + (hi - q) / (hi - lo) * h)
    return [pen('black', 'medium'), {'box': [round(x - 14 * k), y - 20, round(x + 14 * k), y + h + 18]}, *[line((round(x + 14 * k), Y(q)), (round(x + (38 if q % 10 == 0 else 26) * k), Y(q))) for q in range(lo, hi + 1, 5 if hi - lo > 25 else 1)],
            *([w(str(q).replace('-', '−'), x + 48 * k, Y(q) + 9, round(24 * k)) for q in range(lo, hi + 1, 10)] if lab else []),
            pen('red', 'bold'), circle(x, round(y + h + 45 * k), round(30 * k)), *[line((round(x + d), Y(v)), (round(x + d), round(y + h + 18))) for d in (-5, 0, 5)]]


def longdiv(x, y, a, b, q, steps, s=52, k=None):
    """Булангаар хуваах: a ÷ b = q; steps = [(тоо, баруунаас зайлах орон, өнгө)] — ээлжлэн хасах тоо, үлдэгдэл."""
    g = 1.0 * s
    a, b, q = str(a), str(b), str(q)
    X = lambda i: x + i * g
    out = [pen('black', 'bold'), *[w(ch, X(i), y, s) for i, ch in enumerate(a)], *[w(ch, X(len(a)) + 34 + i * g, y, s) for i, ch in enumerate(b)],
           pen('gray', 'medium'), line((round(X(len(a)) + 12), round(y - 1.0 * s)), (round(X(len(a)) + 12), round(y + 1.8 * s))), line((round(X(len(a)) + 12), round(y + .35 * s)), (round(X(len(a)) + 50 + max(len(b), len(q)) * g), round(y + .35 * s))),
           pen('red', 'bold'), *[w(ch, X(len(a)) + 34 + i * g, y + 1.6 * s, s) for i, ch in enumerate(q)]]
    for j, (v, off) in enumerate(steps):
        v = str(v)
        yy = y + (j + 1) * 1.65 * s
        out += [pen('blue' if j % 2 == 0 else 'black', 'bold'), *[w(ch, X(len(a) - off - len(v) + i), yy, s) for i, ch in enumerate(v)]]
        if j % 2 == 0:
            x0 = X(len(a) - off - len(v))
            out += [w('−', x0 - .75 * s, yy - .6 * s, round(.7 * s)), pen('gray', 'medium'), line((round(x0 - 6), round(yy + .3 * s)), (round(X(len(a) - off)), round(yy + .3 * s)))]
    return out


def dial(cx, cy, r, v, mx, step, every, unit, s=26, div=1):
    """Дугуй нүүртэй жинлүүр: 0..mx, хуваарь step, шошго every хуваарь тутам; v — заалт."""
    n = round(mx / step)
    P = lambda q, k: (round(cx + r * k * math.sin(2 * math.pi * q / mx)), round(cy - r * k * math.cos(2 * math.pi * q / mx)))
    return [pen('blue', 'bold'), circle(cx, cy, r), pen('black', 'medium'), *[line(P(i * step, .84 if i % every == 0 else .92), P(i * step, 1)) for i in range(n)],
            *[cw(f'{round(i * step / div) if i * step % div == 0 else i * step / div}', *(lambda p: (p[0], p[1] + 9))(P(i * step, .68)), s) for i in range(0, n, every)],
            *digit(unit, cx, cy + r * .32, s + 4, 'gray'), pen('red', 'bold'), *sarrow(cx, cy, *P(v, .82), 14)]


def grid(x, y, cols, rows, c=60, color='gray', wt='thin'):
    """Дөрвөлжин тор."""
    return [pen(color, wt), *[line((x + i * c, y), (x + i * c, y + rows * c)) for i in range(cols + 1)], *[line((x, y + i * c), (x + cols * c, y + i * c)) for i in range(rows + 1)]]


def cells(x, y, cs, c=60, color='red', fill=True):
    """Торон дээрх нүднүүд cs = [(багана, мөр)] — хүрээ (дотоод зураасгүй нь тор) ба зураасан будалт."""
    S, out = set(cs), [pen(color, 'medium')]
    if fill:
        for i, j in cs:
            out += [line((x + i * c + 5, y + j * c + d), (x + (i + 1) * c - 5, y + j * c + d)) for d in range(round(c * .25), c, round(c * .25))]
    out.append(pen(color, 'bold'))
    for i, j in cs:
        a, b, p, q = x + i * c, y + j * c, x + (i + 1) * c, y + (j + 1) * c
        out += [line(*e) for nb, e in (((i, j - 1), ((a, b), (p, b))), ((i, j + 1), ((a, q), (p, q))), ((i - 1, j), ((a, b), (a, q))), ((i + 1, j), ((p, b), (p, q)))) if nb not in S]
    return out


def bars(x, y, names, vals, h=360, mx=10, step=1, every=1, bw=80, gap=60, s=26, colors=('red', 'blue', 'green', 'orange', 'purple', 'gray'), ylab=''):
    """Баганан диаграмм: (x, y) — эхлэл (доод зүүн); vals дахь None — хоосон."""
    n, wd = round(mx / step), len(names) * (bw + gap) + gap
    Y = lambda v: round(y - v / mx * h)
    out = [pen('gray', 'thin'), *[line((x, Y(i * step)), (x + wd, Y(i * step))) for i in range(1, n + 1)], pen('black', 'bold'), *sarrow(x, y, x, y - h - 45, 14), line((x, y), (x + wd, y)),
           *[w(str(i * step), x - 14 - ma1b.width(str(i * step), s), Y(i * step) + 9, s) for i in range(0, n + 1, every)]]
    for i, (m, v) in enumerate(zip(names, vals)):
        bx, c = x + gap + i * (bw + gap), colors[i % len(colors)]
        z = min(s, int((bw + gap - 10) / ma1b.width(str(m), 1)))
        out += [pen('black', 'medium'), cw(str(m), bx + bw / 2, y + 40, z)]
        if v:
            out += [pen(c, 'bold'), {'box': [bx, Y(v), bx + bw, y]}, *[line((bx + 6, q), (bx + bw - 6, q)) for q in range(Y(v) + 16, y - 6, 18)]]
    return out + (t(ylab, x - 20, y - h - 60, s, 'gray') if ylab else [])


def venn(x, y, a, b, rx=300, ry=190, dx=330, s=38):
    """Эйлер–Веннийн хоёр зууван; (x, y) — зүүн зуувангийн төв."""
    return [pen('blue', 'bold'), {'ellipse': [x, y, rx, ry]}, pen('red', 'bold'), {'ellipse': [x + dx, y, rx, ry]},
            *digit(a, x - 90, y - ry - 42, s, 'blue'), *digit(b, x + dx + 90, y - ry - 42, s, 'red')]


def row(parts, x, y, s=54, gap=30, xmax=1750):
    """Өөр өөр өнгөтэй хэсгүүдийг нэг мөрөнд давхцуулалгүй цуваана: [(текст, өнгө), …]."""
    tot = sum(ma1b.width(p, 1) for p, _ in parts)
    s = min(s, int((xmax - x - gap * (len(parts) - 1)) / tot))
    out = []
    for p, c in parts:
        out += t(p, round(x), y, s, c, True)
        x += ma1b.width(p, s) + gap
    return out


def mulcol(xr, y, a, b, s=50, ans=True, c='red'):
    """Хоёр оронтой тоогоор баганаар үржүүлэх; xr — баруун ирмэг, y — эхний мөрийн төв."""
    g, h = .95 * s, 1.7 * s
    put = lambda v, yy, sh=0, col='black': [st for i, ch in enumerate(reversed(str(v))) for st in digit(ch, xr - g * (i + sh + .5), yy, s, col)]
    parts = [a * int(d) for d in reversed(str(b))]
    n = max(len(str(a * b)), len(str(a)) + 1)
    ln = lambda yy: [pen('black', 'medium'), line((round(xr - g * (n + .3)), round(yy)), (round(xr + 8), round(yy)))]
    out = put(a, y) + put(b, y + h) + digit('×', xr - g * (n + .1), y + h * .6, s) + ln(y + h * 1.6)
    if ans:
        for i, p in enumerate(parts):
            out += put(p, y + h * (2.15 + i), i, 'blue' if i else 'green')
        yy = y + h * (2.15 + len(parts))
        out += digit('+', xr - g * (n + .1), y + h * 2.7, s) + ln(yy - h * .5) + put(a * b, yy + .1 * h, 0, c)
    return out


def block(x, y, a, b, h, color='blue', lab=(), s=36, hid=False):
    """Тэгш өнцөгт параллелепипед: (x, y) — урд талын зүүн доод орой, a урт, b гүн, h өндөр; lab = (урт, гүн, өндөр) шошго."""
    d, e = round(b * .6), round(b * .45)
    out = [pen(color, 'bold'), {'box': [x, y - h, x + a, y]}, line((x, y - h), (x + d, y - h - e), (x + a + d, y - h - e), (x + a, y - h)), line((x + a, y), (x + a + d, y - e), (x + a + d, y - h - e))]
    if hid:
        out += [pen('gray', 'thin'), line((x + d, y - e), (x, y)), line((x + d, y - e), (x + a + d, y - e)), line((x + d, y - e), (x + d, y - h - e))]
    if lab:
        out += digit(lab[0], x + a / 2, y + 32, s, 'black') + digit(lab[1], x + a + d / 2 + 34, y - e / 2 + 22, s, 'black') + digit(lab[2], x + a + d + 18 + ma1b.width(str(lab[2]), s) / 2, y - h / 2 - e, s, 'black')
    return out


def protr(cx, cy, r, c='gray'):
    """Транспортир: 0–180°, 10° тутам хуваарь."""
    P = lambda a, k: (round(cx + r * k * math.cos(math.radians(a))), round(cy - r * k * math.sin(math.radians(a))))
    out = [pen(c, 'medium'), arc(cx, cy, r, 0, 180), line((cx - r, cy), (cx + r, cy))]
    for a in range(0, 181, 10):
        out.append(line(P(a, 1), P(a, .9 if a % 30 == 0 else .95)))
    for a in range(0, 181, 30):
        q = P(a, .79)
        out += digit(a, q[0], q[1] - (12 if a in (0, 180) else 0), round(r * .1), c)
    return out


def angle(x, y, a0, a1, r=230, c='blue', mark='red', lab='', s=34):
    """(x, y) оройтой, a0..a1 градусын өнцөг; lab — хэмжээний шошго."""
    P = lambda a, k=1: (round(x + r * k * math.cos(math.radians(a))), round(y - r * k * math.sin(math.radians(a))))
    out = [pen(c, 'bold'), line(P(a0), (x, y), P(a1)), pen(mark, 'medium')]
    if abs(a1 - a0) == 90:
        q, z = P(a0, .14), P(a1, .14)
        out.append(line(q, (q[0] + z[0] - x, q[1] + z[1] - y), z))
    else:
        out.append(arc(x, y, round(r * .22), a0, a1))
    if lab:
        q = P((a0 + a1) / 2, .46 if abs(a1 - a0) >= 40 else .62)
        out += digit(lab, q[0], q[1], s, mark)
    return out


def coordgrid(x, y, n, m, c, s=30):
    """Координатын I мөч: (x, y) — эх, n × m нүд, c — нүдний тал."""
    return [pen('gray', 'thin'), *[line((x + i * c, y), (x + i * c, y - m * c)) for i in range(1, n + 1)], *[line((x, y - i * c), (x + n * c, y - i * c)) for i in range(1, m + 1)],
            pen('black', 'medium'), *sarrow(x, y, x + n * c + 35, y, 14), *sarrow(x, y, x, y - m * c - 35, 14),
            *[st for i in range(n + 1) for st in digit(i, x + i * c - (18 if i == 0 else 0), y + 28, s, 'black')], *[st for i in range(1, m + 1) for st in digit(i, x - 26, y - i * c, s, 'black')]]


def pts(x, y, c, items, s=36):
    """Координатын торон дахь цэгүүд: [(нэр, i, j, өнгө)]."""
    out = []
    for a, i, j, col in items:
        out += [pen(col, 'bold'), {'dot': [round(x + i * c), round(y - j * c), 9]}] + (digit(a, x + i * c + 24, y - j * c - 24, s, col) if a else [])
    return out


def ngon(n, cx, cy, r, c='blue', a0=90):
    """Зөв n өнцөгт."""
    return [pen(c, 'bold'), poly(*[(round(cx + r * math.cos(math.radians(a0 + 360 * k / n))), round(cy - r * math.sin(math.radians(a0 + 360 * k / n)))) for k in range(n)])]


def dash(x0, y0, x1, y1, c='red', n=0):
    """Тасархай шулуун (тэнхлэг)."""
    n = n or max(3, round(math.hypot(x1 - x0, y1 - y0) / 45))
    P = lambda k: (round(x0 + (x1 - x0) * k), round(y0 + (y1 - y0) * k))
    return [pen(c, 'medium'), *[line(P(i / n), P((i + .6) / n)) for i in range(n)]]


def cyl(cx, cy, r, h, c='green'):
    """Цилиндр: (cx, cy) — доод суурийн төв."""
    e = round(r * .3)
    return [pen(c, 'bold'), {'ellipse': [cx, cy - h, r, e]}, line((cx - r, cy - h), (cx - r, cy)), line((cx + r, cy - h), (cx + r, cy)), {'ellipse': [cx, cy, r, e]}]


def gpoly(x, y, c, pts_, col='blue', names='', s=34):
    """Торон дээрх олон өнцөгт: (x, y) — зүүн доод булан, pts_ — (багана, мөр) доороос дээш; names — оройн үсгүүд."""
    q = [(round(x + i * c), round(y - j * c)) for i, j in pts_]
    out = [pen(col, 'bold'), poly(*q) if len(q) > 2 else line(*q)]
    mx, my = sum(a for a, _ in q) / len(q), sum(b for _, b in q) / len(q)
    for nm, (a, b) in zip(names, q):
        d = math.hypot(a - mx, b - my) or 1
        out += digit(nm, a + 28 * (a - mx) / d, b + 28 * (b - my) / d, s, col)
    return out
