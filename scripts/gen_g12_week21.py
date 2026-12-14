#!/usr/bin/env python3
"""12-р ангийн математик · 21-р долоо хоног · Үржвэр (uv)' = u'v + uv', ногдвор (u/v)' = (u'v - uv')/v²; давхар функц (гинжин дүрэм); параметрт функц dy/dx = y'(t)/x'(t); далд функц"""
from g12 import *

WEEK = 21
DATE = wdate(WEEK)
TITLE = 'Үржвэр, ногдвор, давхар функцийн уламжлал'

b1 = {
    'id': 1, 'title': 'Нээлт', 'minutes': 15, 'row': r"$(x^2\cdot x^3)'=(x^2)'\cdot(x^3)'$ үнэн үү?",
    'tex': r"\textcolor{mmorange}{\textbf{Асуулт:}} $(x^2\cdot x^3)'$-ийг хоёр аргаар: (1) $x^5$ болгоод; (2) уламжлалуудыг үржүүлээд. Ижил үү?",
    'talk': r"(1) $5x^4$; (2) $2x\cdot3x^2=6x^3$ — өөр! Зөв дүрэм: $(uv)'=u'v+uv'=2x\cdot x^3+x^2\cdot3x^2=5x^4$ ✓.",
    'notes': ('Тэгш өнцөгтийн талбайн өөрчлөлт: (u + du)(v + dv) - uv ≈ v du + u dv — зургаар.'),
    'steps': [
        *ma_opening(WEEK, 'Үржвэр, ногдвор, давхар', DATE),
        pen('black'), ls(["(x² · x³)'  =  (x⁵)'  =  5x⁴", "(x²)' · (x³)'  =  6x³   ✗"], 380, 300, 22, 60),
        pause(700),
        pen('blue'), {'box': [1050, 300, 1250, 450]}, {'box': [1250, 300, 1310, 450]}, {'box': [1050, 450, 1250, 490]},
        pen('gray'), cw('uv', 1150, 380, 20), cw('u dv', 1280, 380, 14), cw('v du', 1150, 476, 15),
        pen('red'), w("(uv)'  =  u'v + uv'", 380, 480, 24, boxed=True),
    ],
}

b2 = {
    'id': 2, 'title': 'Үржвэр', 'minutes': 30, 'row': r"$(uv)'=u'v+uv'$",
    'full': 'Үржвэрийн уламжлал',
    'tex': r"\fbox{$(uv)'=u'v+uv'$}. $(x^2e^x)'=2xe^x+x^2e^x=xe^x(x+2)$; $(x\ln x)'=\ln x+1$; $(e^x\sin x)'=e^x(\sin x+\cos x)$. "
           r"$f=x\ln x$-ийн min: $\ln x+1=0$ → $x=\frac1e$.",
    'notes': ('Нийтлэг үржигдэхүүнээ гаргаж хялбарчлах — экстремум олоход тустай.'),
    'steps': [
        {'header': 'Үржвэр'},
        pen('red', 'bold'), w("(uv)'  =  u'v + uv'", 380, 300, 23, boxed=True),
        pause(500),
        pen('blue'), ls(["(x² eˣ)'  =  2x eˣ + x² eˣ  =  x eˣ (x + 2)", "(x ln x)'  =  ln x + 1", "(eˣ sin x)'  =  eˣ (sin x + cos x)"], 380, 400, 21, 60),
        pen('gray'), w('x ln x:   min  x = 1/e', 380, 600, 19),
    ],
}

b3 = {
    'id': 3, 'title': 'Ногдвор', 'minutes': 30, 'row': r"$\left(\frac uv\right)'=\frac{u'v-uv'}{v^2}$",
    'full': 'Ногдворын уламжлал',
    'tex': r"\fbox{$\left(\frac uv\right)'=\frac{u'v-uv'}{v^2}$}. $(\mathrm{tg}\,x)'=\left(\frac{\sin x}{\cos x}\right)'=\frac{\cos^2x+\sin^2x}{\cos^2x}=\frac1{\cos^2x}$ ✓. "
           r"$\left(\frac{x}{x^2+1}\right)'=\frac{1-x^2}{(x^2+1)^2}$; $\left(\frac{\ln x}x\right)'=\frac{1-\ln x}{x^2}$ → max $x=e$.",
    'notes': ('Хүртвэрт «хасах» — дараалал чухал (u′v эхэлж).'),
    'steps': [
        {'header': 'Ногдвор'},
        pen('red', 'bold'), w("(u/v)'  =  (u'v - uv') / v²", 380, 300, 23, boxed=True),
        pause(500),
        pen('blue'), ls(["(sin x / cos x)'  =  (cos²x + sin²x)/cos²x  =  1/cos²x", "(x/(x² + 1))'  =  (1 - x²)/(x² + 1)²", "(ln x / x)'  =  (1 - ln x)/x²   →   max  x = e"], 380, 400, 20, 60),
    ],
}

b4 = {
    'id': 4, 'title': 'Давхар функц', 'minutes': 35, 'row': r"$(f(g(x)))'=f'(g(x))\cdot g'(x)$",
    'full': 'Давхар функцийн уламжлал (гинжин дүрэм)',
    'tex': r"\fbox{$\left(f(g(x))\right)'=f'(g(x))\cdot g'(x)$} — «гаднахын уламжлал × дотоодын уламжлал». "
           r"$((3x+1)^5)'=15(3x+1)^4$; $(e^{x^2})'=2xe^{x^2}$; $(\ln(x^2+1))'=\frac{2x}{x^2+1}$; $(\sin3x)'=3\cos3x$; $(\cos^2x)'=-2\cos x\sin x=-\sin2x$; $(\sqrt{1-x^2})'=\frac{-x}{\sqrt{1-x^2}}$.",
    'notes': ('dy/dx = dy/du · du/dx — Лейбницийн тэмдэглэгээ.'),
    'steps': [
        {'header': 'Давхар функц'},
        pen('red', 'bold'), w("(f(g(x)))'  =  f'(g(x)) · g'(x)", 380, 300, 22, boxed=True),
        pen('gray'), w('гаднах × дотоод', 900, 304, 19),
        pause(500),
        pen('blue'), ls(["((3x + 1)⁵)'  =  15(3x + 1)⁴", "(exp(x²))'  =  2x · exp(x²)", "(ln(x² + 1))'  =  2x/(x² + 1)", "(sin 3x)'  =  3 cos 3x", "(cos²x)'  =  -2 cos x sin x  =  -sin 2x"], 380, 390, 20, 50),
    ],
}

b5 = {
    'id': 5, 'title': 'Бие даалт', 'minutes': 25, 'row': r'Гурван дүрэм',
    'tex': r"\textbf{Д1.} $x^3\ln x$. \ \textbf{Д2.} $\frac{e^x}{x+1}$. \ \textbf{Д3.} $(2x-1)^7$; $e^{-3x}$; $\ln(\cos x)$. \ \textbf{Д4*.} $f=xe^{-x}$ — max.",
    'talk': r"Д1: $3x^2\ln x+x^2$. Д2: $\frac{xe^x}{(x+1)^2}$. Д3: $14(2x-1)^6$; $-3e^{-3x}$; $-\mathrm{tg}\,x$. Д4: $f'=e^{-x}(1-x)=0$ → $x=1$, max $\frac1e$.",
    'notes': 'Д4*: үржвэр + давхар.',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', 'x³ ln x'), ('Д2.', 'eˣ / (x + 1)'), ('Д3.', '(2x - 1)⁷;      e⁻³ˣ;      ln(cos x)'), ('Д4*.', 'f = x e⁻ˣ:   max')], s=22),
    ],
}

# ── 2-р хэсэг ─────────────────────────────────────────────────────────────

b6 = {
    'id': 6, 'title': 'Холимог', 'minutes': 25, 'row': r'Дүрмүүдийг хослуулах',
    'full': 'Дүрмүүдийг хослуулах',
    'tex': r"$(x^2\sin3x)'=2x\sin3x+3x^2\cos3x$; $\left(\frac{e^{2x}}{x}\right)'=\frac{e^{2x}(2x-1)}{x^2}$; $(\ln\frac{x-1}{x+1})'=\frac1{x-1}-\frac1{x+1}=\frac2{x^2-1}$ (логарифмын чанар). "
           r"Шүргэгч: $y=e^{2x-2}$, $x=1$: $y'=2$ → $y=2x-1$.",
    'notes': ('Эхлээд «ямар бүтэц вэ» — үржвэр, ногдвор, давхар — гэж асуу.'),
    'steps': [
        {'header': 'Холимог'},
        pen('blue'), ls(["(x² sin 3x)'  =  2x sin 3x + 3x² cos 3x", "(e²ˣ / x)'  =  e²ˣ(2x - 1) / x²", "(ln((x - 1)/(x + 1)))'  =  1/(x - 1) - 1/(x + 1)"], 380, 300, 20, 60),
        pause(500),
        pen('black'), w("y = e²ˣ⁻²,   x = 1:   y' = 2", 380, 500, 21),
        pen('blue'), w('шүргэгч:   y = 2x - 1', 420, 560, 21),
    ],
}

b7 = {
    'id': 7, 'title': 'Параметрт функц', 'minutes': 30, 'row': r"$\frac{dy}{dx}=\frac{y'(t)}{x'(t)}$",
    'full': 'Параметрт өгсөн функцийн уламжлал',
    'tex': r"$x=x(t)$, $y=y(t)$: \fbox{$\frac{dy}{dx}=\frac{dy/dt}{dx/dt}$}. Тойрог $x=2\cos t$, $y=2\sin t$: $\frac{dy}{dx}=\frac{2\cos t}{-2\sin t}=-\mathrm{ctg}\,t$; "
           r"$t=\frac\pi4$: $(\sqrt2;\sqrt2)$, налалт $-1$, шүргэгч $y=-x+2\sqrt2$. $x=t^2$, $y=t^3$: $\frac{dy}{dx}=\frac32t$.",
    'notes': ('Хөдөлгөөний зам — параметр t = хугацаа.'),
    'steps': [
        {'header': 'Параметрт функц'},
        pen('red', 'bold'), w('dy/dx  =  (dy/dt) / (dx/dt)', 380, 300, 22, boxed=True),
        pause(500),
        pen('black'), w('x = 2 cos t,   y = 2 sin t', 380, 390, 21),
        pen('blue'), ls(['dy/dx = 2 cos t / (-2 sin t) = -ctg t', 't = π/4:   (√2; √2),   налалт -1'], 420, 450, 20, 56),
        pen('black'), circle(1250, 450, 120), pen('red'), line((1250 + 85 - 110, 450 - 85 - 110), (1250 + 85 + 110, 450 - 85 + 110)), {'dot': [1335, 365, 4]},
        pen('gray'), w('x = t²,   y = t³:   dy/dx = 3t/2', 380, 600, 19),
    ],
}

b8 = {
    'id': 8, 'title': 'Далд функц', 'minutes': 30, 'row': r"$F(x,y)=0$-ийг $x$-ээр дифференциалчлах, $y=y(x)$",
    'full': 'Далд хэлбэрээр өгсөн функцийн уламжлал',
    'tex': r"$x^2+y^2=25$: $2x+2yy'=0$ → $y'=-\frac xy$; $(3;4)$-д $-\frac34$, шүргэгч $y-4=-\frac34(x-3)$. "
           r"$x^2+xy+y^2=7$: $2x+y+xy'+2yy'=0$ → $y'=-\frac{2x+y}{x+2y}$; $(1;2)$-д $-\frac45$.",
    'notes': ('y² → 2y y′ (давхар функц). xy → y + xy′ (үржвэр).'),
    'steps': [
        {'header': 'Далд функц'},
        pen('black'), w('x² + y² = 25', 380, 300, 21),
        pen('blue'), ls(["2x + 2y y' = 0   →   y' = -x/y", '(3; 4):   -3/4'], 420, 360, 20, 56),
        pause(500),
        pen('black'), w('x² + xy + y² = 7', 380, 500, 21),
        pen('blue'), ls(["2x + y + xy' + 2y y' = 0", "y' = -(2x + y)/(x + 2y);    (1; 2):   -4/5"], 420, 560, 20, 56),
    ],
}

b9 = {
    'id': 9, 'title': 'Бие даалт 2', 'minutes': 30, 'row': r'Параметрт, далд',
    'tex': r"\textbf{Д1.} $\sin^3(2x)$. \ \textbf{Д2.} $x=t^2+1$, $y=2t-t^2$ — $\frac{dy}{dx}$, $t=2$-т. \ \textbf{Д3.} $xy=6$ — $y'$, $(2;3)$-т. \ "
           r"\textbf{Д4*.} $y^2=4x$ ($y>0$)-ийн $(1;2)$ цэгийн шүргэгч (далдаар ба шууд).",
    'talk': r"Д1: $6\sin^2(2x)\cos(2x)$. Д2: $\frac{2-2t}{2t}$; $t=2$: $-\frac12$. Д3: $y+xy'=0$ → $-\frac32$. Д4: $2yy'=4$ → $y'=1$: $y=x+1$; шууд $y=2\sqrt x$ → $\frac1{\sqrt x}=1$ ✓.",
    'notes': 'Д4*: хоёр аргаар — ижил хариу.',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', 'sin³(2x)'), ('Д2.', 'x = t² + 1,   y = 2t - t²:   dy/dx,   t = 2'), ('Д3.', "xy = 6:   y',   (2; 3)"), ('Д4*.', 'y² = 4x,   (1; 2):   шүргэгч')], s=22),
    ],
}

b10 = {
    'id': 10, 'title': 'Дүгнэлт', 'minutes': 30, 'row': 'Гол санаа, гэрийн даалгавар',
    'full': 'Дүгнэлт ба гэрийн даалгавар',
    'tex': r"$(uv)'=u'v+uv'$; $\left(\frac uv\right)'=\frac{u'v-uv'}{v^2}$; $(f(g))'=f'(g)g'$; параметрт $\frac{y'_t}{x'_t}$; далд — $y=y(x)$ гэж дифференциалчил.",
    'notes': ("Хариу (багшид): Г1: (x² cos x)′ = 2x cos x - x² sin x. Г2: (x/(x - 1))′ = -1/(x - 1)². Г3: ln(x² + 4)′ = 2x/(x² + 4). "
              "Г4*: x = cos³t, y = sin³t: dy/dx = 3sin²t cos t / (-3cos²t sin t) = -tg t."),
    'steps': summary(["(uv)' = u'v + uv'", "(u/v)' = (u'v - uv')/v²", "(f(g(x)))' = f'(g) · g'", "параметрт:  y'ₜ / x'ₜ;    далд:  y = y(x)"],
                     ["Г1.    x² cos x", "Г2.    x / (x - 1)", "Г3.    ln(x² + 4)", "Г4*.  x = cos³t,   y = sin³t:   dy/dx"]),
}

build(WEEK, TITLE, parts2('Үржвэр, ногдвор, давхар', 'Холимог, параметрт, далд'), [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10],
      homework_tex=r'\textbf{Г1.} Үржвэр. \ \textbf{Г2.} Ногдвор. \ \textbf{Г3.} Давхар. \ \textbf{Г4*.} Параметрт.',
      answers_tex=r"Г1 — $2x\cos x-x^2\sin x$. \ Г2 — $-\frac1{(x-1)^2}$. \ Г3 — $\frac{2x}{x^2+4}$. \ Г4 — $-\mathrm{tg}\,t$.")
