"""Философи (program 63, 16 долоо хоног) курсын тохиргоо ба туслах зураг (gen_phil_weekNN.py).

`ma1b.py`-ийн бүх функц (build, width, wdate, ...) энэ курсэд тохируулагдсан байдлаар
ашиглагдана. Философид зориулсан нэмэлт туслахууд: `card`, `flow`, `vs`, `quote`,
`timeline`, `task_list`, `summary`, `parts2`, `road`.

Дүрэм: контент x ≥ 360, y ≤ 780; текст давхцахгүй, хүрээг бүтнээр нь багтаана (lint-layout.mjs).
"""
import datetime

import ma1b
from ma1b import *  # noqa: F401,F403
from ma1b import w, ls, pen, line, cw, width, pause  # noqa: F401


def vline(x, y0, y1):
    """JSON-ийн {'vline'} алхам (босоо шугам)."""
    return {'vline': [round(x), round(y0), round(y1)]}

ma1b.configure(
    course='philosophy', label='Философи', program=63, start=datetime.date(2026, 10, 5),
    topics_file='phil_topics.json',
    full_title='Философи — 16 долоо хоногийн хөтөлбөр',
    gen_prefix='gen_phil_',
    hours_tex='4 цаг (2 хэсэг × 2 цаг)',
    source_tex='Ахлах ангийн философийн 16 долоо хоногийн хөтөлбөр (curriculum program 63',
    sources={'program63': 'Ахлах ангийн философийн хөтөлбөр (curriculum program 63): фило­софийн түүх ба үндсэн салбарууд'},
)
wdate = ma1b.wdate


def centered(text, cx, y, s=18, **kw):
    """Төвийг cx-д тааруулж бичнэ (өргөнийг фонтоор хэмжинэ)."""
    return w(text, cx - width(text, s) / 2, y, s, **kw)


def card(x0, y0, x1, y1, title, lines=(), color='black', ts=19, s=16, lh=44):
    """Хүрээтэй карт: гарчиг дээрээ төвд, мөрүүд доор (бүгд хүрээн дотор).
    Кирилл «ф» нь дээш доош сунасан тул гарчиг ба мөрийн зайг түүнд тааруулна."""
    cx = (x0 + x1) / 2
    ty = y0 + 52
    out = [pen(color), {'box': [x0, y0, x1, y1]}, pen('blue'), centered(title, cx, ty, ts), pen('black')]
    for i, t2 in enumerate(lines):
        out.append(w(t2, x0 + 24, ty + 56 + i * lh, s))
    return out


def flow(nodes, x, y, bw=270, bh=76, gap=34, s=17):
    """Хайрцагнууд + хооронд нь сум. nodes = [текст, ...] эсвэл [(мөр1, мөр2), ...]."""
    out = []
    for i, item in enumerate(nodes):
        lines = list(item) if isinstance(item, (list, tuple)) else [item]
        x0 = x + i * (bw + gap)
        x1 = x0 + bw
        cy = y + bh / 2
        out += [pen('black'), {'box': [x0, y, x1, y + bh]}]
        if len(lines) == 1:
            out.append(centered(lines[0], (x0 + x1) / 2, cy + s * 0.45, s))
        else:
            out.append(w(lines[0], x0 + 20, cy - 4, s))
            out.append(w(lines[1], x0 + 20, cy + s * 1.7, s - 1))
        if i < len(nodes) - 1:
            a = x1 + 8
            out += [pen('gray'), *sarrow(a, cy, a + gap - 16, cy, 9)]
    return out + [pen('black')]


def vs(left, right, x0, x1, y0, y1, s=16, gap=30):
    """Харьцуулалтын хүснэгт: зүүн/баруун багана, дунд босоо зураас.
    left/right = (гарчиг, [мөрүүд])."""
    mid = (x0 + x1) / 2
    out = [pen('blue'), w(left[0], x0 + 24, y0 + 34, 19, underline=True),
           w(right[0], mid + gap + 24, y0 + 34, 19, underline=True),
           pen('black'), vline(mid, y0, y1), pen('black')]
    for i, t in enumerate(left[1]):
        out.append(w(t, x0 + 24, y0 + 34 + (i + 1) * 44, s))
    for i, t in enumerate(right[1]):
        out.append(w(t, mid + gap + 24, y0 + 34 + (i + 1) * 44, s))
    return out


def quote(text, author, x, y, s=19, color='purple'):
    """Ишлэл: хүрээ + «...» + зохиогч баруун доор (бүгд хүрээн дотор)."""
    out = [pen(color), {'box': [x - 26, y - 2.6 * s, x + width(text, s) + 26, y + 3.8 * s]}]
    out += [pen('black'), w(text, x, y, s), pen('gray', 'bold'),
            w('— ' + author, x + 24, y + 2.4 * s, s - 3)]
    return out


def timeline(items, x0, x1, y, s=15, ss=15):
    """Түүхийн шугам: items = [(шошго, дэд)]. Тэнхлэг дээр тэмдэг, дээшээ шошго, доошоо дэд шошго."""
    n = len(items)
    step = (x1 - x0) / max(n - 1, 1)
    out = [pen('black'), *sarrow(x0 - 40, y, x1 + 40, y, 11)]
    for i, (lab, sub) in enumerate(items):
        cx = x0 + i * step
        out += [line((cx, y - 9), (cx, y + 9)), centered(lab, cx, y - 22, s)]
        if sub:
            out.append(pen('gray'))
            out.append(centered(sub, cx, y + 34, ss))
            out.append(pen('black'))
    return out


def road(items, y, bw=228, bh=74, gap=22, x0=372, s=16, sub_s=13):
    """Хөтөлбөрийн зам: [ (гарчиг, дэд), ... ] хайрцгууд зэрэгцээд сум."""
    out = []
    for i, (name, sub) in enumerate(items):
        bx = x0 + i * (bw + gap)
        out += [pen('blue' if i == 0 else 'black', 'bold' if i == 0 else 'medium'),
                {'box': [bx, y, bx + bw, y + bh]},
                pen('black'), centered(name, bx + bw / 2, y + bh * 0.5, s)]
        if sub:
            out += [pen('gray'), centered(sub, bx + bw / 2, y + bh + 26, sub_s), pen('black')]
        if i < len(items) - 1:
            out += [pen('gray'), *sarrow(bx + bw + 4, y + bh / 2, bx + bw + gap - 6, y + bh / 2, 9)]
    return out + [pen('black')]


def bullets(items, x, y, s=17, lh=46, mark='·', color='black'):
    """•-тэй жагсаалт (mark='•' эсвэл '1')."""
    out = []
    for i, t in enumerate(items):
        m = f'{i + 1}.' if mark == '1' else mark
        out += [pen('blue'), w(m, x, y + i * lh, s), pen(color), w(t, x + 34, y + i * lh, s)]
    return out + [pen('black')]


def task_list(items, x=360, y=260, gap=100, s=18):
    """Бие даалт / гэрийн даалгаврын жагсаалт: [(шошго, текст)]."""
    out = []
    for i, (lab, txt) in enumerate(items):
        yy = y + i * gap
        out += [pen('green', 'bold'), w(lab, x, yy, s), pen('black'),
                w(txt, x + 90, yy, s), pause(500)]
    return out


def summary(ideas, hw, hw_title='Гэрийн даалгавар:'):
    """Дүгнэлтийн самбарын алхмууд: гол санаа + гэрийн даалгавар."""
    return [{'header': 'Дүгнэлт ба гэрийн даалгавар'},
            pen('green', 'bold'), w('Гол санаа:', 360, 235, 18),
            pen('black'), *bullets(ideas, 380, 290, 17, 46),
            pause(1200),
            pen('orange', 'bold'), w(hw_title, 360, 300 + 46 * len(ideas) + 40, 20),
            pen('black'), ls(hw, 380, 300 + 46 * len(ideas) + 95, 17, 50)]


def parts2(t1, t2):
    return [{'id': 1, 'title': f'1-р хэсэг · {t1}', 'boards': [1, 2, 3, 4, 5]},
            {'id': 2, 'title': f'2-р хэсэг · {t2}', 'boards': [6, 7, 8, 9, 10]}]
