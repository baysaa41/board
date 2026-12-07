#!/usr/bin/env python3
"""12-р ангийн математик · 22-р долоо хоног · Эх функц, ∫ f dx = F + C; хүснэгт: xⁿ, 1/x, eˣ, sin, cos, 1/cos²; шугаман аргумент (ax + b): e^(ax+b), sin(ax+b), cos(ax+b), sec²(ax+b); тодорхой интеграл"""
import math
from g12 import *

WEEK = 22
DATE = wdate(WEEK)
TITLE = 'Тодорхой бус интеграл'

b1 = {
    'id': 1, 'title': 'Нээлт', 'minutes': 15, 'row': r"Уламжлал нь $\cos3x$ байх функц?",
    'tex': r"\textcolor{mmorange}{\textbf{Асуулт:}} $F'(x)=\cos3x$ байх $F$-ийг ол. $\sin3x$ таарах уу? Хэд хэдэн хариу бий юу?",
    'talk': r"$(\sin3x)'=3\cos3x$ — 3 дахин их. $F=\frac13\sin3x$ ✓; $\frac13\sin3x+5$ ч бас — тогтмол $C$.",
    'notes': ('11-р ангийн 26-р долоо хоногийн олон гишүүнтийн интеграл; одоо шинэ функцүүд (20, 21-р долоо хоног).'),
    'steps': [
        *ma_opening(WEEK, 'Тодорхой бус интеграл', DATE),
        pen('black'), w("F'(x) = cos 3x,    F = ?", 380, 300, 22),
        pause(700),
        pen('gray'), w("(sin 3x)' = 3 cos 3x   —   3 дахин их", 380, 380, 20),
        pen('blue'), w('F = (1/3) sin 3x + C', 380, 460, 23, boxed=True),
    ],
}

b2 = {
    'id': 2, 'title': 'Эх функц', 'minutes': 25, 'row': r"$\int f\,dx=F+C$, $F'=f$",
    'full': 'Эх функц ба тодорхой бус интеграл',
    'tex': r"$F'=f$ бол $F$ — $f$-ийн эх функц. \fbox{$\int f(x)\,dx=F(x)+C$}. Шалгах: баруун талын уламжлал = интегралын доорх функц. "
           r"$\int(f\pm g)=\int f\pm\int g$, $\int kf=k\int f$.",
    'notes': ('Үргэлж уламжлалаар шалгуулах дадал.'),
    'steps': [
        {'header': 'Эх функц'},
        pen('red', 'bold'), w('∫ f(x) dx  =  F(x) + C,       F\'(x) = f(x)', 380, 300, 22, boxed=True),
        pause(500),
        pen('black'), ls(['∫ (f ± g) dx  =  ∫ f dx  ±  ∫ g dx', '∫ k f dx  =  k ∫ f dx'], 380, 400, 21, 72),
        pen('gray'), w('шалгах:   уламжлал авна', 380, 560, 20),
    ],
}

b3 = {
    'id': 3, 'title': 'Хүснэгт', 'minutes': 30, 'row': r'Уламжлалын хүснэгтийг урвуугаар',
    'full': 'Үндсэн интегралын хүснэгт',
    'tex': r"$\int x^n=\frac{x^{n+1}}{n+1}$ ($n\ne-1$), $\int\frac1x=\ln|x|$, $\int e^x=e^x$, $\int\sin x=-\cos x$, $\int\cos x=\sin x$, $\int\frac1{\cos^2x}=\mathrm{tg}\,x$ ($+C$). "
           r"$\int(3e^x-\frac2x+\cos x)dx=3e^x-2\ln|x|+\sin x+C$.",
    'notes': ('ln|x| — x < 0 үед ч тодорхойлогдоно.'),
    'steps': [
        {'header': 'Хүснэгт'},
        pen('black'), {'grid': {'at': [380, 290], 'cols': 2, 'rows': 7, 'cell': [220, 56], 'size': 19,
                                'labels': ['f(x)', 'F(x)', 'xⁿ', 'xⁿ⁺¹/(n + 1)', '1/x', 'ln|x|', 'eˣ', 'eˣ', 'sin x', '-cos x', 'cos x', 'sin x', '1/cos²x', 'tg x']}},
        pause(500),
        pen('blue'), ls(['∫ (3eˣ - 2/x + cos x) dx', '= 3eˣ - 2 ln|x| + sin x + C'], 900, 360, 20, 56),
    ],
}

b4 = {
    'id': 4, 'title': 'Шугаман аргумент', 'minutes': 35, 'row': r"$\int f(ax+b)\,dx=\frac1aF(ax+b)+C$",
    'full': 'ax + b аргументтай функцийн интеграл',
    'tex': r"\fbox{$\int f(ax+b)dx=\frac1aF(ax+b)+C$}. $\int e^{2x+1}dx=\frac12e^{2x+1}$; $\int\sin(3x-1)dx=-\frac13\cos(3x-1)$; $\int\cos\frac x2dx=2\sin\frac x2$; "
           r"$\int\sec^2(4x)dx=\frac14\mathrm{tg}\,4x$; $\int(2x+1)^5dx=\frac{(2x+1)^6}{12}$; $\int\frac{dx}{3x+2}=\frac13\ln|3x+2|$.",
    'notes': ('«Дотоодын уламжлал»-д хуваана — гинжин дүрмийн урвуу. Зөвхөн шугаман дотоод функцэд!'),
    'steps': [
        {'header': 'Шугаман аргумент'},
        pen('red', 'bold'), w('∫ f(ax + b) dx  =  (1/a) F(ax + b) + C', 380, 300, 22, boxed=True),
        pause(500),
        pen('blue'), ls(['∫ e²ˣ⁺¹ dx  =  (1/2) e²ˣ⁺¹', '∫ sin(3x - 1) dx  =  -(1/3) cos(3x - 1)', '∫ cos(x/2) dx  =  2 sin(x/2)', '∫ sec²(4x) dx  =  (1/4) tg 4x',
                         '∫ (2x + 1)⁵ dx  =  (2x + 1)⁶ / 12'], 380, 390, 20, 64),
        pen('gray'), w('+ C', 1000, 390, 20),
    ],
}

b5 = {
    'id': 5, 'title': 'Бие даалт', 'minutes': 25, 'row': r'Хүснэгт ба $ax+b$',
    'tex': r"\textbf{Д1.} $\int(4x^3-\frac1x+2)dx$. \ \textbf{Д2.} $\int e^{-x}dx$; $\int e^{5x-2}dx$. \ \textbf{Д3.} $\int\cos(2x+\frac\pi3)dx$; $\int\frac{dx}{\cos^2(3x)}$. \ "
           r"\textbf{Д4*.} $\int\frac{dx}{1-2x}$.",
    'talk': r"Д1: $x^4-\ln|x|+2x+C$. Д2: $-e^{-x}$; $\frac15e^{5x-2}$. Д3: $\frac12\sin(2x+\frac\pi3)$; $\frac13\mathrm{tg}\,3x$. Д4: $-\frac12\ln|1-2x|+C$.",
    'notes': 'Д4*: a = -2 → тэмдэг.',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', '∫ (4x³ - 1/x + 2) dx'), ('Д2.', '∫ e⁻ˣ dx;      ∫ e⁵ˣ⁻² dx'), ('Д3.', '∫ cos(2x + π/3) dx;      ∫ dx / cos²(3x)'), ('Д4*.', '∫ dx / (1 - 2x)')], s=22),
    ],
}

# ── 2-р хэсэг ─────────────────────────────────────────────────────────────

b6 = {
    'id': 6, 'title': 'Тодорхой интеграл', 'minutes': 30, 'row': r"$\int_a^bf\,dx=F(b)-F(a)$",
    'full': 'Шинэ функцүүдийн тодорхой интеграл',
    'tex': r"Ньютон–Лейбниц: $\int_a^bf=F(b)-F(a)$. $\int_0^\pi\sin x\,dx=[-\cos x]_0^\pi=2$; $\int_0^1e^{2x}dx=\frac{e^2-1}2$; $\int_1^e\frac{dx}x=1$; "
           r"$\int_0^{\pi/4}\sec^2x\,dx=1$; $\int_0^{\pi/6}\cos3x\,dx=\frac13$.",
    'notes': ('Тригонометрт радиан. ∫₁ᵉ dx/x = 1 — e-ийн өөр тодорхойлолт.'),
    'steps': [
        {'header': 'Тодорхой интеграл'},
        pen('blue'), *integ('0', 'π', 'sin x dx  =  [-cos x]  =  1 + 1  =  2', 380, 320, 21),
        *integ('0', '1', 'e²ˣ dx  =  (e² - 1)/2', 380, 420, 21),
        *integ('1', 'e', 'dx/x  =  ln e - ln 1  =  1', 380, 520, 21),
        *integ('0', 'π/6', 'cos 3x dx  =  (1/3) sin(π/2)  =  1/3', 380, 620, 21),
    ],
}

b7 = {
    'id': 7, 'title': 'Талбай', 'minutes': 30, 'row': r'Муруй доорх талбай',
    'full': 'Талбай олох',
    'tex': r"$y=\sin x$, $[0;\pi]$ — талбай 2. $y=e^x$, $x=0$, $x=1$, $y=0$: $e-1\approx1{,}72$. $y=\frac1x$, $[1;4]$: $\ln4\approx1{,}39$. "
           r"$y=\cos x$, $[0;\pi]$: $\int=0$ — гэвч талбай $=2$ (тэнхлэгийн доорх хэсгийг эсрэг тэмдгээр).",
    'notes': ('Тэмдэг солигдох үед хувааж бод — 11-р ангид үзсэн.'),
    'steps': [
        {'header': 'Талбай'},
        *axes(1000, 520, 30, 330, 160, 60, labels=False),
        pen('blue'), *[line((1000 + i * 4, 520), (1000 + i * 4, 520 - 140 * math.sin(i * 4 / 100))) for i in range(1, 79)],
        pen('red', 'bold'), *curve(math.sin, 0, 3.1416, 1000, 520, 100, 140, 60),
        pen('black'), ls(['y = sin x,   [0; π]:   S = 2', 'y = eˣ,   [0; 1]:   S = e - 1', 'y = 1/x,   [1; 4]:   S = ln 4'], 380, 300, 20, 56),
        pause(500),
        pen('red'), ls(['y = cos x,  [0; π]:   ∫ = 0,', 'гэхдээ  S = 2'], 380, 500, 20, 56),
    ],
}

b8 = {
    'id': 8, 'title': 'Анхны нөхцөл', 'minutes': 25, 'row': r"$F'=f$, $F(x_0)=y_0$ → $C$",
    'full': 'Анхны нөхцөлөөр C олох',
    'tex': r"$f'(x)=e^{2x}$, $f(0)=3$: $f=\frac12e^{2x}+C$, $\frac12+C=3$ → $C=\frac52$. "
           r"Хурд $v=4\cos2t$, $s(0)=1$: $s=2\sin2t+1$. Налалт $\frac1x$, $(1;2)$-ыг дайрна: $y=\ln x+2$.",
    'notes': ('31-р долоо хоногийн дифференциал тэгшитгэлийн бэлтгэл.'),
    'steps': [
        {'header': 'Анхны нөхцөл'},
        pen('black'), w("f'(x) = e²ˣ,    f(0) = 3", 380, 300, 21),
        pen('blue'), ls(['f = (1/2) e²ˣ + C', '1/2 + C = 3   →   C = 5/2'], 420, 360, 20, 56),
        pause(500),
        pen('black'), w('v = 4 cos 2t,    s(0) = 1', 380, 500, 21),
        pen('blue'), w('s = 2 sin 2t + 1', 420, 560, 21),
    ],
}

b9 = {
    'id': 9, 'title': 'Бие даалт 2', 'minutes': 30, 'row': r'Тодорхой интеграл, $C$',
    'tex': r"\textbf{Д1.} $\int_0^{\pi/2}\cos x\,dx$. \ \textbf{Д2.} $\int_0^{\ln2}e^xdx$. \ \textbf{Д3.} $y=e^{-x}$, $[0;2]$ доорх талбай. \ "
           r"\textbf{Д4*.} $f'(x)=\sin2x$, $f\left(\frac\pi2\right)=0$ → $f$.",
    'talk': r"Д1: 1. Д2: $2-1=1$. Д3: $1-e^{-2}\approx0{,}86$. Д4: $f=-\frac12\cos2x+C$, $\frac12+C=0$ → $f=-\frac12\cos2x-\frac12$.",
    'notes': 'Д4*: cos π = -1.',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', '∫ cos x dx,    [0; π/2]'), ('Д2.', '∫ eˣ dx,    [0; ln 2]'), ('Д3.', 'y = e⁻ˣ,   [0; 2]:   талбай'), ("Д4*.", "f' = sin 2x,    f(π/2) = 0   →   f")], s=22),
    ],
}

b10 = {
    'id': 10, 'title': 'Дүгнэлт', 'minutes': 30, 'row': 'Гол санаа, гэрийн даалгавар',
    'full': 'Дүгнэлт ба гэрийн даалгавар',
    'tex': r"$\int f=F+C$, уламжлалаар шалга; хүснэгт; $\int f(ax+b)=\frac1aF(ax+b)$; $\int_a^b=F(b)-F(a)$; анхны нөхцөл → $C$.",
    'notes': ("Хариу (багшид): Г1: ∫ (x² + eˣ) dx = x³/3 + eˣ + C. Г2: ∫ sin(2x - 1) dx = -(1/2) cos(2x - 1) + C. "
              "Г3: ∫₀^{π/3} sec²x dx = tg(π/3) = √3. Г4*: ∫₀² e^{x/2} dx = 2(e - 1)."),
    'steps': summary(['∫ f dx = F + C,    F\' = f', 'хүснэгт:   xⁿ, 1/x, eˣ, sin, cos, 1/cos²', '∫ f(ax + b) dx = (1/a) F(ax + b)', '∫ₐᵇ f dx = F(b) - F(a)'],
                     ['Г1.    ∫ (x² + eˣ) dx', 'Г2.    ∫ sin(2x - 1) dx', 'Г3.    ∫ sec²x dx,   [0; π/3]', 'Г4*.  ∫ exp(x/2) dx,   [0; 2]']),
}

build(WEEK, TITLE, parts2('Эх функц, хүснэгт, ax + b', 'Тодорхой интеграл, талбай, C'), [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10],
      homework_tex=r'\textbf{Г1.} Хүснэгт. \ \textbf{Г2.} $ax+b$. \ \textbf{Г3.} Тодорхой. \ \textbf{Г4*.} Илтгэгч.',
      answers_tex=r"Г1 — $\frac{x^3}3+e^x+C$. \ Г2 — $-\frac12\cos(2x-1)+C$. \ Г3 — $\sqrt3$. \ Г4 — $2(e-1)$.")
