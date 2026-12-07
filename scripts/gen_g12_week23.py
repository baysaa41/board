#!/usr/bin/env python3
"""12-р ангийн математик · 23-р долоо хоног · ∫ f'/f dx = ln|f| + C; хялбар бутархайд задлах (тодорхой бус коэффициент): ялгаатай шугаман хуваарь, давхардсан хуваарь; хуваах (зэрэг ≥); тодорхой интеграл"""
from g12 import *

WEEK = 23
DATE = wdate(WEEK)
TITLE = "Рационал функц, f'/f хэлбэрийн интеграл"

b1 = {
    'id': 1, 'title': 'Нээлт', 'minutes': 15, 'row': r"$\frac1{x-1}-\frac1{x+1}$-ийг нэг бутархай болго — эсрэгээр нь?",
    'tex': r"\textcolor{mmorange}{\textbf{Асуулт:}} $\frac1{x-1}-\frac1{x+1}=\,?$ Эндээс $\int\frac{2}{x^2-1}dx$-ийг яаж бодох вэ?",
    'talk': r"$\frac{2}{x^2-1}$. Эсрэгээр задалбал $\int\frac2{x^2-1}dx=\ln|x-1|-\ln|x+1|+C=\ln\left|\frac{x-1}{x+1}\right|+C$.",
    'notes': ('Нэмэх ← → задлах. 2-р долоо хоногийн рационал илэрхийллийн үйлдэл.'),
    'steps': [
        *ma_opening(WEEK, "Рационал, f'/f", DATE),
        pen('black'), w('1/(x - 1)  -  1/(x + 1)  =  2/(x² - 1)', 380, 300, 22),
        pause(700),
        pen('red'), w('←   задлах', 380, 370, 21),
        pen('blue'), ls(['∫ 2/(x² - 1) dx  =  ln|x - 1| - ln|x + 1| + C', '=  ln|(x - 1)/(x + 1)| + C'], 380, 460, 21, 70),
    ],
}

b2 = {
    'id': 2, 'title': "f'/f хэлбэр", 'minutes': 30, 'row': r"$\int\frac{f'(x)}{f(x)}dx=\ln|f(x)|+C$",
    'full': "f'(x)/f(x) хэлбэрийн интеграл",
    'tex': r"$(\ln|f|)'=\frac{f'}f$ тул \fbox{$\int\frac{f'}f\,dx=\ln|f|+C$}. $\int\frac{2x}{x^2+1}dx=\ln(x^2+1)$; $\int\frac{x}{x^2+4}dx=\frac12\ln(x^2+4)$; "
           r"$\int\mathrm{tg}\,x\,dx=\int\frac{\sin x}{\cos x}dx=-\ln|\cos x|$; $\int\frac{e^x}{e^x+1}dx=\ln(e^x+1)$.",
    'notes': ('Таних: хүртвэр нь хуваарийн уламжлал (тогтмол үржигдэхүүнээр).'),
    'steps': [
        {'header': "f'/f хэлбэр"},
        pen('red', 'bold'), w("∫ f'(x)/f(x) dx  =  ln|f(x)| + C", 380, 300, 23, boxed=True),
        pause(500),
        pen('blue'), ls(['∫ 2x/(x² + 1) dx  =  ln(x² + 1)', '∫ x/(x² + 4) dx  =  (1/2) ln(x² + 4)', '∫ tg x dx  =  -ln|cos x|', '∫ eˣ/(eˣ + 1) dx  =  ln(eˣ + 1)'], 380, 400, 20, 66),
    ],
}

b3 = {
    'id': 3, 'title': 'Таних', 'minutes': 25, 'row': r"Тогтмолыг тохируулах",
    'full': "f'/f хэлбэрийг таних",
    'tex': r"$\int\frac{3x^2}{x^3-5}dx=\ln|x^3-5|$; $\int\frac{x^2}{x^3+1}dx=\frac13\ln|x^3+1|$; $\int\frac{\cos x}{2+\sin x}dx=\ln(2+\sin x)$; $\int\mathrm{ctg}\,x\,dx=\ln|\sin x|$; "
           r"$\int_0^1\frac{2x+1}{x^2+x+1}dx=\ln3$. Үгүй: $\int\frac{1}{x^2+1}dx$ ($=\mathrm{arctg}\,x$).",
    'notes': ('Хүртвэрт x² байхгүй бол f′/f биш. arctg — нэмэлт.'),
    'steps': [
        {'header': 'Таних'},
        pen('blue'), ls(['∫ x²/(x³ + 1) dx  =  (1/3) ln|x³ + 1|', '∫ cos x/(2 + sin x) dx  =  ln(2 + sin x)', '∫ ctg x dx  =  ln|sin x|'], 380, 300, 20, 66),
        pause(500),
        pen('black'), *integ('0', '1', '(2x + 1)/(x² + x + 1) dx  =  ln 3', 380, 520, 20),
        pen('red'), w('∫ 1/(x² + 1) dx  —  f\'/f биш', 380, 620, 20),
    ],
}

b4 = {
    'id': 4, 'title': 'Хялбар бутархай', 'minutes': 35, 'row': r"$\frac{px+q}{(x-a)(x-b)}=\frac A{x-a}+\frac B{x-b}$",
    'full': 'Хялбар бутархайд задлах',
    'tex': r"$\frac{5x-1}{(x+1)(x-2)}=\frac A{x+1}+\frac B{x-2}$ → $5x-1=A(x-2)+B(x+1)$. $x=2$: $9=3B$, $B=3$; $x=-1$: $-6=-3A$, $A=2$. "
           r"$\int=2\ln|x+1|+3\ln|x-2|+C$. Тодорхой бус коэффициент — коэффициент тэнцүүлэх эсвэл тохиромжтой $x$ орлуулах.",
    'notes': ('«Хаах» арга (cover-up): x = 2 орлуулахад A-гийн гишүүн алга болно.'),
    'steps': [
        {'header': 'Хялбар бутархай'},
        pen('black'), w('(5x - 1) / ((x + 1)(x - 2))  =  A/(x + 1)  +  B/(x - 2)', 380, 300, 20),
        pen('blue'), ls(['5x - 1  =  A(x - 2) + B(x + 1)', 'x = 2:   9 = 3B   →   B = 3', 'x = -1:   -6 = -3A   →   A = 2'], 420, 370, 20, 56),
        pause(500),
        pen('red'), w('∫ ... dx  =  2 ln|x + 1|  +  3 ln|x - 2|  +  C', 380, 580, 21),
    ],
}

b5 = {
    'id': 5, 'title': 'Бие даалт', 'minutes': 25, 'row': r"$f'/f$ ба задлах",
    'tex': r"\textbf{Д1.} $\int\frac{4x}{2x^2+3}dx$. \ \textbf{Д2.} $\int\frac{\sin x}{1-\cos x}dx$. \ \textbf{Д3.} $\frac{3}{(x-1)(x+2)}$-ийг задлаад интегралчил. \ "
           r"\textbf{Д4*.} $\int_2^3\frac{dx}{x^2-1}$.",
    'talk': r"Д1: $\ln(2x^2+3)$. Д2: $\ln|1-\cos x|$. Д3: $\frac1{x-1}-\frac1{x+2}$ → $\ln\left|\frac{x-1}{x+2}\right|$. Д4: $\frac12\ln\left|\frac{x-1}{x+1}\right|_2^3=\frac12(\ln\frac12-\ln\frac13)=\frac12\ln\frac32$.",
    'notes': 'Д4*: ≈ 0,203.',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', '∫ 4x/(2x² + 3) dx'), ('Д2.', '∫ sin x/(1 - cos x) dx'), ('Д3.', '3/((x - 1)(x + 2)):   задлаад ∫'), ('Д4*.', '∫ dx/(x² - 1),    [2; 3]')], s=22),
    ],
}

# ── 2-р хэсэг ─────────────────────────────────────────────────────────────

b6 = {
    'id': 6, 'title': 'Давхардсан хуваарь', 'minutes': 30, 'row': r"$\frac{\cdots}{(x-a)^2}=\frac A{x-a}+\frac B{(x-a)^2}$",
    'full': 'Давхардсан шугаман хуваарь',
    'tex': r"$\frac{x+3}{(x+1)^2}=\frac A{x+1}+\frac B{(x+1)^2}$ → $x+3=A(x+1)+B$: $A=1$, $B=2$. $\int=\ln|x+1|-\frac2{x+1}+C$. "
           r"$\frac{1}{x^2(x-1)}=\frac Ax+\frac B{x^2}+\frac C{x-1}$: $C=1$, $B=-1$, $A=-1$.",
    'notes': ('∫ dx/(x - a)² = -1/(x - a) — ln биш!'),
    'steps': [
        {'header': 'Давхардсан хуваарь'},
        pen('black'), w('(x + 3)/(x + 1)²  =  A/(x + 1)  +  B/(x + 1)²', 380, 300, 21),
        pen('blue'), ls(['x + 3  =  A(x + 1) + B   →   A = 1,   B = 2', '∫  =  ln|x + 1|  -  2/(x + 1)  +  C'], 420, 370, 20, 70),
        pause(500),
        pen('gray'), w('1/(x²(x - 1))  =  A/x + B/x² + C/(x - 1):    -1,  -1,  1', 380, 560, 19),
    ],
}

b7 = {
    'id': 7, 'title': 'Эхлээд хуваах', 'minutes': 25, 'row': r"Хүртвэрийн зэрэг $\ge$ хуваарийн зэрэг",
    'full': 'Зөв бус бутархай — эхлээд хуваах',
    'tex': r"$\frac{x^2+1}{x-1}=x+1+\frac2{x-1}$ (3-р долоо хоногийн хуваах) → $\int=\frac{x^2}2+x+2\ln|x-1|+C$. "
           r"$\frac{x^2}{x^2-1}=1+\frac1{x^2-1}$ → $x+\frac12\ln\left|\frac{x-1}{x+1}\right|$.",
    'notes': ('Зөв бутархай (хүртвэрийн зэрэг бага) болтол хуваа.'),
    'steps': [
        {'header': 'Эхлээд хуваах'},
        pen('black'), w('(x² + 1)/(x - 1)  =  x + 1  +  2/(x - 1)', 380, 300, 21),
        pen('blue'), w('∫  =  x²/2 + x + 2 ln|x - 1| + C', 420, 370, 21),
        pause(500),
        pen('black'), w('x²/(x² - 1)  =  1  +  1/(x² - 1)', 380, 480, 21),
        pen('blue'), w('∫  =  x + (1/2) ln|(x - 1)/(x + 1)| + C', 420, 550, 21),
    ],
}

b8 = {
    'id': 8, 'title': 'Тодорхой интеграл', 'minutes': 25, 'row': r'Хязгаар орлуулах; логарифмыг нэгтгэх',
    'full': 'Рационал функцийн тодорхой интеграл',
    'tex': r"$\int_0^1\frac{dx}{(x+1)(x+2)}=[\ln|x+1|-\ln|x+2|]_0^1=\ln\frac23-\ln\frac12=\ln\frac43$. "
           r"$\int_1^2\frac{x+3}{(x+1)^2}dx=\ln\frac32+\frac13$. $\int_0^{\pi/3}\mathrm{tg}\,x\,dx=\ln2$.",
    'notes': ('Хариуг ln-ийн чанараар хялбарчлах.'),
    'steps': [
        {'header': 'Тодорхой интеграл'},
        pen('blue'), *integ('0', '1', 'dx/((x + 1)(x + 2))  =  ln(2/3) - ln(1/2)  =  ln(4/3)', 380, 320, 20),
        *integ('1', '2', '(x + 3)/(x + 1)² dx  =  ln(3/2) + 1/3', 380, 440, 20),
        *integ('0', 'π/3', 'tg x dx  =  -ln(1/2)  =  ln 2', 380, 560, 20),
    ],
}

b9 = {
    'id': 9, 'title': 'Бие даалт 2', 'minutes': 30, 'row': r'Холимог',
    'tex': r"\textbf{Д1.} $\int\frac{2x+5}{x^2+5x+6}dx$. \ \textbf{Д2.} $\int\frac{x-5}{(x+1)(x-2)}dx$. \ \textbf{Д3.} $\int\frac{x}{(x-1)^2}dx$. \ \textbf{Д4*.} $\int_3^4\frac{x^2}{x-2}dx$.",
    'talk': r"Д1: $f'/f$: $\ln|x^2+5x+6|$. Д2: $\frac2{x+1}-\frac1{x-2}$ → $2\ln|x+1|-\ln|x-2|$. Д3: $\frac1{x-1}+\frac1{(x-1)^2}$ → $\ln|x-1|-\frac1{x-1}$. "
           r"Д4: $x+2+\frac4{x-2}$ → $\left[\frac{x^2}2+2x+4\ln|x-2|\right]_3^4=\frac72+2+4\ln2=5{,}5+4\ln2$.",
    'notes': 'Д1: эхлээд f′/f мөн эсэхийг шалга — задлахаас хурдан.',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', '∫ (2x + 5)/(x² + 5x + 6) dx'), ('Д2.', '∫ (x - 5)/((x + 1)(x - 2)) dx'), ('Д3.', '∫ x/(x - 1)² dx'), ('Д4*.', '∫ x²/(x - 2) dx,    [3; 4]')], s=22),
    ],
}

b10 = {
    'id': 10, 'title': 'Дүгнэлт', 'minutes': 30, 'row': 'Гол санаа, гэрийн даалгавар',
    'full': 'Дүгнэлт ба гэрийн даалгавар',
    'tex': r"$\int\frac{f'}f=\ln|f|+C$; хялбар бутархай: $\frac A{x-a}+\frac B{x-b}$, давхардсан $\frac A{x-a}+\frac B{(x-a)^2}$; зөв бус — эхлээд хуваа.",
    'notes': ("Хариу (багшид): Г1: ∫ 3x²/(x³ + 2) dx = ln|x³ + 2| + C. Г2: 1/(x(x + 1)) = 1/x - 1/(x + 1) → ln|x/(x + 1)| + C. "
              "Г3: ∫₀¹ x/(x² + 1) dx = (1/2) ln 2. Г4*: (x + 1)/(x - 1) = 1 + 2/(x - 1) → x + 2 ln|x - 1| + C."),
    'steps': summary(["∫ f'/f dx = ln|f| + C", 'A/(x - a) + B/(x - b):   x = a, b орлуул', 'давхардсан:   A/(x - a) + B/(x - a)²', 'зөв бус бутархай  →  эхлээд хуваа'],
                     ['Г1.    ∫ 3x²/(x³ + 2) dx', 'Г2.    ∫ dx/(x(x + 1))', 'Г3.    ∫ x/(x² + 1) dx,   [0; 1]', 'Г4*.  ∫ (x + 1)/(x - 1) dx']),
}

build(WEEK, TITLE, parts2("f'/f, хялбар бутархай", 'Давхардсан, хуваах, тодорхой'), [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10],
      homework_tex=r"\textbf{Г1.} $f'/f$. \ \textbf{Г2.} Задлах. \ \textbf{Г3.} Тодорхой. \ \textbf{Г4*.} Хуваах.",
      answers_tex=r"Г1 — $\ln|x^3+2|+C$. \ Г2 — $\ln\left|\frac x{x+1}\right|+C$. \ Г3 — $\frac12\ln2$. \ Г4 — $x+2\ln|x-1|+C$.")
