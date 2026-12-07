"""7–12-р ангийн математик (curriculum program 25–30) курсуудын нийтлэг тохиргоо.

`gen_g<N>_weekNN.py` нь `from g<N> import *` хийнэ; g<N>.py нь `setup(N)` дуудна.
6-р ангийн туслах зургууд (numline, fracbar, pie, column, coord, pt, task_list, summary, parts2 …)
болон ma1b-ийн томьёоны туслахууд (lim, integ, sigma, curve, pw, ev …) бүгд ашиглагдана.
"""
import datetime

import ma1b
from g6 import *  # noqa: F401,F403  (g6 нь эхлээд өөрийгөө тохируулна — доор дахин тохируулна)

PROGRAMS = {7: 25, 8: 26, 9: 27, 10: 28, 11: 29, 12: 30}
HOURS = {7: '5 цаг (2 хэсэг)', 8: '5 цаг (2 хэсэг)', 9: '5 цаг (2 хэсэг)',
         10: '3 цаг (2 хэсэг)', 11: '3 цаг (2 хэсэг)', 12: '3 цаг (2 хэсэг)'}


def setup(grade):
    p = PROGRAMS[grade]
    ma1b.configure(
        course=f'math-grade{grade}', label=f'{grade}-р ангийн математик', program=p,
        start=datetime.date(2026, 9, 1), topics_file=f'g{grade}_topics.json',
        full_title=f'{grade}-р ангийн математик', gen_prefix=f'gen_g{grade}_', hours_tex=HOURS[grade],
        source_tex=f'Ерөнхий боловсролын {grade}-р ангийн математикийн хөтөлбөр (curriculum program {p}',
        sources={f'program{p}': f'ЕБС-ийн {grade}-р ангийн математикийн хөтөлбөр (curriculum program {p})'},
    )


def lt(label, text, x, y, s=20, lc='green', tc='black', gap=0.9):
    """Шошго (өнгөт, bold) + араас нь текст — давхцахгүйгээр өргөнөөр нь байрлуулна."""
    return [pen(lc, 'bold'), w(label, x, y, s), pen(tc), w(text, x + ma1b.width(label, s) + gap * s, y, s)]


def after(label, s):
    """Шошгоны дараах x-ийн шилжилт (lt-тэй ижил)."""
    return ma1b.width(label, s) + 0.9 * s


def fchain(items, x, y, s=22, gap=0.9):
    """Бутархай ба текстийн гинж: items нь str эсвэл (хүртвэр, хуваарь). y — бутархайн зураасны түвшин.
    Өргөнийг фонтоор хэмжиж давхцахгүй байрлуулна. Буцаах: алхмууд (төгсгөлийн x-ийг fchain_end-ээр)."""
    out, cx = [], x
    for it in items:
        if isinstance(it, tuple):
            wd = max(ma1b.width(it[0], s), ma1b.width(it[1], s))
            out += frac(it[0], it[1], cx + wd / 2 + 0.3 * s, y, s)  # зураас ±0.3s илүү (plan.js)
            cx += wd + 0.6 * s + gap * s
        elif isinstance(it, dict):  # pen гэх мэт алхам
            out.append(it)
        else:
            out.append(w(it, cx, y + 0.35 * s, s))
            cx += ma1b.width(it, s) + gap * s
    return out


def fchain_end(items, x, s=22, gap=0.9):
    cx = x
    for it in items:
        if isinstance(it, tuple):
            cx += max(ma1b.width(it[0], s), ma1b.width(it[1], s)) + 0.6 * s + gap * s
        elif not isinstance(it, dict):
            cx += ma1b.width(it, s) + gap * s
    return cx


def mark(text, sub, x, y, s, kind='ellipse', occ=0, color='blue'):
    """`text` (x, y, s-ээр бичсэн) доторх `sub`-ийн occ дахь орохыг дугуйлах ('ellipse') эсвэл доогуур зурах ('under')."""
    i = -1
    for _ in range(occ + 1):
        i = text.index(sub, i + 1)
    x0 = x + ma1b.width(text[:i], s)
    wd = ma1b.width(sub, s) - 0.2 * s
    if kind == 'under':
        return [pen(color, 'bold'), line((x0, y + 0.45 * s), (x0 + wd, y + 0.45 * s))]
    return [pen(color, 'bold'), {'ellipse': [x0 + wd / 2, y - 0.45 * s, wd / 2 + 0.2 * s, 0.95 * s]}]


def ang(p, a, b, text=None, r=30, color='red', lr=None, s=16, n=1):
    """p оройд pa, pb хоорондох өнцгийн нум (n давхар) ба шошго (биссектрисийн дагуу lr зайд)."""
    import math as _m
    out = [pen(color, 'bold')] + [angle_at(p, a, b, r + 6 * k) for k in range(n)]
    if text:
        t1 = _m.atan2(-(a[1] - p[1]), a[0] - p[0])
        t2 = _m.atan2(-(b[1] - p[1]), b[0] - p[0])
        d = (t2 - t1) % (2 * _m.pi)
        if d > _m.pi:
            t1, d = t2, 2 * _m.pi - d
        m = t1 + d / 2
        L = lr or r + 26
        out.append(cw(text, p[0] + L * _m.cos(m), p[1] - L * _m.sin(m) + 0.35 * s, s))
    return out


def ray(X, y, a, closed, right, color='red', length=3.6):
    """Тоон шулуун дээрх шийдийн цацраг (a-аас баруун/зүүн); closed — дүүрэн цэг."""
    end = X(a) + (1 if right else -1) * length * (X(1) - X(0))
    return [pen(color, 'bold'), line((X(a), y - 14), (end, y - 14)), ({'dot': [X(a), y, 8]} if closed else circle(X(a), y, 8))]


def ex(parts, x, y, s=21):
    """Зэрэг/индекстэй мөр: parts — str (энгийн), ('^', дээд индекс) эсвэл ('_', доод индекс).
    Бутархай илтгэгч (a^(2/3)), язгуурын зэрэг (³√) бичихэд."""
    out, cx = [], x
    for p in parts:
        if isinstance(p, tuple):
            ss = round(0.66 * s)
            out.append(w(p[1], cx + 1, y + (-0.5 * s if p[0] == '^' else 0.25 * s), ss))
            cx += ma1b.width(p[1], ss) + 3
        else:
            out.append(w(p, cx, y, s))
            cx += ma1b.width(p, s)
    return out


def ex_end(parts, x, s=21):
    cx = x
    for p in parts:
        cx += (ma1b.width(p[1], round(0.66 * s)) + 3) if isinstance(p, tuple) else ma1b.width(p, s)
    return cx


def _colw(rows, s, colw):
    return max(colw, max(ma1b.width(str(v), s) for r in rows for v in r) + 0.9 * s)


def mat(rows, x, y, s=20, colw=56, rh=42, color='black'):
    """Матриц: rows — мөрүүдийн жагсаалт (str эсвэл тоо); x — зүүн хаалт, y — эхний мөрийн төв. Баганын өргөн агуулгаар томорно."""
    n, m = len(rows), max(len(r) for r in rows)
    colw = _colw(rows, s, colw)
    top, bot = y - 0.85 * s, y + rh * (n - 1) + 0.85 * s
    right = x + 16 + colw * m
    out = [pen(color), line((x + 10, top), (x, top), (x, bot), (x + 10, bot)), line((right - 10, top), (right, top), (right, bot), (right - 10, bot))]
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            out.append(cw(str(v), x + 8 + colw * j + colw / 2, y + rh * i, s))
    return out


def mat_w(rows, colw=56, s=20):
    return 16 + _colw(rows, s, colw) * max(len(r) for r in rows)


def mrow(items, x, y, s=20, gap=16, rh=42, color='black'):
    """Матриц ба тэмдэгтийг нэг мөрөнд: items — str эсвэл матрицын мөрүүд (list). y — эхний мөрийн төв."""
    nmax = max((len(it) for it in items if isinstance(it, list)), default=1)
    mid = y + rh * (nmax - 1) / 2
    out, cx = [pen(color)], x
    for it in items:
        if isinstance(it, list):
            out += mat(it, cx, mid - rh * (len(it) - 1) / 2, s, rh=rh, color=color)
            cx += mat_w(it, s=s) + gap
        else:
            out.append(w(it, cx, mid + 0.35 * s, s))
            cx += ma1b.width(it, s) + gap
    return out


def vline(tokens, x, y, s=21, color="black"):
    """Вектортой мөр: tokens — str; '^'-ээр эхэлсэн нь вектор (дээр нь сум зурна). Жишээ: ['^AB', ' + ', '^BC', ' = ', '^AC']."""
    out, cx = ([pen(color)] if color else []), x
    for t in tokens:
        if t.startswith('^'):
            t = t[1:]
            wd = ma1b.width(t, s)
            out += [w(t, cx, y, s), *sarrow(cx + 2, y - 1.35 * s, cx + wd - 0.15 * s, y - 1.35 * s, max(5, round(0.3 * s)))]
            cx += wd
        else:
            out.append(w(t, cx, y, s))
            cx += ma1b.width(t, s)
    return out
