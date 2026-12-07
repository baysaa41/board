#!/usr/bin/env python3
"""12-р ангийн математик · 17-р долоо хоног · sec x = 1/cos x, cosec x = 1/sin x, ctg x = cos x/sin x — муж, үе, утга, график; 1 + tg² = sec², 1 + ctg² = cosec²; arcsin, arccos, arctg-ийн график"""
import math
from g12 import *

WEEK = 17
DATE = wdate(WEEK)
TITLE = 'sec, cosec, ctg ба урвуу функцүүд'

PI = math.pi
OX, OY, UX, UY = 900, 470, 70, 55


def trig_axes(ox=OX, oy=OY, ux=UX, uy=UY, x0=-0.4, x1=2 * PI + 0.4, ymax=3.5,
              ticks=((PI / 2, 'π/2'), (PI, 'π'), (3 * PI / 2, '3π/2'), (2 * PI, '2π'))):
    out = [*axes(ox, oy, -x0 * ux + 10, x1 * ux, ymax * uy, ymax * uy, labels=False), pen('gray')]
    out += [cw(t, ox + v * ux, oy + 26, 15) for v, t in ticks] + [line((ox + v * ux, oy - 6), (ox + v * ux, oy + 6)) for v, _ in ticks]
    out += [w('1', ox - 24, oy - uy + 6, 14), w('-1', ox - 30, oy + uy + 6, 14)]
    return out


def plot(f, a, b, color='red', ox=OX, oy=OY, ux=UX, uy=UY, lo=-3.4, hi=3.4, n=120):
    return [pen(color, 'bold'), *curve(f, a, b, ox, oy, ux, uy, n, lo, hi)]


def asym(xs, ox=OX, oy=OY, ux=UX, uy=UY, h=3.5):
    return [pen('gray')] + [line((ox + x * ux, oy - h * uy), (ox + x * ux, oy + h * uy)) for x in xs]


SEC = lambda x: 1 / math.cos(x)
CSC = lambda x: 1 / math.sin(x)
COT = lambda x: math.cos(x) / math.sin(x)
E = 0.03

b1 = {
    'id': 1, 'title': 'Нээлт', 'minutes': 15, 'row': r'$\frac1{\cos x}$ — хаана тодорхойгүй, ямар утга авах вэ?',
    'tex': r'\textcolor{mmorange}{\textbf{Асуулт:}} $f(x)=\frac1{\cos x}$: $\cos x=0$ үед? $|\cos x|\le1$ тул $|f(x)|$ ямар байх вэ? $x=0$, $\frac\pi3$, $\pi$-д утга?',
    'talk': r'$x=\frac\pi2+k\pi$-д тодорхойгүй (асимптот); $|f|\ge1$. $f(0)=1$, $f\left(\frac\pi3\right)=2$, $f(\pi)=-1$. Энэ — \textbf{секанс}.',
    'notes': ('11-р ангийн sin, cos, tg-ийн график — урвуу (1/f) функцүүдийн суурь.'),
    'steps': [
        *ma_opening(WEEK, 'sec, cosec, ctg', DATE),
        *trig_axes(), *asym([PI / 2, 3 * PI / 2]), *plot(math.cos, -0.3, 2 * PI + 0.3, 'gray'),
        pen('black'), ls(['f = 1 / cos x', 'cos x = 0 ?    |f| ?'], 380, 300, 21, 58),
        pause(700),
        *[s for a, b in ((-0.4, PI / 2 - E), (PI / 2 + E, 3 * PI / 2 - E), (3 * PI / 2 + E, 2 * PI + 0.4)) for s in plot(SEC, a, b, 'red')],
        pen('red'), ls(['x ≠ π/2 + kπ', '|sec x| ≥ 1'], 380, 440, 21, 58),
    ],
}

b2 = {
    'id': 2, 'title': 'Тодорхойлолт', 'minutes': 25, 'row': r'$\sec=\frac1{\cos}$, $\mathrm{cosec}=\frac1{\sin}$, $\mathrm{ctg}=\frac{\cos}{\sin}$',
    'full': 'Секанс, косеканс, котангенс',
    'tex': r'\fbox{$\sec x=\frac1{\cos x}$}, \fbox{$\mathrm{cosec}\,x=\frac1{\sin x}$}, \fbox{$\mathrm{ctg}\,x=\frac{\cos x}{\sin x}=\frac1{\mathrm{tg}\,x}$}. '
           r'$\sec\frac\pi3=2$, $\mathrm{cosec}\frac\pi6=2$, $\mathrm{ctg}\frac\pi4=1$, $\mathrm{ctg}\frac\pi2=0$. Тэмдэг — харгалзах $\cos$, $\sin$, $\mathrm{tg}$-ийнхтэй ижил.',
    'notes': ('Зарим сурах бичигт csc, cot (англи). Тооцоолуурт товч байхгүй — 1/cos-оор.'),
    'steps': [
        {'header': 'Тодорхойлолт'},
        pen('red', 'bold'), ls(['sec x  =  1 / cos x', 'cosec x  =  1 / sin x', 'ctg x  =  cos x / sin x  =  1 / tg x'], 380, 300, 22, 60),
        pause(500),
        pen('blue'), ls(['sec π/3 = 2,     cosec π/6 = 2', 'ctg π/4 = 1,     ctg π/2 = 0'], 380, 520, 21, 58),
    ],
}

b3 = {
    'id': 3, 'title': 'График', 'minutes': 30, 'row': r'Асимптот — $\cos$ ($\sin$)-ийн тэгүүдэд; үе $2\pi$ ($\mathrm{ctg}$ — $\pi$)',
    'full': 'sec, cosec, ctg-ийн график',
    'tex': r'$y=\mathrm{cosec}\,x$: асимптот $x=k\pi$, $E=(-\infty;-1]\cup[1;+\infty)$, үе $2\pi$, сондгой. $y=\mathrm{ctg}\,x$: асимптот $x=k\pi$, $E=\mathbb R$, үе $\pi$, буурах. '
           r'$y=\sec x$ — тэгш, үе $2\pi$.',
    'notes': ('«Урвуу утга»-ын график: f = ±1 цэгүүд хадгалагдана, f → 0 үед 1/f → ∞.'),
    'steps': [
        {'header': 'График'},
        *trig_axes(), *asym([0, PI, 2 * PI]), *plot(math.sin, -0.3, 2 * PI + 0.3, 'gray'),
        *[s for a, b in ((E, PI - E), (PI + E, 2 * PI - E)) for s in plot(CSC, a, b, 'red')],
        *[s for a, b in ((E, PI - E), (PI + E, 2 * PI - E)) for s in plot(COT, a, b, 'blue')],
        pen('red'), w('cosec x', 380, 300, 21), pen('blue'), w('ctg x', 380, 360, 21),
        pen('black'), ls(['cosec:   E = |y| ≥ 1,   T = 2π', 'ctg:   E = R,   T = π,   буурах'], 380, 450, 19, 54),
    ],
}

b4 = {
    'id': 4, 'title': 'Адилтгал', 'minutes': 30, 'row': r'$1+\mathrm{tg}^2x=\sec^2x$; $1+\mathrm{ctg}^2x=\mathrm{cosec}^2x$',
    'full': 'Шинэ функцүүдийн адилтгал',
    'tex': r'$\sin^2+\cos^2=1$-ийг $\cos^2$-д хуваавал \fbox{$1+\mathrm{tg}^2x=\sec^2x$}; $\sin^2$-д хуваавал \fbox{$1+\mathrm{ctg}^2x=\mathrm{cosec}^2x$}. '
           r'$\mathrm{tg}\,\alpha=\frac34$, I мөч → $\sec\alpha=\frac54$, $\cos\alpha=\frac45$. $\mathrm{tg}\,x\cdot\mathrm{ctg}\,x=1$.',
    'notes': ('19-р долоо хоногийн адилтгал батлах, тэгшитгэлд.'),
    'steps': [
        {'header': 'Адилтгал'},
        pen('black'), w('sin²x + cos²x = 1', 380, 300, 21),
        pen('red', 'bold'), ls([': cos²x   →   1 + tg²x = sec²x', ': sin²x   →   1 + ctg²x = cosec²x'], 380, 370, 21, 60),
        pause(500),
        pen('blue'), w('tg α = 3/4,  I мөч:    sec α = 5/4,   cos α = 4/5', 380, 530, 20),
        pen('gray'), w('tg x · ctg x = 1', 380, 600, 19),
    ],
}

b5 = {
    'id': 5, 'title': 'Бие даалт', 'minutes': 25, 'row': r'Утга, адилтгал',
    'tex': r'\textbf{Д1.} $\sec\frac\pi4$, $\mathrm{cosec}\frac{3\pi}2$, $\mathrm{ctg}\frac{5\pi}6$. \ \textbf{Д2.} $\mathrm{ctg}\,x=-\frac{12}5$, II мөч — $\mathrm{cosec}\,x$, $\sin x$. \ '
           r'\textbf{Д3.} Хялбарчил: $\sec^2x-\mathrm{tg}^2x$; $\sin x\cdot\sec x$. \ \textbf{Д4*.} $\sec x=2$, $0\le x<2\pi$.',
    'talk': r'Д1: $\sqrt2$; $-1$; $-\sqrt3$. Д2: $\mathrm{cosec}^2=1+\frac{144}{25}$ → $\frac{13}5$ (II мөч — эерэг); $\sin x=\frac5{13}$. Д3: 1; $\mathrm{tg}\,x$. Д4: $\cos x=\frac12$: $\frac\pi3$, $\frac{5\pi}3$.',
    'notes': 'Д4*: урвуугаар cos-ийн тэгшитгэл.',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', 'sec π/4,    cosec 3π/2,    ctg 5π/6'), ('Д2.', 'ctg x = -12/5,  II мөч   →   cosec x,  sin x'), ('Д3.', 'sec²x - tg²x;      sin x · sec x'),
                    ('Д4*.', 'sec x = 2,    0 ≤ x < 2π')], s=21),
    ],
}

# ── 2-р хэсэг ─────────────────────────────────────────────────────────────

b6 = {
    'id': 6, 'title': 'arcsin, arccos график', 'minutes': 30, 'row': r'$\sin$, $\cos$-ийн хэсгийг $y=x$-д тусгах',
    'full': 'arcsin, arccos-ийн график',
    'tex': r'$y=\arcsin x$ — $y=\sin x$, $\left[-\frac\pi2;\frac\pi2\right]$ хэсгийн $y=x$ дахь тусгал: $D=[-1;1]$, $E=\left[-\frac\pi2;\frac\pi2\right]$, өсөх, сондгой. '
           r'$y=\arccos x$: $D=[-1;1]$, $E=[0;\pi]$, буурах. $\arcsin x+\arccos x=\frac\pi2$.',
    'notes': ('11-р ангийн 16-р долоо хоногт утга олсон; одоо график. Урвуу функцийн график — y = x тэгш хэм.'),
    'steps': [
        {'header': 'arcsin, arccos график'},
        *axes(1260, 500, 120, 130, 200, 120, labels=False),
        pen('gray'), *[w(t, 1260 + 8, 500 - v * 60 + 6, 14) for v, t in ((PI / 2, 'π/2'), (PI, 'π'), (-PI / 2, '-π/2'))], cw('1', 1320, 524, 14), cw('-1', 1200, 524, 14),
        *plot(math.asin, -1, 1, 'red', 1260, 500, 60, 60, -2, 4, 80), *plot(math.acos, -1, 1, 'blue', 1260, 500, 60, 60, -2, 4, 80),
        pen('red'), w('arcsin x', 380, 300, 21), pen('blue'), w('arccos x', 380, 360, 21),
        pen('black'), ls(['arcsin:   D = [-1; 1],   E = [-π/2; π/2],   өсөх', 'arccos:   D = [-1; 1],   E = [0; π],   буурах', 'arcsin x + arccos x = π/2'], 380, 440, 18, 54),
    ],
}

b7 = {
    'id': 7, 'title': 'arctg график', 'minutes': 25, 'row': r'$E=\left(-\frac\pi2;\frac\pi2\right)$; хэвтээ асимптот $y=\pm\frac\pi2$',
    'full': 'arctg-ийн график',
    'tex': r'$y=\mathrm{arctg}\,x$: $D=\mathbb R$, $E=\left(-\frac\pi2;\frac\pi2\right)$, өсөх, сондгой; $x\to\pm\infty$ үед $y\to\pm\frac\pi2$ — хэвтээ асимптот. '
           r'$\mathrm{arcctg}\,x$: $E=(0;\pi)$ — нэмэлт.',
    'notes': ('tg-ийн босоо асимптот → arctg-ийн хэвтээ асимптот (тусгал).'),
    'steps': [
        {'header': 'arctg график'},
        *axes(1150, 470, 300, 300, 140, 140, labels=False),
        pen('gray'), line((850, 470 - PI / 2 * 70), (1450, 470 - PI / 2 * 70)), line((850, 470 + PI / 2 * 70), (1450, 470 + PI / 2 * 70)), w('π/2', 1160, 470 - PI / 2 * 70 - 8, 14), w('-π/2', 1160, 470 + PI / 2 * 70 + 22, 14),
        *plot(math.atan, -4.2, 4.2, 'green', 1150, 470, 70, 70, -2, 2, 80),
        pen('black'), ls(['D = R,    E = (-π/2; π/2)', 'өсөх,   сондгой', 'асимптот  y = ±π/2'], 380, 300, 20, 56),
    ],
}

b8 = {
    'id': 8, 'title': 'Холимог', 'minutes': 25, 'row': r'Урвуу функцийн илэрхийлэл',
    'full': 'Урвуу тригонометр функцтэй илэрхийлэл',
    'tex': r'$\sin(\arccos\frac35)=\frac45$; $\mathrm{tg}(\arcsin\frac5{13})=\frac5{12}$; $\cos(2\arcsin\frac13)=1-\frac29=\frac79$ (18-р долоо хоног); '
           r'$\sec(\mathrm{arctg}\,2)=\sqrt5$; $\arcsin(\sin\frac{5\pi}6)=\frac\pi6$ (мужийг анхаар!).',
    'notes': ('arcsin(sin x) = x зөвхөн [-π/2; π/2]-д. Тэгш өнцөгт гурвалжин зурж бод.'),
    'steps': [
        {'header': 'Холимог'},
        pen('blue'), ls(['sin(arccos 3/5) = 4/5', 'tg(arcsin 5/13) = 5/12', 'sec(arctg 2) = √5'], 380, 300, 21, 58),
        pause(500),
        pen('red'), w('arcsin(sin 5π/6)  =  π/6   (5π/6 биш!)', 380, 500, 21),
        pen('black'), line((1100, 560), (1400, 560), (1400, 360), (1100, 560)), cw('1', 1250, 590, 18), cw('2', 1420, 465, 18), cw('√5', 1230, 450, 18),
    ],
}

b9 = {
    'id': 9, 'title': 'Бие даалт 2', 'minutes': 30, 'row': r'График, урвуу',
    'tex': r'\textbf{Д1.} $y=\sec x$-ийн $[0;2\pi]$ дахь асимптот, min/max утга. \ \textbf{Д2.} $\cos(\mathrm{arctg}\frac34)$; $\mathrm{ctg}(\arcsin\frac{\sqrt3}2)$. \ '
           r'\textbf{Д3.} $\arccos(\cos\frac{4\pi}3)$. \ \textbf{Д4*.} $y=\arcsin(2x-1)$-ийн муж, дүр.',
    'talk': r'Д1: $x=\frac\pi2,\frac{3\pi}2$; $x=0,2\pi$ — 1 (локал min), $x=\pi$ — $-1$ (локал max). Д2: $\frac45$; $\frac1{\sqrt3}$. Д3: $\frac{2\pi}3$. Д4: $0\le x\le1$; $\left[-\frac\pi2;\frac\pi2\right]$.',
    'notes': 'Д3: cos(4π/3) = -1/2 → arccos(-1/2) = 2π/3.',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', 'y = sec x,  [0; 2π]:   асимптот,  min, max'), ('Д2.', 'cos(arctg 3/4);      ctg(arcsin √3/2)'), ('Д3.', 'arccos(cos 4π/3)'),
                    ('Д4*.', 'y = arcsin(2x - 1):   муж,  дүр')], s=21),
    ],
}

b10 = {
    'id': 10, 'title': 'Дүгнэлт', 'minutes': 30, 'row': 'Гол санаа, гэрийн даалгавар',
    'full': 'Дүгнэлт ба гэрийн даалгавар',
    'tex': r'$\sec=\frac1{\cos}$, $\mathrm{cosec}=\frac1{\sin}$, $\mathrm{ctg}=\frac{\cos}{\sin}$; $1+\mathrm{tg}^2=\sec^2$, $1+\mathrm{ctg}^2=\mathrm{cosec}^2$; arcsin, arccos, arctg — $y=x$-д тусгал, мужууд.',
    'notes': ('Хариу (багшид): Г1: sec π/6 = 2/√3, cosec 5π/4 = -√2, ctg 2π/3 = -1/√3. Г2: sec² = 1 + 9 = 10, III мөч (cos < 0) → -√10. '
              'Г3: cosec²x · sin²x = 1. Г4*: катетууд 1, 2, гипотенуз √5 → 1/√5.'),
    'steps': summary(['sec = 1/cos,   cosec = 1/sin,   ctg = cos/sin', '1 + tg² = sec²,    1 + ctg² = cosec²', 'arcsin:  [-π/2; π/2],    arccos:  [0; π]', 'arctg:  (-π/2; π/2),   асимптот ±π/2'],
                     ['Г1.    sec π/6,    cosec 5π/4,    ctg 2π/3', 'Г2.    tg α = 3,   III мөч   →   sec α', 'Г3.    (1 + ctg²x) sin²x = 1   батал', 'Г4*.  sin(arctg 1/2)']),
}

build(WEEK, TITLE, parts2('sec, cosec, ctg', 'Урвуу функцүүдийн график'), [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10],
      homework_tex=r'\textbf{Г1.} Утга. \ \textbf{Г2.} Адилтгал. \ \textbf{Г3.} Батлах. \ \textbf{Г4*.} Урвуу.',
      answers_tex=r'Г1 — $\frac2{\sqrt3}$; $-\sqrt2$; $-\frac1{\sqrt3}$. \ Г2 — $-\sqrt{10}$. \ Г4 — $\frac1{\sqrt5}$.')
