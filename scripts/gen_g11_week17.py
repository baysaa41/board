#!/usr/bin/env python3
"""11-р ангийн математик · 17-р долоо хоног · sin x = a, cos x = a, tg x = a — өгсөн завсар дахь бүх шийд; sin kx, cos(x - α); квадрат тэгшитгэлд шилжих; үнэлгээ 7"""
import math
from g11 import *

WEEK = 17
DATE = wdate(WEEK)
TITLE = 'Тригонометрийн тэгшитгэл'


def unit_h(cx, cy, R, level, angs, color='red', vertical=False):
    """Нэгж тойрог; y = level (эсвэл x = level) шулуун ба огтлолцлын цэгүүд (градус)."""
    out = [*axes(cx, cy, R + 30, R + 30, R + 30, R + 30, labels=False), pen('gray'), circle(cx, cy, R), pen('blue')]
    if vertical:
        out.append(line((cx + level * R, cy - R - 20), (cx + level * R, cy + R + 20)))
    else:
        out.append(line((cx - R - 20, cy - level * R), (cx + R + 20, cy - level * R)))
    for a in angs:
        r = math.radians(a)
        p = (cx + R * math.cos(r), cy - R * math.sin(r))
        out += [pen(color, 'bold'), line((cx, cy), p), {'dot': [*p, 6]}]
    return out


b1 = {
    'id': 1, 'title': 'Нээлт', 'minutes': 15, 'row': r'$\sin x=\frac12$ — $[0;2\pi]$-д хэдэн шийд?',
    'tex': r'\textcolor{mmorange}{\textbf{Асуулт:}} $\sin x=\frac12$ тэгшитгэлийн $[0;2\pi]$ дахь бүх шийд? Тооцоолуур зөвхөн нэгийг ($\frac\pi6$) өгнө — бусад нь хаана?',
    'talk': r'Нэгж тойрогт $y=\frac12$ шулуун 2 цэгт огтолно: $\frac\pi6$ ба $\pi-\frac\pi6=\frac{5\pi}6$. Синусоид графикт — мөн 2 огтлолцол.',
    'notes': ('16-р долоо хоногийн Д4*-ийн үргэлжлэл. Ерөнхий шийдийн томьёо (+2kπ) хөтөлбөрт ороогүй — зөвхөн өгсөн завсарт.'),
    'steps': [
        *ma_opening(WEEK, 'Тригонометр тэгшитгэл', DATE),
        *unit_h(1250, 470, 150, 0.5, [30, 150]),
        pen('black'), w('sin x = 1/2,    x ∈ [0; 2π]', 380, 300, 22),
        *lt('Асуулт:', 'хэдэн шийд?', 380, 380, 20, 'orange'),
        pause(700),
        pen('blue'), ls(['π/6   (тооцоолуур)', 'π - π/6  =  5π/6'], 380, 470, 21, 60),
    ],
}

b2 = {
    'id': 2, 'title': 'sin x = a', 'minutes': 30, 'row': r'$x_1=\arcsin a$, $x_2=\pi-\arcsin a$ (+$2\pi$)',
    'full': 'sin x = a тэгшитгэл',
    'tex': r'$|a|\le1$ үед $[0;2\pi)$-д ихэвчлэн 2 шийд: $\alpha=\arcsin a$ ба $\pi-\alpha$; сөрөг бол $2\pi$ нэмж завсарт оруул. '
           r'$\sin x=\frac{\sqrt3}2$: $\frac\pi3$, $\frac{2\pi}3$. $\sin x=-\frac12$: $\alpha=-\frac\pi6$ → $\pi+\frac\pi6=\frac{7\pi}6$, $2\pi-\frac\pi6=\frac{11\pi}6$. $|a|>1$ — шийдгүй.',
    'notes': ('Арга: холбоот өнцөг (|a|-ийн хурц өнцөг) олоод мөчөөр байрлуул. sin x = ±1, 0 — онцгой, нэг цэг.'),
    'steps': [
        {'header': 'sin x = a'},
        *unit_h(1250, 470, 150, -0.5, [210, 330]),
        pen('red', 'bold'), w('x₁ = arcsin a,     x₂ = π - arcsin a', 380, 300, 21),
        pause(500),
        pen('blue'), ls(['sin x = √3/2:    π/3,   2π/3', 'sin x = -1/2:    7π/6,   11π/6'], 380, 400, 21, 60),
        pen('gray'), w('|a| > 1   →   шийдгүй', 380, 560, 19),
    ],
}

b3 = {
    'id': 3, 'title': 'cos x = a', 'minutes': 25, 'row': r'$x=\pm\arccos a$ (+$2\pi$)',
    'full': 'cos x = a тэгшитгэл',
    'tex': r'$[0;2\pi)$-д: $\alpha=\arccos a$ ба $2\pi-\alpha$ (Ox-д тэгш хэмтэй). $\cos x=-\frac{\sqrt2}2$: $\frac{3\pi}4$, $\frac{5\pi}4$. '
           r'$\cos x=\frac12$, $x\in[-\pi;\pi]$: $\pm\frac\pi3$.',
    'notes': ('cos — x координат: босоо шулуун x = a. Завсрыг анхаар — [-π; π] үед 2π нэмэхгүй.'),
    'steps': [
        {'header': 'cos x = a'},
        *unit_h(1250, 470, 150, -math.sqrt(2) / 2, [135, 225], vertical=True),
        pen('red', 'bold'), w('x  =  ± arccos a', 380, 300, 22),
        pause(500),
        pen('blue'), ls(['cos x = -√2/2,   [0; 2π):    3π/4,   5π/4', 'cos x = 1/2,   [-π; π]:    ± π/3'], 380, 400, 20, 60),
    ],
}

b4 = {
    'id': 4, 'title': 'tg x = a', 'minutes': 25, 'row': r'$x=\mathrm{arctg}\,a+k\pi$',
    'full': 'tg x = a тэгшитгэл',
    'tex': r'$\mathrm{tg}$-ийн үе $\pi$: $x=\mathrm{arctg}\,a$, $+\pi$, … $\mathrm{tg}\,x=\sqrt3$, $[0;2\pi)$: $\frac\pi3$, $\frac{4\pi}3$. $\mathrm{tg}\,x=-1$: $\frac{3\pi}4$, $\frac{7\pi}4$. '
           r'Дурын $a$-д шийдтэй.',
    'notes': ('Нэгж тойрогт эсрэг хоёр цэг (эхийн хувьд тэгш хэм). Градусаар: tg x = 1, [0°; 360°): 45°, 225°.'),
    'steps': [
        {'header': 'tg x = a'},
        *unit_h(1250, 470, 150, 1, [60, 240], vertical=True), pen('red'), line((1250, 470), (1354, 290)),
        pen('red', 'bold'), w('x  =  arctg a + kπ', 380, 300, 22),
        pause(500),
        pen('blue'), ls(['tg x = √3:    π/3,   4π/3', 'tg x = -1:    3π/4,   7π/4'], 380, 400, 21, 60),
        pen('gray'), w('дурын a-д шийдтэй', 380, 540, 19),
    ],
}

b5 = {
    'id': 5, 'title': 'Бие даалт', 'minutes': 25, 'row': r'Хялбар тэгшитгэл',
    'tex': r'$[0;2\pi)$-д: \textbf{Д1.} $\sin x=\frac{\sqrt2}2$. \ \textbf{Д2.} $\cos x=-\frac{\sqrt3}2$. \ \textbf{Д3.} $\mathrm{tg}\,x=\frac{\sqrt3}3$. \ \textbf{Д4*.} $2\sin x+\sqrt3=0$; $\cos x=1{,}2$.',
    'talk': r'Д1: $\frac\pi4$, $\frac{3\pi}4$. Д2: $\frac{5\pi}6$, $\frac{7\pi}6$. Д3: $\frac\pi6$, $\frac{7\pi}6$. Д4: $\frac{4\pi}3$, $\frac{5\pi}3$; шийдгүй.',
    'notes': 'Д4*: эхлээд sin x-ийг ганцаарчил.',
    'steps': [
        {'header': 'Бие даалт'},
        pen('gray'), w('x ∈ [0; 2π)', 1050, 260, 19),
        *task_list([('Д1.', 'sin x = √2/2'), ('Д2.', 'cos x = -√3/2'), ('Д3.', 'tg x = √3/3'), ('Д4*.', '2 sin x + √3 = 0;      cos x = 1,2')], s=21),
    ],
}

# ── 2-р хэсэг ─────────────────────────────────────────────────────────────

b6 = {
    'id': 6, 'title': 'sin kx, cos(x - α)', 'minutes': 30, 'row': r'Аргументийн завсрыг хувирга',
    'full': 'Аргумент нь илэрхийлэл байх тэгшитгэл',
    'tex': r'$\sin2x=\frac12$, $x\in[0;\pi]$: $u=2x\in[0;2\pi]$: $u=\frac\pi6,\frac{5\pi}6$ → $x=\frac\pi{12}$, $\frac{5\pi}{12}$. '
           r'$\cos(x-30°)=\frac12$, $x\in[0°;360°)$: $u=x-30°\in[-30°;330°)$: $u=60°$, $300°$ → $x=90°$, $330°$.',
    'notes': ('Хамгийн түгээмэл алдаа: u-ийн завсрыг хувиргахгүй орхих → шийд дутуу. sin 2x-д 4 шийд гарах завсар [0; 2π].'),
    'steps': [
        {'header': 'sin kx,  cos(x - α)'},
        pen('black'), w('sin 2x = 1/2,    x ∈ [0; π]', 380, 300, 21),
        pen('blue'), ls(['u = 2x ∈ [0; 2π]:    u = π/6,   5π/6', 'x = π/12,    5π/12'], 420, 360, 20, 56),
        pause(500),
        pen('black'), w('cos(x - 30°) = 1/2,    x ∈ [0°; 360°)', 380, 490, 21),
        pen('blue'), ls(['u ∈ [-30°; 330°):    u = 60°,   300°', 'x = 90°,    330°'], 420, 550, 20, 56),
    ],
}

b7 = {
    'id': 7, 'title': 'Квадрат тэгшитгэлд', 'minutes': 30, 'row': r'$t=\sin x$ орлуулга; $\cos^2x=1-\sin^2x$',
    'full': 'Квадрат тэгшитгэлд шилжүүлэх',
    'tex': r'$2\sin^2x-\sin x-1=0$: $t=\sin x$: $(2t+1)(t-1)=0$ → $\sin x=1$: $\frac\pi2$; $\sin x=-\frac12$: $\frac{7\pi}6$, $\frac{11\pi}6$. '
           r'$2\cos^2x+3\sin x=3$: $2(1-\sin^2x)+3\sin x-3=0$ → $2\sin^2x-3\sin x+1=0$ → $\sin x=1$, $\frac12$: $\frac\pi2$, $\frac\pi6$, $\frac{5\pi}6$.',
    'notes': ('|t| ≤ 1 нөхцөлөөр гадны шийдийг хая. Нэг функцээр илэрхийлэхэд sin² + cos² = 1.'),
    'steps': [
        {'header': 'Квадрат тэгшитгэлд'},
        pen('black'), w('2 sin²x - sin x - 1 = 0', 380, 300, 21),
        pen('blue'), ls(['t = sin x:   (2t + 1)(t - 1) = 0', 'π/2;    7π/6,   11π/6'], 420, 360, 20, 56),
        pause(500),
        pen('black'), w('2 cos²x + 3 sin x = 3', 380, 490, 21),
        pen('blue'), ls(['2 sin²x - 3 sin x + 1 = 0', 'π/2;    π/6,   5π/6'], 420, 550, 20, 56),
    ],
}

b8 = {
    'id': 8, 'title': 'Үнэлгээ 7: А', 'minutes': 35, 'row': r'Богино даалгавар (14–17-р долоо хоног)',
    'full': 'Сэдвийн үнэлгээ 7: А хэсэг',
    'tex': r'\textbf{1.} $\sin225°$, $\cos\left(-\frac\pi3\right)$, $\mathrm{tg}\frac{5\pi}6$. \ \textbf{2.} $\cos\alpha=-0{,}6$, II мөч: $\sin\alpha$, $\mathrm{tg}\,\alpha$. \ '
           r'\textbf{3.} $y=5\cos4x$: далайц, үе. \ \textbf{4.} $\arccos\left(-\frac{\sqrt3}2\right)$. \ \textbf{5.} $\sin x=-\frac{\sqrt3}2$, $[0;2\pi)$. \ \textbf{6.} $\mathrm{tg}\,x=-1$, $[0;2\pi)$.',
    'talk': r'1: $-\frac{\sqrt2}2$, $\frac12$, $-\frac{\sqrt3}3$. 2: 0,8; $-\frac43$. 3: 5; $\frac\pi2$. 4: $\frac{5\pi}6$. 5: $\frac{4\pi}3$, $\frac{5\pi}3$. 6: $\frac{3\pi}4$, $\frac{7\pi}4$.',
    'notes': ('35 мин, даалгавар бүр 2 оноо.'),
    'steps': [
        {'header': 'Үнэлгээ 7: А хэсэг'},
        *task_list([('1.', 'sin 225°,    cos(-π/3),    tg 5π/6'), ('2.', 'cos α = -0,6,   II мөч   →   sin α,   tg α'), ('3.', 'y = 5 cos 4x:   далайц,  үе'),
                    ('4.', 'arccos(-√3/2)'), ('5.', 'sin x = -√3/2,    [0; 2π)'), ('6.', 'tg x = -1,    [0; 2π)')], gap=64, s=20),
    ],
}

b9 = {
    'id': 9, 'title': 'Үнэлгээ 7: Б', 'minutes': 35, 'row': r'Өргөтгөсөн бодлого',
    'full': 'Сэдвийн үнэлгээ 7: Б хэсэг',
    'tex': r'\textbf{1.} $2\cos^2x-\cos x-1=0$, $[0;2\pi]$. \ \textbf{2.} $\sin3x=\frac12$, $x\in[0°;180°]$. \ '
           r'\textbf{3*.} $y=2\sin x-1$-ийн графикийг $[0;2\pi]$-д тоймлож, тэгүүдийг ол; $\frac{1-\cos^2x}{1-\sin^2x}=\mathrm{tg}^2x$-г батал.',
    'talk': r'1: $\cos x=1$: 0, $2\pi$; $\cos x=-\frac12$: $\frac{2\pi}3$, $\frac{4\pi}3$. 2: $3x\in[0°;540°]$: 30°, 150°, 390°, 510° → 10°, 50°, 130°, 170°. '
           r'3: $\sin x=\frac12$: $\frac\pi6$, $\frac{5\pi}6$; $\frac{\sin^2x}{\cos^2x}$.',
    'notes': ('35 мин: 1 — 4 оноо, 2 — 4 оноо, 3* — 4 оноо.'),
    'steps': [
        {'header': 'Үнэлгээ 7: Б хэсэг'},
        *task_list([('1.', '2 cos²x - cos x - 1 = 0,    [0; 2π]'), ('2.', 'sin 3x = 1/2,    x ∈ [0°; 180°]'),
                    ('3*.', 'y = 2 sin x - 1:  тойм,  тэг;     (1 - cos²x) / (1 - sin²x) = tg²x')], gap=100, s=20),
    ],
}

b10 = {
    'id': 10, 'title': 'Дүгнэлт', 'minutes': 30, 'row': 'Гол санаа, гэрийн даалгавар',
    'full': 'Дүгнэлт ба гэрийн даалгавар',
    'tex': r'$\sin x=a$: $\alpha$, $\pi-\alpha$; $\cos x=a$: $\pm\alpha$; $\mathrm{tg}\,x=a$: $\alpha+k\pi$; $kx$ — завсрыг хувирга; квадрат — $t=\sin x$, $|t|\le1$.',
    'notes': ('Хариу (багшид): Г1: 60°, 300°. Г2: 2x ∈ [0; 2π]: π/4, 5π/4 → π/8, 5π/8. Г3: sin x = ±√3/2: π/3, 2π/3, 4π/3, 5π/3. '
              'Г4*: 2cos²x - 3cos x - 2 = 0 → cos x = -1/2 (2 — хая): 2π/3, 4π/3.'),
    'steps': summary(['sin x = a:    α,   π - α', 'cos x = a:    ± α', 'tg x = a:    α + kπ', 'kx  →  завсрыг хувирга;   |t| ≤ 1'],
                     ['Г1.    cos x = 0,5,    [0°; 360°)', 'Г2.    tg 2x = 1,    [0; π]', 'Г3.    sin²x = 3/4,    [0; 2π)', 'Г4*.  2 sin²x + 3 cos x = 0,    [0; 2π)']),
}

build(WEEK, TITLE, parts2('sin x = a, cos x = a, tg x = a', 'Нийлмэл тэгшитгэл, үнэлгээ 7'), [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10],
      homework_tex=r'\textbf{Г1.} $\cos x=0{,}5$. \ \textbf{Г2.} $\mathrm{tg}\,2x=1$. \ \textbf{Г3.} $\sin^2x=\frac34$. \ \textbf{Г4*.} Квадрат тэгшитгэлд.',
      answers_tex=r'Г1 — 60°, 300°. \ Г2 — $\frac\pi8$, $\frac{5\pi}8$. \ Г3 — $\frac\pi3$, $\frac{2\pi}3$, $\frac{4\pi}3$, $\frac{5\pi}3$. \ Г4 — $\frac{2\pi}3$, $\frac{4\pi}3$.')
