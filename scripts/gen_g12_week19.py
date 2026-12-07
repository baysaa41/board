#!/usr/bin/env python3
"""12-р ангийн математик · 19-р долоо хоног · Хялбарчлах, утга олох; адилтгал батлах; тригонометр тэгшитгэл: ерөнхий шийд, завсар дахь шийд; квадрат, задлах, давхар өнцөг, туслах өнцөг, sec/ctg агуулсан"""
import math
from g12 import *

WEEK = 19
DATE = wdate(WEEK)
TITLE = 'Тригонометрийн тэгшитгэл'

PI = math.pi

b1 = {
    'id': 1, 'title': 'Нээлт', 'minutes': 15, 'row': r'$\sin2x=\cos x$ — $[0;2\pi]$-д хэдэн шийд?',
    'tex': r'\textcolor{mmorange}{\textbf{Асуулт:}} $\sin2x=\cos x$-ийг бод. Хоёр талыг $\cos x$-д хувааж болох уу? $y=\sin2x$ ба $y=\cos x$-ийн графикийг төсөөл.',
    'talk': r'$2\sin x\cos x-\cos x=0$ → $\cos x(2\sin x-1)=0$: $\cos x=0$ — $\frac\pi2$, $\frac{3\pi}2$; $\sin x=\frac12$ — $\frac\pi6$, $\frac{5\pi}6$. 4 шийд. $\cos x$-д хуваавал 2 шийд алдана!',
    'notes': ('11-р ангийн 17-р долоо хоногийн хялбар тэгшитгэл + 18-р долоо хоногийн давхар өнцөг.'),
    'steps': [
        *ma_opening(WEEK, 'Тригонометр тэгшитгэл', DATE),
        *axes(950, 470, 20, 470, 110, 110, labels=False), pen('red', 'bold'), *curve(lambda x: math.sin(2 * x), 0, 2 * PI, 950, 470, 70, 80, 120),
        pen('blue', 'bold'), *curve(math.cos, 0, 2 * PI, 950, 470, 70, 80, 120),
        pen('black'), w('sin 2x = cos x,    [0; 2π]', 380, 300, 21),
        pause(700),
        pen('blue'), ls(['cos x (2 sin x - 1) = 0', 'π/2,  3π/2,   π/6,  5π/6'], 380, 380, 20, 56),
        pen('red'), w('cos x-д хуваах  ✗', 380, 520, 20),
    ],
}

b2 = {
    'id': 2, 'title': 'Ерөнхий шийд', 'minutes': 30, 'row': r'$\sin x=a$: $(-1)^k\arcsin a+k\pi$; $\cos x=a$: $\pm\arccos a+2k\pi$; $\mathrm{tg}\,x=a$: $\mathrm{arctg}\,a+k\pi$',
    'full': 'Хялбар тригонометр тэгшитгэлийн ерөнхий шийд',
    'tex': r'$\sin x=a$ ($|a|\le1$): $x=\arcsin a+2k\pi$ эсвэл $\pi-\arcsin a+2k\pi$; $\cos x=a$: $x=\pm\arccos a+2k\pi$; $\mathrm{tg}\,x=a$: $x=\mathrm{arctg}\,a+k\pi$, $k\in\mathbb Z$. '
           r'$\cos x=\frac{\sqrt2}2$: $x=\pm\frac\pi4+2k\pi$.',
    'notes': ('Хөтөлбөрт: завсар дахь шийд гол; ерөнхий хэлбэр — үүнийг олох хэрэгсэл.'),
    'steps': [
        {'header': 'Ерөнхий шийд'},
        pen('red', 'bold'), ls(['sin x = a:   arcsin a + 2kπ,    π - arcsin a + 2kπ', 'cos x = a:   ± arccos a + 2kπ', 'tg x = a:   arctg a + kπ'], 380, 300, 20, 60),
        pause(500),
        pen('blue'), w('cos x = √2/2:    x = ± π/4 + 2kπ', 380, 500, 21),
        pen('gray'), w('k ∈ Z', 380, 570, 19),
    ],
}

b3 = {
    'id': 3, 'title': 'Завсар дахь шийд', 'minutes': 30, 'row': r'$k$-д утга өгч завсарт орохыг шүүх',
    'full': 'Өгсөн завсар дахь бүх шийд',
    'tex': r'$\mathrm{tg}\,2x=1$, $[0;2\pi]$: $2x=\frac\pi4+k\pi$ → $x=\frac\pi8+\frac{k\pi}2$, $k=0..3$: $\frac\pi8$, $\frac{5\pi}8$, $\frac{9\pi}8$, $\frac{13\pi}8$. '
           r'$\sin\left(x-\frac\pi6\right)=\frac12$, $[0;2\pi]$: $x-\frac\pi6=\frac\pi6$ эсвэл $\frac{5\pi}6$ → $\frac\pi3$, $\pi$.',
    'notes': ('Аргумент kx — үе k дахин богино → шийд олон.'),
    'steps': [
        {'header': 'Завсар дахь шийд'},
        pen('black'), w('tg 2x = 1,    [0; 2π]', 380, 300, 21),
        pen('blue'), ls(['x = π/8 + kπ/2,    k = 0, 1, 2, 3', 'π/8,   5π/8,   9π/8,   13π/8'], 420, 360, 20, 56),
        pause(500),
        pen('black'), w('sin(x - π/6) = 1/2,    [0; 2π]', 380, 500, 21),
        pen('blue'), w('x - π/6 = π/6,  5π/6   →   π/3,   π', 420, 560, 20),
    ],
}

b4 = {
    'id': 4, 'title': 'Квадрат ба задлах', 'minutes': 30, 'row': r'$t=\sin x$; нийтлэг үржигдэхүүн',
    'full': 'Квадрат тэгшитгэлд шилжих, үржигдэхүүнд задлах',
    'tex': r'$2\cos^2x+\sin x-1=0$: $2(1-\sin^2x)+\sin x-1=0$ → $2\sin^2x-\sin x-1=0$ → $\sin x=1$ ($\frac\pi2$), $-\frac12$ ($\frac{7\pi}6$, $\frac{11\pi}6$). '
           r'$\sin x\cos x=\frac12\sin x$: $\sin x(\cos x-\frac12)=0$ → $0$, $\pi$, $2\pi$, $\frac\pi3$, $\frac{5\pi}3$.',
    'notes': ('Хоёр талыг sin x-д хуваахгүй — үржигдэхүүнд задал.'),
    'steps': [
        {'header': 'Квадрат ба задлах'},
        pen('black'), w('2cos²x + sin x - 1 = 0', 380, 300, 21),
        pen('blue'), ls(['2 sin²x - sin x - 1 = 0', 'sin x = 1:  π/2;     sin x = -1/2:  7π/6,  11π/6'], 420, 360, 20, 56),
        pause(500),
        pen('black'), w('sin x cos x = (1/2) sin x', 380, 500, 21),
        pen('blue'), w('sin x (cos x - 1/2) = 0   →   0,  π,  2π,  π/3,  5π/3', 420, 560, 19),
    ],
}

b5 = {
    'id': 5, 'title': 'Бие даалт', 'minutes': 25, 'row': r'$[0;2\pi]$-д бод',
    'tex': r'$[0;2\pi]$-д: \textbf{Д1.} $2\sin x+\sqrt3=0$. \ \textbf{Д2.} $\cos2x=\frac12$. \ \textbf{Д3.} $\mathrm{tg}^2x=3$. \ \textbf{Д4*.} $\cos2x+3\sin x=2$.',
    'talk': r'Д1: $\frac{4\pi}3$, $\frac{5\pi}3$. Д2: $2x=\pm\frac\pi3+2k\pi$ → $\frac\pi6$, $\frac{5\pi}6$, $\frac{7\pi}6$, $\frac{11\pi}6$. Д3: $\frac\pi3$, $\frac{2\pi}3$, $\frac{4\pi}3$, $\frac{5\pi}3$. '
           r'Д4: $1-2\sin^2x+3\sin x=2$ → $2\sin^2x-3\sin x+1=0$ → $\sin x=1$, $\frac12$: $\frac\pi2$, $\frac\pi6$, $\frac{5\pi}6$.',
    'notes': 'Д4*: cos 2x = 1 - 2 sin²x.',
    'steps': [
        {'header': 'Бие даалт'},
        pen('gray'), w('[0; 2π]', 1050, 260, 19),
        *task_list([('Д1.', '2 sin x + √3 = 0'), ('Д2.', 'cos 2x = 1/2'), ('Д3.', 'tg²x = 3'), ('Д4*.', 'cos 2x + 3 sin x = 2')], s=22),
    ],
}

# ── 2-р хэсэг ─────────────────────────────────────────────────────────────

b6 = {
    'id': 6, 'title': 'Туслах өнцгөөр', 'minutes': 30, 'row': r'$a\sin x+b\cos x=c$ → $R\sin(x+\alpha)=c$',
    'full': 'Туслах өнцгийн аргаар тэгшитгэл бодох',
    'tex': r'$\sin x+\sqrt3\cos x=1$ → $2\sin\left(x+\frac\pi3\right)=1$ → $x+\frac\pi3=\frac\pi6+2k\pi$ эсвэл $\frac{5\pi}6+2k\pi$ → $x=-\frac\pi6+2k\pi$, $\frac\pi2+2k\pi$; $[0;2\pi]$: $\frac\pi2$, $\frac{11\pi}6$. '
           r'$|c|>R$ бол шийдгүй: $3\sin x+4\cos x=6$ — шийдгүй.',
    'notes': ('18-р долоо хоногийн туслах өнцөг. R-ээр шийдтэй эсэхийг шууд.'),
    'steps': [
        {'header': 'Туслах өнцгөөр'},
        pen('black'), w('sin x + √3 cos x = 1', 380, 300, 21),
        pen('blue'), ls(['2 sin(x + π/3) = 1', 'x + π/3 = π/6,   5π/6   (+ 2kπ)', '[0; 2π]:   π/2,   11π/6'], 420, 360, 20, 56),
        pause(500),
        pen('red'), w('3 sin x + 4 cos x = 6:   R = 5 < 6   →   шийдгүй', 380, 560, 20),
    ],
}

b7 = {
    'id': 7, 'title': 'sec, ctg-тэй', 'minutes': 25, 'row': r'$\sin$, $\cos$-руу шилжүүлэх; мужийг шалгах',
    'full': 'sec, cosec, ctg агуулсан тэгшитгэл',
    'tex': r'$\sec^2x=1+\mathrm{tg}\,x$: $1+\mathrm{tg}^2x=1+\mathrm{tg}\,x$ → $\mathrm{tg}\,x(\mathrm{tg}\,x-1)=0$ → $0$, $\pi$, $2\pi$, $\frac\pi4$, $\frac{5\pi}4$. '
           r'$\mathrm{ctg}\,x=\sqrt3$ → $\mathrm{tg}\,x=\frac1{\sqrt3}$ → $\frac\pi6$, $\frac{7\pi}6$. $\mathrm{cosec}\,x=2$ → $\sin x=\frac12$.',
    'notes': ('cos x ≠ 0 (sec), sin x ≠ 0 (ctg, cosec) — гадны шийд хасах.'),
    'steps': [
        {'header': 'sec, ctg-тэй'},
        pen('black'), w('sec²x = 1 + tg x', 380, 300, 21),
        pen('blue'), ls(['1 + tg²x = 1 + tg x   →   tg x (tg x - 1) = 0', '0,  π,  2π,   π/4,  5π/4'], 420, 360, 20, 56),
        pause(500),
        pen('black'), ls(['ctg x = √3   →   π/6,   7π/6', 'cosec x = 2   →   sin x = 1/2'], 380, 500, 20, 56),
    ],
}

b8 = {
    'id': 8, 'title': 'Хялбарчлах, батлах', 'minutes': 25, 'row': r'Тэгшитгэлийн өмнө илэрхийллийг хялбарчлах',
    'full': 'Хялбарчлах ба адилтгал батлах',
    'tex': r'$\frac{\sin2x}{1-\cos^2x}=2\,\mathrm{ctg}\,x$. $\frac{1}{\cos x}-\cos x=\sin x\,\mathrm{tg}\,x$ ($\frac{1-\cos^2x}{\cos x}=\frac{\sin^2x}{\cos x}$). '
           r'Тэгшитгэл: $\frac{\sin2x}{\sin^2x}=2$ → $\mathrm{ctg}\,x=1$ → $\frac\pi4$, $\frac{5\pi}4$.',
    'notes': ('Хялбарчилсны дараа тэгшитгэл энгийн болно.'),
    'steps': [
        {'header': 'Хялбарчлах, батлах'},
        pen('blue'), ls(['sin 2x / (1 - cos²x)  =  2 sin x cos x / sin²x  =  2 ctg x', '1/cos x - cos x  =  sin²x / cos x  =  sin x tg x'], 380, 300, 20, 64),
        pause(500),
        pen('black'), w('sin 2x / sin²x = 2   →   ctg x = 1', 380, 480, 21),
        pen('blue'), w('π/4,   5π/4', 420, 540, 21),
    ],
}

b9 = {
    'id': 9, 'title': 'Бие даалт 2', 'minutes': 30, 'row': r'Холимог тэгшитгэл',
    'tex': r'$[0;2\pi]$-д: \textbf{Д1.} $\sin2x=\sin x$. \ \textbf{Д2.} $\sqrt3\sin x-\cos x=1$. \ \textbf{Д3.} $\mathrm{tg}\,x+\mathrm{ctg}\,x=2$. \ \textbf{Д4*.} $\cos2x=\cos x$.',
    'talk': r'Д1: $\sin x(2\cos x-1)=0$: 0, $\pi$, $2\pi$, $\frac\pi3$, $\frac{5\pi}3$. Д2: $2\sin\left(x-\frac\pi6\right)=1$: $\frac\pi3$, $\pi$. Д3: $\mathrm{tg}^2x-2\mathrm{tg}\,x+1=0$ → $\frac\pi4$, $\frac{5\pi}4$. '
           r'Д4: $2\cos^2x-\cos x-1=0$ → $\cos x=1$, $-\frac12$: 0, $2\pi$, $\frac{2\pi}3$, $\frac{4\pi}3$.',
    'notes': 'Д3: tg x ≠ 0 шаардлагатай.',
    'steps': [
        {'header': 'Бие даалт'},
        pen('gray'), w('[0; 2π]', 1050, 260, 19),
        *task_list([('Д1.', 'sin 2x = sin x'), ('Д2.', '√3 sin x - cos x = 1'), ('Д3.', 'tg x + ctg x = 2'), ('Д4*.', 'cos 2x = cos x')], s=22),
    ],
}

b10 = {
    'id': 10, 'title': 'Дүгнэлт', 'minutes': 30, 'row': 'Гол санаа, гэрийн даалгавар',
    'full': 'Дүгнэлт ба гэрийн даалгавар',
    'tex': r'Ерөнхий шийд → $k$-гаар шүүх; хуваахгүй — задлах; квадрат — $t=\sin x$; туслах өнцөг $R\sin(x+\alpha)=c$, $|c|\le R$; sec, ctg — муж шалгах.',
    'notes': ('Хариу (багшид): Г1: cos x = -√2/2 → 3π/4, 5π/4. Г2: sin 2x = cos 2x → tg 2x = 1 → π/8 + kπ/2: π/8, 5π/8, 9π/8, 13π/8. '
              'Г3: 2 sin²x + 3 cos x = 0 → 2cos²x - 3cos x - 2 = 0 → cos x = -1/2: 2π/3, 4π/3. Г4*: sin x + cos x = √2 → √2 sin(x + π/4) = √2 → π/4.'),
    'steps': summary(['ерөнхий шийд  →  k-гаар шүүх', 'хуваахгүй  →  задлах', 'квадрат:   t = sin x,   |t| ≤ 1', 'a sin x + b cos x = c:   |c| ≤ R'],
                     ['Г1.    2 cos x + √2 = 0', 'Г2.    sin 2x = cos 2x', 'Г3.    2 sin²x + 3 cos x = 0', 'Г4*.  sin x + cos x = √2']),
}

build(WEEK, TITLE, parts2('Ерөнхий шийд, завсар, задлах', 'Туслах өнцөг, sec/ctg, холимог'), [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10],
      homework_tex=r'$[0;2\pi]$-д: \textbf{Г1.} Хялбар. \ \textbf{Г2.} $\mathrm{tg}2x=1$. \ \textbf{Г3.} Квадрат. \ \textbf{Г4*.} Туслах өнцөг.',
      answers_tex=r'Г1 — $\frac{3\pi}4$, $\frac{5\pi}4$. \ Г2 — $\frac\pi8$, $\frac{5\pi}8$, $\frac{9\pi}8$, $\frac{13\pi}8$. \ Г3 — $\frac{2\pi}3$, $\frac{4\pi}3$. \ Г4 — $\frac\pi4$.')
