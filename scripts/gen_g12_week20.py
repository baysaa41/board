#!/usr/bin/env python3
"""12-р ангийн математик · 20-р долоо хоног · (eˣ)' = eˣ, (ln x)' = 1/x, (aˣ)', (sin x)' = cos x, (cos x)' = -sin x, (tg x)' = 1/cos²x; тогтмол, нийлбэр, ялгаврын дүрэм; шүргэгчийн хэрэглээ"""
import math
from g12 import *

WEEK = 20
DATE = wdate(WEEK)
TITLE = 'Үндсэн функцүүдийн уламжлал'

b1 = {
    'id': 1, 'title': 'Нээлт', 'minutes': 15, 'row': r'Уламжлал нь өөртэйгөө тэнцүү функц бий юу?',
    'tex': r'\textcolor{mmorange}{\textbf{Асуулт:}} $f^{\prime}=f$ байх функц бий юу? $y=2^x$: $x=0$ цэгт налалт $\approx0{,}69$; $y=3^x$: $\approx1{,}10$. Налалт яг 1 байх суурь?',
    'talk': r'Суурь $e\approx2{,}718$: $y=e^x$-ийн $(0;1)$ цэгийн налалт 1, бүх цэгт налалт $=$ утга: $(e^x)^{\prime}=e^x$.',
    'notes': ('5-р долоо хоногийн e тоо. Налалтыг тооцоолуураар: (2^0,001 - 1)/0,001 ≈ 0,693 = ln 2.'),
    'steps': [
        *ma_opening(WEEK, 'Үндсэн функцүүдийн уламжлал', DATE),
        *axes(1150, 560, 200, 200, 280, 40, labels=False),
        pen('gray', 'bold'), *curve(lambda x: 2 ** x, -2.5, 2.2, 1150, 560, 70, 60, 60, ymax=4.6), pen('blue', 'bold'), *curve(lambda x: 3 ** x, -2.5, 1.35, 1150, 560, 70, 60, 60, ymax=4.6),
        pen('red', 'bold'), *curve(math.exp, -2.5, 1.5, 1150, 560, 70, 60, 60, ymax=4.6), pen('red'), *curve(lambda x: 1 + x, -1, 1.5, 1150, 560, 70, 60, 20),
        pen('black'), ls(['2ˣ:   налалт(0) ≈ 0,69', '3ˣ:   налалт(0) ≈ 1,10', 'eˣ:   налалт(0) = 1'], 380, 300, 21, 58),
        pause(700),
        pen('red'), w("(eˣ)'  =  eˣ", 380, 500, 24, boxed=True),
    ],
}

b2 = {
    'id': 2, 'title': 'Илтгэгч, логарифм', 'minutes': 30, 'row': r"$(e^x)'=e^x$; $(a^x)'=a^x\ln a$; $(\ln x)'=\frac1x$",
    'full': 'Илтгэгч ба логарифм функцийн уламжлал',
    'tex': r"\fbox{$(e^x)'=e^x$}, \fbox{$(a^x)'=a^x\ln a$} ($a^x=e^{x\ln a}$), \fbox{$(\ln x)'=\frac1x$} (урвуу функц), $(\log_ax)'=\frac1{x\ln a}$. "
           r"$(5e^x-3\ln x)'=5e^x-\frac3x$; $(2^x)'=2^x\ln2$.",
    'notes': ('ln x-ийн уламжлал — урвуу функцийн уламжлал: y = ln x ⇔ x = eʸ → dx/dy = eʸ = x.'),
    'steps': [
        {'header': 'Илтгэгч, логарифм'},
        pen('red', 'bold'), ls(["(eˣ)'  =  eˣ", "(aˣ)'  =  aˣ ln a", "(ln x)'  =  1/x", "(logₐx)'  =  1/(x ln a)"], 380, 300, 22, 58),
        pause(500),
        pen('blue'), ls(["(5eˣ - 3 ln x)'  =  5eˣ - 3/x", "(2ˣ)'  =  2ˣ ln 2"], 380, 560, 21, 56),
    ],
}

b3 = {
    'id': 3, 'title': 'sin, cos', 'minutes': 30, 'row': r"$(\sin x)'=\cos x$; $(\cos x)'=-\sin x$ (радиан!)",
    'full': 'sin ба cos-ийн уламжлал',
    'tex': r"\fbox{$(\sin x)'=\cos x$}, \fbox{$(\cos x)'=-\sin x$} — $x$ радианаар. Графикаас: $\sin$-ийн налалт $x=0$-д 1 $=\cos0$, $x=\frac\pi2$-д 0 $=\cos\frac\pi2$. "
           r"Тодорхойлолтоор: $\lim_{h\to0}\frac{\sin h}h=1$ ашиглан.",
    'notes': ('Градусаар бол π/180 үржигдэхүүн гарна — радиан «байгалийн» нэгж.'),
    'steps': [
        {'header': 'sin, cos'},
        *axes(950, 470, 20, 470, 110, 110, labels=False), pen('red', 'bold'), *curve(math.sin, 0, 2 * math.pi, 950, 470, 70, 80, 80),
        pen('blue', 'bold'), *curve(math.cos, 0, 2 * math.pi, 950, 470, 70, 80, 80),
        pen('red', 'bold'), ls(["(sin x)'  =  cos x", "(cos x)'  =  -sin x"], 380, 300, 23, 64),
        pause(500),
        pen('gray'), w('x — радианаар!', 380, 460, 20),
    ],
}

b4 = {
    'id': 4, 'title': 'tg ба бусад', 'minutes': 25, 'row': r"$(\mathrm{tg}\,x)'=\frac1{\cos^2x}=\sec^2x$",
    'full': 'tg, ctg-ийн уламжлал',
    'tex': r"\fbox{$(\mathrm{tg}\,x)'=\frac1{\cos^2x}=1+\mathrm{tg}^2x$}, $(\mathrm{ctg}\,x)'=-\frac1{\sin^2x}$ (ногдворын дүрмээр — 21-р долоо хоног). "
           r"$(3\,\mathrm{tg}\,x-2\cos x)'=\frac3{\cos^2x}+2\sin x$.",
    'notes': ('Хүснэгтийг сурагчид картанд бичнэ.'),
    'steps': [
        {'header': 'tg ба бусад'},
        pen('black'), {'grid': {'at': [380, 290], 'cols': 2, 'rows': 7, 'cell': [220, 46], 'size': 19,
                                'labels': ['f(x)', "f'(x)", 'xⁿ', 'n xⁿ⁻¹', 'eˣ', 'eˣ', 'ln x', '1/x', 'sin x', 'cos x', 'cos x', '-sin x', 'tg x', '1/cos²x']}},
        pause(500),
        pen('blue'), w("(3 tg x - 2 cos x)'  =  3/cos²x + 2 sin x", 900, 400, 20),
    ],
}

b5 = {
    'id': 5, 'title': 'Бие даалт', 'minutes': 25, 'row': r'Хүснэгт ба дүрэм',
    'tex': r"\textbf{Д1.} $4e^x+x^3$. \ \textbf{Д2.} $2\sin x-5\cos x$. \ \textbf{Д3.} $\ln x+\log_2x$. \ \textbf{Д4*.} $f(x)=e^x-\ln x$ — $f'(1)$, шүргэгч $x=1$-д.",
    'talk': r"Д1: $4e^x+3x^2$. Д2: $2\cos x+5\sin x$. Д3: $\frac1x+\frac1{x\ln2}$. Д4: $f'(1)=e-1$, $f(1)=e$: $y=e+(e-1)(x-1)$.",
    'notes': 'Д4*: y - y₀ = f′(x₀)(x - x₀).',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', '4eˣ + x³'), ('Д2.', '2 sin x - 5 cos x'), ('Д3.', 'ln x + log₂x'), ("Д4*.", "f = eˣ - ln x:   f'(1),   шүргэгч x = 1-д")], s=22),
    ],
}

# ── 2-р хэсэг ─────────────────────────────────────────────────────────────

b6 = {
    'id': 6, 'title': 'Дүрмүүд', 'minutes': 25, 'row': r"$(cf)'=cf'$; $(f\pm g)'=f'\pm g'$",
    'full': 'Уламжлал олох үндсэн дүрэм',
    'tex': r"$(cf)'=cf'$, $(f\pm g)'=f'\pm g'$ (11-р анги). $(3e^x+2\sin x-\frac4x)'=3e^x+2\cos x+\frac4{x^2}$. "
           r"$(\ln x^3)'=(3\ln x)'=\frac3x$ — логарифмын чанараар эхлээд хялбарчил.",
    'notes': ('ln(x³) = 3 ln x — давхар функцээс өмнө.'),
    'steps': [
        {'header': 'Дүрмүүд'},
        pen('red', 'bold'), ls(["(cf)'  =  c f'", "(f ± g)'  =  f' ± g'"], 380, 300, 22, 60),
        pause(500),
        pen('blue'), ls(["(3eˣ + 2 sin x - 4/x)'  =  3eˣ + 2 cos x + 4/x²", "(ln x³)'  =  (3 ln x)'  =  3/x"], 380, 440, 20, 60),
    ],
}

b7 = {
    'id': 7, 'title': 'Шүргэгч, экстремум', 'minutes': 30, 'row': r"$f'(x_0)$; $f'=0$",
    'full': 'Шинэ функцүүдийн хэрэглээ',
    'tex': r"$y=\sin x$-ийн $x=\pi$ цэгийн шүргэгч: $y'=\cos\pi=-1$ → $y=-(x-\pi)=\pi-x$. $f(x)=e^x-x$: $f'=e^x-1=0$ → $x=0$, min $f(0)=1$ → $e^x\ge1+x$. "
           r"$f(x)=x-\ln x$: $f'=1-\frac1x=0$ → $x=1$, min 1.",
    'notes': ('eˣ ≥ 1 + x — алдартай тэнцэтгэл биш, графикаар (1-р самбарын шүргэгч).'),
    'steps': [
        {'header': 'Шүргэгч, экстремум'},
        pen('black'), w("y = sin x,   x = π:   y' = cos π = -1", 380, 300, 21),
        pen('blue'), w('шүргэгч:   y = π - x', 420, 360, 21),
        pause(500),
        pen('black'), w("f = eˣ - x:   f' = eˣ - 1 = 0   →   x = 0", 380, 450, 21),
        pen('blue'), w('min f(0) = 1    →    eˣ ≥ 1 + x', 420, 510, 21),
        pen('gray'), w("f = x - ln x:   x = 1,   min 1", 380, 600, 19),
    ],
}

b8 = {
    'id': 8, 'title': 'Хурд, өсөлт', 'minutes': 25, 'row': r'Хэлбэлзэл $x=A\sin t$; өсөлт $N=N_0e^{kt}$',
    'full': 'Хэрэглээ: хэлбэлзэл ба өсөлт',
    'tex': r"Пүрш: $x=5\sin t$ (см) → хурд $v=5\cos t$, хурдатгал $a=-5\sin t=-x$. Бактери $N=1000e^{t}$ → $N'=N$ — өсөлтийн хурд хэмжээтэйгээ пропорциональ (31-р долоо хоногийн дифференциал тэгшитгэл).",
    'notes': ('a = -x — гармоник хэлбэлзлийн тэгшитгэл.'),
    'steps': [
        {'header': 'Хурд, өсөлт'},
        pen('black'), w('x = 5 sin t', 380, 300, 21),
        pen('blue'), ls(["v = x' = 5 cos t", "a = v' = -5 sin t = -x"], 420, 360, 21, 56),
        pause(500),
        pen('black'), *ex(['N = 1000 e', ('^', 't')], 380, 500, 21),
        pen('blue'), w("N' = N   →   хурд ~ хэмжээ", 420, 560, 21),
    ],
}

b9 = {
    'id': 9, 'title': 'Бие даалт 2', 'minutes': 30, 'row': r'Хэрэглээ',
    'tex': r"\textbf{Д1.} $y=\cos x$-ийн $x=\frac\pi2$ дахь шүргэгч. \ \textbf{Д2.} $f(x)=2x-e^x$ — экстремум. \ \textbf{Д3.} $f(x)=x^2-2\ln x$ ($x>0$) — min. \ "
           r"\textbf{Д4*.} $y=\ln x$-ийн эхийг дайрах шүргэгч.",
    'talk': r"Д1: $y'=-1$: $y=\frac\pi2-x$. Д2: $2-e^x=0$ → $x=\ln2$, max $2\ln2-2$. Д3: $2x-\frac2x=0$ → $x=1$, min 1. Д4: $(a;\ln a)$-д $y=\ln a+\frac1a(x-a)$, $0=\ln a-1$ → $a=e$: $y=\frac xe$.",
    'notes': 'Д4*: шүргэх цэгийг үл мэдэгдэгчээр.',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', 'y = cos x,   x = π/2:   шүргэгч'), ('Д2.', 'f = 2x - eˣ:   экстремум'), ('Д3.', 'f = x² - 2 ln x:   min'), ('Д4*.', 'y = ln x-ийн  эхийг дайрах шүргэгч')], s=22),
    ],
}

b10 = {
    'id': 10, 'title': 'Дүгнэлт', 'minutes': 30, 'row': 'Гол санаа, гэрийн даалгавар',
    'full': 'Дүгнэлт ба гэрийн даалгавар',
    'tex': r"$(e^x)'=e^x$, $(a^x)'=a^x\ln a$, $(\ln x)'=\frac1x$, $(\sin x)'=\cos x$, $(\cos x)'=-\sin x$, $(\mathrm{tg}\,x)'=\frac1{\cos^2x}$; нийлбэр, тогтмол.",
    'notes': ("Хариу (багшид): Г1: (3eˣ - ln x)′ = 3eˣ - 1/x. Г2: (sin x + cos x)′ = cos x - sin x = 0 → x = π/4 (max √2). Г3: y = x + 1 (y = eˣ, x = 0). Г4*: 10ˣ ln 10."),
    'steps': summary(["(eˣ)' = eˣ,    (ln x)' = 1/x", "(aˣ)' = aˣ ln a", "(sin x)' = cos x,   (cos x)' = -sin x", "(tg x)' = 1/cos²x"],
                     ['Г1.    3eˣ - ln x', 'Г2.    f = sin x + cos x,   [0; π/2]:   max', 'Г3.    y = eˣ-ийн  x = 0  дахь шүргэгч', "Г4*.  (10ˣ)'"]),
}

build(WEEK, TITLE, parts2('eˣ, ln x, sin, cos, tg', 'Дүрэм, хэрэглээ'), [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10],
      homework_tex=r'\textbf{Г1.} Нийлбэр. \ \textbf{Г2.} Max. \ \textbf{Г3.} Шүргэгч. \ \textbf{Г4*.} $a^x$.',
      answers_tex=r"Г1 — $3e^x-\frac1x$. \ Г2 — $x=\frac\pi4$, $\sqrt2$. \ Г3 — $y=x+1$. \ Г4 — $10^x\ln10$.")
