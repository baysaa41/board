#!/usr/bin/env python3
"""11-р ангийн математик · 16-р долоо хоног · y = sin x, cos x, tg x — график, үе, муж, тэг; a·sin x, sin bx; arcsin, arccos, arctg — тодорхойлолт, утга"""
import math
from g11 import *

WEEK = 16
DATE = wdate(WEEK)
TITLE = 'Тригонометр функцийн график, урвуу функц'

PI = math.pi


def trig_axes(ox, oy, ux, uy, x0=-0.3, x1=2 * PI + 0.4, ymax=1.5, ticks=((PI / 2, 'π/2'), (PI, 'π'), (3 * PI / 2, '3π/2'), (2 * PI, '2π'))):
    out = [*axes(ox, oy, -x0 * ux + 10, x1 * ux, ymax * uy, ymax * uy, labels=False), pen('gray')]
    out += [cw(t, ox + v * ux, oy + 26, 15) for v, t in ticks]
    out += [line((ox + v * ux, oy - 6), (ox + v * ux, oy + 6)) for v, _ in ticks]
    out += [w('1', ox - 24, oy - uy + 6, 14), w('-1', ox - 30, oy + uy + 6, 14), line((ox - 6, oy - uy), (ox + 6, oy - uy)), line((ox - 6, oy + uy), (ox + 6, oy + uy))]
    return out


def plot(f, a, b, ox, oy, ux, uy, color='red', ymin=None, ymax=None, n=120):
    return [pen(color, 'bold'), *curve(f, a, b, ox, oy, ux, uy, n, ymin, ymax)]


OX, OY, UX, UY = 900, 470, 80, 110

b1 = {
    'id': 1, 'title': 'Нээлт', 'minutes': 15, 'row': r'Хүрдний суудлын өндөр цаг хугацаанаас — ямар график?',
    'tex': r'Хүрдний суудлын өндрийг 0, 30°, 60°, …, 360° эргэлтэд хүснэгтлэв ($\sin$). \textcolor{mmorange}{\textbf{Асуулт:}} цэгүүдийг холбоход ямар хэлбэр гарах вэ? Дараагийн эргэлтэд?',
    'talk': r'Долгион — \textbf{синусоид}; эргэлт бүрд давтагдана (үечилсэн функц, үе $2\pi$).',
    'notes': ('15-р долоо хоногийн нэгж тойргоос графикт шилжих. Нэгж тойрог дээрх y-ийг баруун тийш «задлах» анимаци.'),
    'steps': [
        *ma_opening(WEEK, 'Тригонометр график', DATE),
        *trig_axes(OX, OY, UX, UY),
        pen('red'), *[{'dot': [OX + math.radians(d) * UX, OY - math.sin(math.radians(d)) * UY, 5]} for d in range(0, 361, 30)],
        pause(700),
        *plot(math.sin, 0, 2 * PI, OX, OY, UX, UY),
        pen('black'), ls(['0°, 30°, ..., 360°', 'y = sin x'], 380, 300, 21, 60),
        pen('blue'), w('долгион — давтагдана', 380, 460, 20),
    ],
}

b2 = {
    'id': 2, 'title': 'y = sin x', 'minutes': 30, 'row': r'Үе $2\pi$; $E=[-1;1]$; тэг $x=k\pi$; сондгой',
    'full': 'y = sin x функцийн график ба шинж',
    'tex': r'$D=\mathbb R$, $E=[-1;1]$, үе $T=2\pi$: $\sin(x+2\pi)=\sin x$. Тэг: $x=k\pi$. Max 1: $x=\frac\pi2+2k\pi$; min $-1$: $x=\frac{3\pi}2+2k\pi$. '
           r'Сондгой — эхийн хувьд тэгш хэмтэй. $[-\frac\pi2;\frac\pi2]$-д өсөх.',
    'notes': ('Таван гол цэг: 0, π/2, π, 3π/2, 2π — тоймлох зургийн үндэс.'),
    'steps': [
        {'header': 'y = sin x'},
        *trig_axes(OX, OY, UX, UY, x0=-2.2, ticks=((-PI / 2, '-π/2'), (PI / 2, 'π/2'), (PI, 'π'), (3 * PI / 2, '3π/2'), (2 * PI, '2π'))),
        *plot(math.sin, -2, 2 * PI + 0.3, OX, OY, UX, UY),
        pen('black'), ls(['D = R,    E = [-1; 1]', 'T = 2π', 'тэг:  x = kπ', 'сондгой'], 380, 300, 20, 56),
    ],
}

b3 = {
    'id': 3, 'title': 'y = cos x', 'minutes': 25, 'row': r'$\cos x=\sin\left(x+\frac\pi2\right)$; тэгш',
    'full': 'y = cos x функцийн график ба шинж',
    'tex': r'$y=\cos x$ — синусоидыг $\frac\pi2$-оор зүүн шилжүүлсэн: $\cos x=\sin\left(x+\frac\pi2\right)$. $E=[-1;1]$, $T=2\pi$, тэг $x=\frac\pi2+k\pi$, '
           r'max $x=2k\pi$. Тэгш — Oy-д тэгш хэмтэй.',
    'notes': ('8-р долоо хоногийн f(x + a) хувиргалт. Хоёр графикийг нэг зурагт өөр өнгөөр.'),
    'steps': [
        {'header': 'y = cos x'},
        *trig_axes(OX, OY, UX, UY, x0=-2.2, ticks=((-PI / 2, '-π/2'), (PI / 2, 'π/2'), (PI, 'π'), (3 * PI / 2, '3π/2'), (2 * PI, '2π'))),
        *plot(math.sin, -2, 2 * PI + 0.3, OX, OY, UX, UY, 'gray'), *plot(math.cos, -2, 2 * PI + 0.3, OX, OY, UX, UY, 'blue'),
        pen('black'), ls(['cos x = sin(x + π/2)', 'тэг:  x = π/2 + kπ', 'тэгш  (Oy)'], 380, 300, 20, 56),
    ],
}

b4 = {
    'id': 4, 'title': 'y = tg x', 'minutes': 30, 'row': r'Үе $\pi$; асимптот $x=\frac\pi2+k\pi$; $E=\mathbb R$',
    'full': 'y = tg x функцийн график ба шинж',
    'tex': r'$D$: $x\ne\frac\pi2+k\pi$ ($\cos x=0$). $E=\mathbb R$, үе $T=\pi$, тэг $x=k\pi$, сондгой. Босоо асимптот $x=\pm\frac\pi2$, … '
           r'Салаа бүрд өсөх.',
    'notes': ('tg x = sin x / cos x — cos тэг болох цэгт тасарна. (-π/2; π/2) дахь нэг салааг эхлээд зур.'),
    'steps': [
        {'header': 'y = tg x'},
        *trig_axes(OX, OY, UX, 60, x0=-2.2, ymax=3.2, ticks=((-PI / 2, '-π/2'), (PI / 2, 'π/2'), (PI, 'π'), (3 * PI / 2, '3π/2'))),
        *[s for k in (0, 1) for s in plot(math.tan, -PI / 2 + 0.05 + k * PI, PI / 2 - 0.05 + k * PI, OX, OY, UX, 60, 'green', -3, 3)],
        pen('gray'), *[line((OX + v * UX, OY - 190), (OX + v * UX, OY + 190)) for v in (-PI / 2, PI / 2, 3 * PI / 2)],
        pen('black'), ls(['x ≠ π/2 + kπ', 'E = R,    T = π', 'тэг:  x = kπ', 'сондгой'], 380, 300, 20, 56),
    ],
}

b5 = {
    'id': 5, 'title': 'Бие даалт', 'minutes': 25, 'row': r'График тоймлох, шинж',
    'tex': r'\textbf{Д1.} $y=\sin x$, $[0;2\pi]$ — хаана $\sin x>0$? \ \textbf{Д2.} $y=\cos x$-ийн $[0;2\pi]$ дахь тэгүүд, max, min. \ \textbf{Д3.} $\mathrm{tg}\,x$-ийн $[0;2\pi]$ дахь асимптотууд. \ '
           r'\textbf{Д4*.} $\sin x=0{,}5$ тэгшитгэл $[0;2\pi]$-д хэдэн шийдтэй (графикаар)?',
    'talk': r'Д1: $(0;\pi)$. Д2: $\frac\pi2$, $\frac{3\pi}2$; max $x=0,2\pi$; min $x=\pi$. Д3: $\frac\pi2$, $\frac{3\pi}2$. Д4: 2 ($\frac\pi6$, $\frac{5\pi}6$).',
    'notes': 'Д4*: 17-р долоо хоногийн тэгшитгэлийн бэлтгэл.',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', 'y = sin x,   [0; 2π]:   хаана  sin x > 0?'), ('Д2.', 'y = cos x,   [0; 2π]:   тэг,  max,  min'), ('Д3.', 'tg x,   [0; 2π]:   асимптотууд'),
                    ('Д4*.', 'sin x = 0,5   [0; 2π]-д   хэдэн шийд?')], s=21),
    ],
}

# ── 2-р хэсэг ─────────────────────────────────────────────────────────────

b6 = {
    'id': 6, 'title': 'a sin x, sin bx', 'minutes': 30, 'row': r'Далайц $|a|$; үе $\frac{2\pi}{|b|}$',
    'full': 'y = a sin bx хувиргалт',
    'tex': r'$y=a\sin x$ — далайц $|a|$ (босоо сунгалт). $y=\sin bx$ — үе $\frac{2\pi}{|b|}$ (хэвтээ шахалт). $y=\sin x+c$ — босоо шилжилт. '
           r'$y=2\sin x$: $E=[-2;2]$; $y=\sin2x$: $T=\pi$; $y=3\cos\frac x2$: далайц 3, $T=4\pi$.',
    'notes': ('8-р долоо хоногийн af(x), f(ax) хувиргалтын тусгай тохиолдол. Физикт: дуу, гэрлийн долгион.'),
    'steps': [
        {'header': 'a sin x,  sin bx'},
        *trig_axes(OX, OY, UX, 70, ymax=2.5), pen('gray'), w('2', OX - 24, OY - 140 + 6, 14),
        *plot(math.sin, 0, 2 * PI, OX, OY, UX, 70, 'gray'), *plot(lambda x: 2 * math.sin(x), 0, 2 * PI, OX, OY, UX, 70, 'red'),
        *plot(lambda x: math.sin(2 * x), 0, 2 * PI, OX, OY, UX, 70, 'blue'),
        pen('red'), w('2 sin x', 380, 300, 21), pen('blue'), w('sin 2x', 380, 360, 21),
        pen('black'), ls(['далайц  |a|', 'үе  2π / |b|'], 380, 450, 21, 56),
        pen('gray'), w('3 cos(x/2):   3,   4π', 380, 590, 19),
    ],
}

b7 = {
    'id': 7, 'title': 'Урвуу тригонометр функц', 'minutes': 30, 'row': r'$\arcsin$, $\arccos$, $\mathrm{arctg}$ — мужийг хязгаарлаж',
    'full': 'Тригонометрийн урвуу функц',
    'tex': r'$\sin$ нэг утгатай биш — $[-\frac\pi2;\frac\pi2]$-д хязгаарлаж урвуу: $\arcsin a=\theta$ ⇔ $\sin\theta=a$, $\theta\in[-\frac\pi2;\frac\pi2]$, $a\in[-1;1]$. '
           r'$\arccos a\in[0;\pi]$; $\mathrm{arctg}\,a\in(-\frac\pi2;\frac\pi2)$, $a\in\mathbb R$. Тооцоолуур: $\sin^{-1}$.',
    'notes': ('7-р долоо хоногийн урвуу функцийн нөхцөл (нэг утгатай болгох). sin⁻¹ x ≠ 1/sin x!'),
    'steps': [
        {'header': 'Урвуу тригонометр функц'},
        pen('black'), {'grid': {'at': [380, 290], 'cols': 3, 'rows': 4, 'cell': [230, 54], 'size': 19,
                                'labels': ['функц', 'a', 'утга', 'arcsin a', '[-1; 1]', '[-π/2; π/2]', 'arccos a', '[-1; 1]', '[0; π]', 'arctg a', 'R', '(-π/2; π/2)']}},
        pause(500),
        pen('red'), w('arcsin a = θ   ⇔   sin θ = a,   θ ∈ [-π/2; π/2]', 380, 560, 20),
        pen('gray'), w('sin⁻¹ x  ≠  1 / sin x', 380, 630, 19),
    ],
}

b8 = {
    'id': 8, 'title': 'Утгууд', 'minutes': 25, 'row': r'$\arcsin\frac12=\frac\pi6$; $\arccos\left(-\frac12\right)=\frac{2\pi}3$',
    'full': 'Урвуу тригонометр функцийн утга',
    'tex': r'$\arcsin\frac12=\frac\pi6$; $\arcsin\left(-\frac{\sqrt3}2\right)=-\frac\pi3$; $\arccos\left(-\frac12\right)=\frac{2\pi}3$; $\mathrm{arctg}(-1)=-\frac\pi4$; $\mathrm{arctg}\sqrt3=\frac\pi3$. '
           r'$\sin\left(\arccos\frac35\right)=\frac45$ (I мөч). $\arcsin2$ — тодорхойгүй.',
    'notes': ('arccos сөрөг аргументад — II мөч (π - α). arcsin сөрөгт — сөрөг өнцөг. Утгын мужийг заавал шалга.'),
    'steps': [
        {'header': 'Утгууд'},
        pen('blue'), ls(['arcsin 1/2  =  π/6', 'arcsin (-√3/2)  =  -π/3', 'arccos (-1/2)  =  2π/3', 'arctg (-1)  =  -π/4', 'arctg √3  =  π/3'], 380, 300, 21, 56),
        pause(500),
        pen('red'), w('sin (arccos 3/5)  =  4/5', 1000, 300, 21),
        pen('gray'), w('arcsin 2  —  тодорхойгүй', 1000, 380, 19),
    ],
}

b9 = {
    'id': 9, 'title': 'Бие даалт 2', 'minutes': 30, 'row': r'Хувиргалт, урвуу функц',
    'tex': r'\textbf{Д1.} Далайц, үе: $y=4\sin3x$; $y=-\cos\frac x3$; $y=2\,\mathrm{tg}\,2x$ (үе). \ \textbf{Д2.} $\arcsin\frac{\sqrt2}2$, $\arccos0$, $\mathrm{arctg}\frac{\sqrt3}3$, $\arccos(-1)$. \ '
           r'\textbf{Д3.} $\cos\left(\arcsin\frac5{13}\right)$. \ \textbf{Д4*.} $\arcsin x+\arccos x=\frac\pi2$-г $x=\frac12$ дээр шалга.',
    'talk': r'Д1: 4, $\frac{2\pi}3$; 1, $6\pi$; $\frac\pi2$. Д2: $\frac\pi4$, $\frac\pi2$, $\frac\pi6$, $\pi$. Д3: $\frac{12}{13}$. Д4: $\frac\pi6+\frac\pi3=\frac\pi2$.',
    'notes': 'Д1: tg-ийн үе π/|b|.',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', 'далайц,  үе:    4 sin 3x;    -cos(x/3);    2 tg 2x'), ('Д2.', 'arcsin(√2/2),    arccos 0,    arctg(√3/3),    arccos(-1)'),
                    ('Д3.', 'cos (arcsin 5/13)'), ('Д4*.', 'arcsin x + arccos x = π/2   (x = 1/2)')], s=20),
    ],
}

b10 = {
    'id': 10, 'title': 'Дүгнэлт', 'minutes': 30, 'row': 'Гол санаа, гэрийн даалгавар',
    'full': 'Дүгнэлт ба гэрийн даалгавар',
    'tex': r'$\sin$, $\cos$: үе $2\pi$, $E=[-1;1]$; $\mathrm{tg}$: үе $\pi$, асимптот; $a\sin bx$: далайц $|a|$, үе $\frac{2\pi}{|b|}$; $\arcsin\in[-\frac\pi2;\frac\pi2]$, $\arccos\in[0;\pi]$.',
    'notes': ('Хариу (багшид): Г1: далайц 3, үе π, E = [-2; 4]. Г2: arcsin(-1/2) = -π/6, arccos(-√3/2) = 5π/6, arctg 1 = π/4. '
              'Г3: tg(arccos 4/5) = 3/4. Г4*: |x/2| > 1 үед шийдгүй; [-2; 2]-д графикууд нэг удаа огтлолцоно (x ≈ 1,03) — 1 шийд.'),
    'steps': summary(['sin, cos:   T = 2π,   E = [-1; 1]', 'tg:   T = π,   x ≠ π/2 + kπ', 'a sin bx:   далайц |a|,   үе 2π/|b|', 'arcsin ∈ [-π/2; π/2],   arccos ∈ [0; π]'],
                     ['Г1.    y = 3 sin 2x + 1:   далайц,  үе,  E', 'Г2.    arcsin(-1/2),    arccos(-√3/2),    arctg 1', 'Г3.    tg (arccos 4/5)',
                      'Г4*.  cos x = x/2   хэдэн шийдтэй  (графикаар)?']),
}

build(WEEK, TITLE, parts2('sin, cos, tg-ийн график', 'Хувиргалт, урвуу функц'), [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10],
      homework_tex=r'\textbf{Г1.} Далайц, үе. \ \textbf{Г2.} Урвуу утгууд. \ \textbf{Г3.} $\mathrm{tg}(\arccos\frac45)$. \ \textbf{Г4*.} Графикаар шийдийн тоо.',
      answers_tex=r'Г1 — 3; $\pi$; $[-2;4]$. \ Г2 — $-\frac\pi6$; $\frac{5\pi}6$; $\frac\pi4$. \ Г3 — $\frac34$. \ Г4 — 1.')
