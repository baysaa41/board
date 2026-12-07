#!/usr/bin/env python3
"""12-р ангийн математик · 24-р долоо хоног · Орлуулгын арга (u = g(x), du = g'dx); тодорхой интегралд хязгаарыг солих; ∫ sin²x, cos²x (давхар өнцгөөр); ∫ sinⁿx cos x; ∫ tg²x"""
from g12 import *

WEEK = 24
DATE = wdate(WEEK)
TITLE = 'Орлуулгын арга ба тригонометрийн интеграл'

b1 = {
    'id': 1, 'title': 'Нээлт', 'minutes': 15, 'row': r"$\int2x(x^2+1)^5dx$ — задлахгүйгээр?",
    'tex': r"\textcolor{mmorange}{\textbf{Асуулт:}} $(x^2+1)^5$-ийг задлах уу? $\left((x^2+1)^6\right)'=\,?$ Энэ интегралтай ямар холбоотой вэ?",
    'talk': r"$\left((x^2+1)^6\right)'=6(x^2+1)^5\cdot2x$ → $\int2x(x^2+1)^5dx=\frac{(x^2+1)^6}6+C$. «Дотоод функц $u=x^2+1$, уламжлал $2x$ бэлэн байна» — орлуулга.",
    'notes': ('Гинжин дүрмийн урвуу — орлуулга. f′/f (23-р долоо хоног) — тусгай тохиолдол.'),
    'steps': [
        *ma_opening(WEEK, 'Орлуулга, тригонометр', DATE),
        pen('black'), w('∫ 2x (x² + 1)⁵ dx  =  ?', 380, 300, 22),
        pause(700),
        pen('gray'), w("((x² + 1)⁶)'  =  6(x² + 1)⁵ · 2x", 380, 380, 20),
        pen('blue'), w('=  (x² + 1)⁶ / 6  +  C', 380, 460, 23, boxed=True),
    ],
}

b2 = {
    'id': 2, 'title': 'Орлуулга', 'minutes': 35, 'row': r"$u=g(x)$, $du=g'(x)dx$: $\int f(g)g'dx=\int f(u)du$",
    'full': 'Орлуулгын арга',
    'tex': r"\fbox{$\int f(g(x))g'(x)\,dx=\int f(u)\,du$}, $u=g(x)$. $\int x\sqrt{x^2+3}\,dx$: $u=x^2+3$, $du=2x\,dx$ → $\frac12\int\sqrt u\,du=\frac13(x^2+3)^{3/2}+C$. "
           r"$\int xe^{x^2}dx=\frac12e^{x^2}$; $\int\frac{\ln x}x dx=\frac{\ln^2x}2$; $\int\sin^3x\cos x\,dx=\frac{\sin^4x}4$.",
    'notes': ('Алхам: u сонгох → du → бүгдийг u-гаар → интегралчлах → x руу буцаах.'),
    'steps': [
        {'header': 'Орлуулга'},
        pen('red', 'bold'), w("∫ f(g(x)) g'(x) dx  =  ∫ f(u) du,     u = g(x)", 380, 300, 21, boxed=True),
        pause(500),
        pen('black'), w('∫ x √(x² + 3) dx:     u = x² + 3,   du = 2x dx', 380, 390, 20),
        pen('blue'), w('= (1/2) ∫ √u du  =  (1/3)(x² + 3)√(x² + 3)  +  C', 420, 460, 20),
        pen('blue'), ls(['∫ (ln x)/x dx  =  (ln x)²/2', '∫ sin³x cos x dx  =  sin⁴x / 4'], 380, 560, 20, 66),
    ],
}

b3 = {
    'id': 3, 'title': 'Хязгаар солих', 'minutes': 30, 'row': r"Тодорхой интегралд $u$-ийн хязгаар",
    'full': 'Тодорхой интегралд орлуулах',
    'tex': r"$\int_0^1x(1-x^2)^3dx$: $u=1-x^2$, $x=0\to u=1$, $x=1\to u=0$: $-\frac12\int_1^0u^3du=\frac12\cdot\frac14=\frac18$. "
           r"$\int_0^{\pi/2}\sin x\cos^2x\,dx$: $u=\cos x$: $\int_0^1u^2du=\frac13$. x руу буцаах шаардлагагүй.",
    'notes': ('Хязгаарыг сольж мартвал алдаа гарна.'),
    'steps': [
        {'header': 'Хязгаар солих'},
        pen('black'), *integ('0', '1', 'x (1 - x²)³ dx', 380, 320, 21),
        pen('blue'), ls(['u = 1 - x²:    x = 0 → u = 1,    x = 1 → u = 0', '= (1/2) · (1/4)  =  1/8'], 420, 400, 20, 60),
        pause(500),
        pen('black'), *integ('0', 'π/2', 'sin x cos²x dx', 380, 560, 21),
        pen('blue'), w('u = cos x   →   1/3', 750, 560, 20),
    ],
}

b4 = {
    'id': 4, 'title': 'sin², cos²', 'minutes': 35, 'row': r"$\cos^2x=\frac{1+\cos2x}2$ → $\int\cos^2x\,dx=\frac x2+\frac{\sin2x}4$",
    'full': 'cos²x, sin²x-ийн интеграл',
    'tex': r"18-р долоо хоногийн зэрэг бууруулах: $\int\cos^2x\,dx=\int\frac{1+\cos2x}2dx=\frac x2+\frac{\sin2x}4+C$; $\int\sin^2x\,dx=\frac x2-\frac{\sin2x}4+C$. "
           r"$\int_0^\pi\sin^2x\,dx=\frac\pi2$. $\int\sin x\cos x\,dx=\frac12\int\sin2x\,dx=-\frac{\cos2x}4$.",
    'notes': ('cos²x-ийг шууд интегралчлах аргагүй — эхлээд бууруул.'),
    'steps': [
        {'header': 'sin², cos²'},
        pen('black'), w('cos²x  =  (1 + cos 2x)/2', 380, 300, 21),
        pen('red', 'bold'), ls(['∫ cos²x dx  =  x/2 + sin 2x / 4 + C', '∫ sin²x dx  =  x/2 - sin 2x / 4 + C'], 380, 380, 21, 70),
        pause(500),
        pen('blue'), *integ('0', 'π', 'sin²x dx  =  π/2', 380, 570, 21),
    ],
}

b5 = {
    'id': 5, 'title': 'Бие даалт', 'minutes': 25, 'row': r'Орлуулга, $\sin^2$',
    'tex': r"\textbf{Д1.} $\int3x^2(x^3-1)^4dx$. \ \textbf{Д2.} $\int\cos x\,e^{\sin x}dx$. \ \textbf{Д3.} $\int_0^{\pi/2}\cos^2x\,dx$. \ \textbf{Д4*.} $\int_0^2\frac{x}{\sqrt{x^2+5}}dx$.",
    'talk': r"Д1: $\frac{(x^3-1)^5}5$. Д2: $e^{\sin x}$. Д3: $\frac\pi4$. Д4: $u=x^2+5$: $\sqrt{x^2+5}\big|_0^2=3-\sqrt5$.",
    'notes': 'Д4*: (1/2)∫ u^(-1/2) du = √u.',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', '∫ 3x² (x³ - 1)⁴ dx'), ('Д2.', '∫ cos x · exp(sin x) dx'), ('Д3.', '∫ cos²x dx,    [0; π/2]'), ('Д4*.', '∫ x / √(x² + 5) dx,    [0; 2]')], s=22),
    ],
}

# ── 2-р хэсэг ─────────────────────────────────────────────────────────────

b6 = {
    'id': 6, 'title': 'Зэрэгт sin, cos', 'minutes': 30, 'row': r"$\sin^3x=\sin x(1-\cos^2x)$ — сондгой зэрэг",
    'full': 'sin, cos-ийн зэргийн интеграл',
    'tex': r"Сондгой зэрэг: $\int\sin^3x\,dx=\int\sin x(1-\cos^2x)dx$, $u=\cos x$: $-\cos x+\frac{\cos^3x}3+C$. "
           r"Тэгш зэрэг: $\cos^4x=\left(\frac{1+\cos2x}2\right)^2$ — дахин бууруулах. $\int\cos^3x\,dx=\sin x-\frac{\sin^3x}3$.",
    'notes': ('Сондгой — нэгийг салгаж орлуулах; тэгш — бууруулах.'),
    'steps': [
        {'header': 'Зэрэгт sin, cos'},
        pen('black'), w('∫ sin³x dx  =  ∫ sin x (1 - cos²x) dx', 380, 300, 21),
        pen('blue'), w('u = cos x:    -cos x + cos³x / 3 + C', 420, 370, 21),
        pause(500),
        pen('gray'), ls(['сондгой:   нэгийг салгаж  →  орлуулга', 'тэгш:   зэрэг бууруулах'], 380, 480, 20, 56),
        pen('blue'), w('∫ cos³x dx  =  sin x - sin³x / 3 + C', 380, 620, 20),
    ],
}

b7 = {
    'id': 7, 'title': 'tg², бусад', 'minutes': 25, 'row': r"$\mathrm{tg}^2x=\sec^2x-1$",
    'full': 'tg²x ба бусад тригонометр интеграл',
    'tex': r"$\int\mathrm{tg}^2x\,dx=\int(\sec^2x-1)dx=\mathrm{tg}\,x-x+C$. $\int\sin3x\cos x\,dx=\frac12\int(\sin4x+\sin2x)dx$ (нэмэлт). "
           r"$\int\mathrm{tg}\,x\sec^2x\,dx$: $u=\mathrm{tg}\,x$ → $\frac{\mathrm{tg}^2x}2$.",
    'notes': ('17-р долоо хоногийн адилтгал 1 + tg² = sec² энд хэрэглэгдэнэ.'),
    'steps': [
        {'header': 'tg², бусад'},
        pen('black'), w('tg²x  =  sec²x - 1', 380, 300, 21),
        pen('blue'), w('∫ tg²x dx  =  tg x - x + C', 420, 370, 22),
        pause(500),
        pen('black'), w('∫ tg x sec²x dx:    u = tg x', 380, 480, 21),
        pen('blue'), w('=  tg²x / 2  +  C', 420, 550, 21),
    ],
}

b8 = {
    'id': 8, 'title': 'Хэрэглээ', 'minutes': 25, 'row': r'Талбай, эзлэхүүн',
    'full': 'Орлуулга ба тригонометр интегралын хэрэглээ',
    'tex': r"$y=\sin x$-ийг $[0;\pi]$-д $Ox$ тэнхлэгийг тойруулахад: $V=\pi\int_0^\pi\sin^2x\,dx=\frac{\pi^2}2$. "
           r"Хувьсах гүйдлийн дундаж чадал: $\frac1{2\pi}\int_0^{2\pi}\sin^2t\,dt=\frac12$. $y=xe^{-x^2}$, $[0;1]$: $\frac{1-e^{-1}}2$.",
    'notes': ('11-р ангийн 29-р долоо хоногийн эргэлтийн биет.'),
    'steps': [
        {'header': 'Хэрэглээ'},
        pen('black'), w('y = sin x,   [0; π]:   Ox-ийг тойруулах', 380, 300, 21),
        pen('blue'), w('V  =  π ∫ sin²x dx  =  π · π/2  =  π²/2', 420, 370, 21),
        pause(500),
        pen('black'), w('дундаж  sin²t,   [0; 2π]', 380, 480, 21),
        pen('blue'), w('=  (1/2π) · π  =  1/2', 420, 550, 21),
    ],
}

b9 = {
    'id': 9, 'title': 'Бие даалт 2', 'minutes': 30, 'row': r'Холимог',
    'tex': r"\textbf{Д1.} $\int\cos^3x\sin x\,dx$. \ \textbf{Д2.} $\int_0^{\pi/4}\mathrm{tg}^2x\,dx$. \ \textbf{Д3.} $\int\frac{e^x}{(e^x+1)^2}dx$. \ \textbf{Д4*.} $\int_0^{\pi/2}\sin^2x\cos^2x\,dx$.",
    'talk': r"Д1: $-\frac{\cos^4x}4$. Д2: $1-\frac\pi4$. Д3: $u=e^x+1$: $-\frac1{e^x+1}$. Д4: $\frac14\sin^22x=\frac{1-\cos4x}8$ → $\frac\pi{16}$.",
    'notes': 'Д4*: sin x cos x = (1/2) sin 2x.',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', '∫ cos³x sin x dx'), ('Д2.', '∫ tg²x dx,    [0; π/4]'), ('Д3.', '∫ eˣ / (eˣ + 1)² dx'), ('Д4*.', '∫ sin²x cos²x dx,    [0; π/2]')], s=22),
    ],
}

b10 = {
    'id': 10, 'title': 'Дүгнэлт', 'minutes': 30, 'row': 'Гол санаа, гэрийн даалгавар',
    'full': 'Дүгнэлт ба гэрийн даалгавар',
    'tex': r"Орлуулга $u=g(x)$, $du=g'dx$; тодорхойд хязгаар солих; $\cos^2$, $\sin^2$ — бууруулах; сондгой зэрэг — салгах; $\mathrm{tg}^2=\sec^2-1$.",
    'notes': ("Хариу (багшид): Г1: ∫ x(x² - 4)³ dx = (x² - 4)⁴/8 + C. Г2: u = x², [0; 1] → ∫₀¹ eᵘ du = e - 1. Г3: ∫ sin²(3x) dx = x/2 - sin 6x / 12 + C. "
              "Г4*: ∫ sin⁵x dx = -cos x + (2/3)cos³x - cos⁵x/5 + C."),
    'steps': summary(["u = g(x),   du = g'(x) dx", 'тодорхой:   хязгаарыг u-д шилжүүл', 'cos²x = (1 + cos 2x)/2', 'сондгой зэрэг: салгах;   tg² = sec² - 1'],
                     ['Г1.    ∫ x (x² - 4)³ dx', 'Г2.    ∫ 2x · exp(x²) dx,   [0; 1]', 'Г3.    ∫ sin²(3x) dx', 'Г4*.  ∫ sin⁵x dx']),
}

build(WEEK, TITLE, parts2('Орлуулга, sin², cos²', 'Зэрэг, tg², хэрэглээ'), [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10],
      homework_tex=r'\textbf{Г1.} Орлуулга. \ \textbf{Г2.} Тодорхой. \ \textbf{Г3.} $\sin^2$. \ \textbf{Г4*.} Сондгой зэрэг.',
      answers_tex=r"Г1 — $\frac{(x^2-4)^4}8+C$. \ Г2 — $e-1$. \ Г3 — $\frac x2-\frac{\sin6x}{12}+C$. \ Г4 — $-\cos x+\frac23\cos^3x-\frac{\cos^5x}5+C$.")
