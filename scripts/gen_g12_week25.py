#!/usr/bin/env python3
"""12-р ангийн математик · 25-р долоо хоног · Хэсэгчлэн интегралчлах ∫ u dv = uv - ∫ v du: x sin 2x, x eˣ, x² eˣ (давтан), ln x; трапецийн дүрэм, гүдгэр/хотгор → их/бага үнэлгээ"""
import math
from g12 import *

WEEK = 25
DATE = wdate(WEEK)
TITLE = 'Хэсэгчлэн интегралчлах, трапецийн дүрэм'

OX, OY, U, UY = 1000, 600, 110, 110


def traps(f, a, b, n, color='green'):
    h = (b - a) / n
    out = [pen(color, 'bold')]
    for i in range(n):
        x0, x1 = a + i * h, a + (i + 1) * h
        out.append(line((OX + U * x0, OY), (OX + U * x0, OY - UY * f(x0)), (OX + U * x1, OY - UY * f(x1)), (OX + U * x1, OY)))
    return out


b1 = {
    'id': 1, 'title': 'Нээлт', 'minutes': 15, 'row': r"$\int xe^x\,dx$ — орлуулга тус болох уу?",
    'tex': r"\textcolor{mmorange}{\textbf{Асуулт:}} $(xe^x)'=\,?$ Эндээс $\int xe^x\,dx$-ийг олж болох уу?",
    'talk': r"$(xe^x)'=e^x+xe^x$ → $xe^x=(xe^x)'-e^x$ → $\int xe^xdx=xe^x-e^x+C$. Үржвэрийн уламжлалын урвуу — хэсэгчлэн интегралчлах.",
    'notes': ('Орлуулга (24-р долоо хоног) — гинжин дүрмийн урвуу; хэсэгчлэх — үржвэрийн дүрмийн урвуу.'),
    'steps': [
        *ma_opening(WEEK, 'Хэсэгчлэх, трапец', DATE),
        pen('black'), w('∫ x eˣ dx  =  ?', 380, 300, 22),
        pause(700),
        pen('gray'), ls(["(x eˣ)'  =  eˣ + x eˣ", "x eˣ  =  (x eˣ)' - eˣ"], 380, 380, 20, 56),
        pen('blue'), w('∫ x eˣ dx  =  x eˣ - eˣ + C', 380, 530, 23, boxed=True),
    ],
}

b2 = {
    'id': 2, 'title': 'Томьёо', 'minutes': 30, 'row': r"$\int u\,dv=uv-\int v\,du$",
    'full': 'Хэсэгчлэн интегралчлах томьёо',
    'tex': r"$(uv)'=u'v+uv'$-ийг интегралчилбал \fbox{$\int u\,v'\,dx=uv-\int u'v\,dx$}. $u$ — уламжлахад хялбардаг ($x$, $x^2$, $\ln x$), $v'$ — интегралчлахад хялбар ($e^x$, $\sin$, $\cos$). "
           r"$\int x\cos x\,dx$: $u=x$, $v=\sin x$: $x\sin x-\int\sin x\,dx=x\sin x+\cos x+C$.",
    'notes': ('Сонголт буруу бол интеграл хүндэрнэ: u = cos x гэвэл x²/2 гарна.'),
    'steps': [
        {'header': 'Томьёо'},
        pen('red', 'bold'), w('∫ u dv  =  uv  -  ∫ v du', 380, 300, 24, boxed=True),
        pen('gray'), w('u — уламжлахад хялбар:  x, x², ln x', 380, 380, 19),
        pause(500),
        pen('black'), w('∫ x cos x dx:     u = x,   dv = cos x dx', 380, 470, 21),
        pen('blue'), w('=  x sin x  -  ∫ sin x dx  =  x sin x + cos x + C', 420, 540, 21),
    ],
}

b3 = {
    'id': 3, 'title': 'x sin 2x, x² eˣ', 'minutes': 35, 'row': r"Давтан хэсэгчлэх",
    'full': 'x sin 2x ба x² eˣ',
    'tex': r"$\int x\sin2x\,dx$: $u=x$, $v=-\frac12\cos2x$: $-\frac x2\cos2x+\frac14\sin2x+C$. "
           r"$\int x^2e^xdx=x^2e^x-2\int xe^xdx=x^2e^x-2(xe^x-e^x)=e^x(x^2-2x+2)+C$ — хоёр удаа.",
    'notes': ('xⁿ бол n удаа хэсэгчилнэ. Уламжлалаар шалгуул.'),
    'steps': [
        {'header': 'x sin 2x, x² eˣ'},
        pen('black'), w('∫ x sin 2x dx:     u = x,   v = -(1/2) cos 2x', 380, 300, 20),
        pen('blue'), w('=  -(x/2) cos 2x  +  (1/4) sin 2x  +  C', 420, 360, 21),
        pause(500),
        pen('black'), w('∫ x² eˣ dx  =  x² eˣ  -  2 ∫ x eˣ dx', 380, 470, 21),
        pen('blue'), ls(['=  x² eˣ  -  2(x eˣ - eˣ)', '=  eˣ (x² - 2x + 2)  +  C'], 420, 540, 21, 60),
    ],
}

b4 = {
    'id': 4, 'title': 'ln x', 'minutes': 30, 'row': r"$\int\ln x\,dx$: $u=\ln x$, $dv=dx$",
    'full': 'ln x-ийн интеграл',
    'tex': r"$\int\ln x\,dx$: $u=\ln x$, $v=x$: $x\ln x-\int x\cdot\frac1xdx=x\ln x-x+C$. $\int x\ln x\,dx=\frac{x^2}2\ln x-\frac{x^2}4+C$. "
           r"$\int_1^e\ln x\,dx=[x\ln x-x]_1^e=1$.",
    'notes': ('ln x-тэй бол u = ln x (интегралчлах нь хэцүү, уламжлах нь хялбар).'),
    'steps': [
        {'header': 'ln x'},
        pen('black'), w('∫ ln x dx:     u = ln x,   dv = dx,   v = x', 380, 300, 21),
        pen('blue'), w('=  x ln x  -  ∫ x · (1/x) dx  =  x ln x - x + C', 420, 360, 21),
        pause(500),
        pen('blue'), w('∫ x ln x dx  =  (x²/2) ln x  -  x²/4  +  C', 380, 470, 21),
        *integ('1', 'e', 'ln x dx  =  (e - e) - (0 - 1)  =  1', 380, 580, 21),
    ],
}

b5 = {
    'id': 5, 'title': 'Бие даалт', 'minutes': 25, 'row': r'Хэсэгчлэх',
    'tex': r"\textbf{Д1.} $\int xe^{2x}dx$. \ \textbf{Д2.} $\int x\sin x\,dx$. \ \textbf{Д3.} $\int x^2\ln x\,dx$. \ \textbf{Д4*.} $\int_0^\pi x\cos\frac x2\,dx$.",
    'talk': r"Д1: $\frac x2e^{2x}-\frac14e^{2x}$. Д2: $-x\cos x+\sin x$. Д3: $\frac{x^3}3\ln x-\frac{x^3}9$. Д4: $[2x\sin\frac x2+4\cos\frac x2]_0^\pi=2\pi-4$.",
    'notes': 'Д4*: v = 2 sin(x/2).',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', '∫ x e²ˣ dx'), ('Д2.', '∫ x sin x dx'), ('Д3.', '∫ x² ln x dx'), ('Д4*.', '∫ x cos(x/2) dx,    [0; π]')], s=22),
    ],
}

# ── 2-р хэсэг ─────────────────────────────────────────────────────────────

b6 = {
    'id': 6, 'title': 'Трапецийн дүрэм', 'minutes': 30, 'row': r"$\int_a^bf\approx\frac h2(y_0+2y_1+\dots+2y_{n-1}+y_n)$",
    'full': 'Трапецийн дүрэм',
    'tex': r"$h=\frac{b-a}n$: \fbox{$\int_a^bf\,dx\approx\frac h2\left[y_0+2(y_1+\dots+y_{n-1})+y_n\right]$}. "
           r"$\int_0^2e^{-x^2/2}\dots$ — эх функцгүй. Жишээ: $\int_1^3\frac{dx}x$, $n=4$, $h=0{,}5$: $0{,}25[1+2(0{,}667+0{,}5+0{,}4)+0{,}333]\approx1{,}117$; нарийн $\ln3\approx1{,}099$.",
    'notes': ('11-р ангийн 28-р долоо хоногт танилцсан; одоо алдааны чиглэл.'),
    'steps': [
        {'header': 'Трапецийн дүрэм'},
        *axes(OX, OY, 30, 380, 300, 30, labels=False),
        *traps(lambda x: 2 / x, 1, 3, 4), pen('red', 'bold'), *curve(lambda x: 2 / x, 0.8, 3.2, OX, OY, U, UY, 60),
        pen('gray'), *[cw(t, OX + U * v, OY + 26, 15) for v, t in ((1, '1'), (2, '2'), (3, '3'))], w('y = 1/x', OX + 230, 360, 18),
        pen('red', 'bold'), w('≈ (h/2)[y₀ + 2(y₁ + ... + yₙ₋₁) + yₙ]', 380, 300, 19, boxed=True),
        pen('blue'), ls(['1/x,   [1; 3],   n = 4,   h = 0,5', '≈ 0,25 [1 + 2(0,667 + 0,5 + 0,4) + 0,333]', '≈ 1,117;    ln 3 ≈ 1,099'], 380, 400, 18, 54),
    ],
}

b7 = {
    'id': 7, 'title': 'Их үү, бага уу?', 'minutes': 30, 'row': r"Хотгор ($f''>0$) — их үнэлгээ; гүдгэр ($f''<0$) — бага",
    'full': 'Трапецийн дүрмийн доод/дээд үнэлгээ',
    'tex': r"Муруй доош хотойсон (хотгор, $f''>0$, жишээ $\frac1x$, $e^x$) бол хөвч муруйгаас дээгүүр → трапец \textbf{их} үнэлгээ. "
           r"Дээш гүдгэр ($f''<0$, $\sqrt x$, $\ln x$, $[0;\pi]$-д $\sin x$) бол \textbf{бага} үнэлгээ. $\frac1x$: $1{,}117>1{,}099$ ✓.",
    'notes': ('Графикийг зурж шийдүүлнэ — хөвч муруйгаас дээр үү, доор уу.'),
    'steps': [
        {'header': 'Их үү, бага уу?'},
        pen('black'), line((1000, 600), (1300, 600)), line((1300, 600), (1300, 300)),
        pen('red', 'bold'), *curve(lambda x: x * x, 0, 2, 1000, 600, 150, 75, 40), pen('green', 'bold'), line((1000, 600), (1300, 300)),
        pen('black'), line((1350, 600), (1650, 600)),
        pen('red', 'bold'), *curve(lambda x: math.sqrt(x), 0, 4, 1350, 600, 75, 150, 40), pen('green', 'bold'), line((1350, 600), (1650, 300)),
        pen('gray'), cw("f'' > 0", 1150, 640, 17), cw("f'' < 0", 1500, 640, 17),
        pen('blue'), ls(["f'' > 0  (хотгор):   их үнэлгээ", "f'' < 0  (гүдгэр):   бага үнэлгээ"], 380, 300, 20, 60),
        pause(500),
        pen('gray'), w('1/x:   1,117 > 1,099  ✓', 380, 460, 20),
    ],
}

b8 = {
    'id': 8, 'title': 'Хүснэгтээс', 'minutes': 25, 'row': r'Хэмжилтийн өгөгдөл; $n$ ихсэхэд алдаа',
    'full': 'Хүснэгтэн өгөгдлөөр интеграл үнэлэх',
    'tex': r"Машины хурд (м/с) $t=0,2,4,6,8$: $0, 6, 10, 12, 13$. Зам $\approx\frac22[0+2(6+10+12)+13]=69$ м. "
           r"$n$ хоёр дахин ихсэхэд алдаа $\approx4$ дахин багасна. $\int_0^1e^x$, $n=2$: $1{,}754$; нарийн $1{,}718$.",
    'notes': ('Хурдатгал буурч байгаа (гүдгэр) → бага үнэлгээ.'),
    'steps': [
        {'header': 'Хүснэгтээс'},
        pen('black'), {'grid': {'at': [380, 290], 'cols': 6, 'rows': 2, 'cell': [100, 48], 'size': 19, 'labels': ['t, с', '0', '2', '4', '6', '8', 'v, м/с', '0', '6', '10', '12', '13']}},
        pause(500),
        pen('blue'), w('s  ≈  (2/2)[0 + 2(6 + 10 + 12) + 13]  =  69 м', 380, 460, 21),
        pen('gray'), ls(['гүдгэр  →  бага үнэлгээ', 'n × 2   →   алдаа ≈ ÷ 4'], 380, 540, 19, 54),
    ],
}

b9 = {
    'id': 9, 'title': 'Бие даалт 2', 'minutes': 30, 'row': r'Трапец, холимог',
    'tex': r"\textbf{Д1.} $\int_0^2\sqrt{1+x^2}\,dx$, $n=4$ — трапецийн дүрэм. \ \textbf{Д2.} Д1 — их үү, бага уу? \ \textbf{Д3.} $\int_0^1\ln(1+x)dx$ нарийн. \ "
           r"\textbf{Д4*.} $\int_0^1\ln(1+x)dx$, $n=2$ трапец; алдаа.",
    'talk': r"Д1: $y$: 1; 1,118; 1,414; 1,803; 2,236 → $0{,}25[1+2(4{,}335)+2{,}236]\approx2{,}976$. Д2: $f''>0$ → их (нарийн $\approx2{,}958$). "
           r"Д3: $[(1+x)\ln(1+x)-x]_0^1=2\ln2-1\approx0{,}386$. Д4: $0{,}25[0+2\cdot0{,}405+0{,}693]\approx0{,}376$ — бага (гүдгэр).",
    'notes': 'Д3: u = ln(1 + x), v = 1 + x гэж сонгох нь тохиромжтой.',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', '∫ √(1 + x²) dx,  [0; 2],  n = 4'), ('Д2.', 'Д1:  их  эсвэл  бага  үнэлгээ?'), ('Д3.', '∫ ln(1 + x) dx,   [0; 1]'), ('Д4*.', 'Д3-ыг  n = 2  трапецаар,  алдаа')], s=22),
    ],
}

b10 = {
    'id': 10, 'title': 'Дүгнэлт', 'minutes': 30, 'row': 'Гол санаа, гэрийн даалгавар',
    'full': 'Дүгнэлт ба гэрийн даалгавар',
    'tex': r"$\int u\,dv=uv-\int v\,du$ ($u$: $x^n$, $\ln x$); давтан хэсэгчлэх; трапец $\frac h2[y_0+2(\dots)+y_n]$; $f''>0$ — их, $f''<0$ — бага.",
    'notes': ("Хариу (багшид): Г1: ∫ x e⁻ˣ dx = -x e⁻ˣ - e⁻ˣ + C. Г2: ∫₁² ln x dx = 2 ln 2 - 1. Г3: ∫ x² cos x dx = x² sin x + 2x cos x - 2 sin x + C. "
              "Г4*: ∫₀¹ eˣ² dx, n = 4: y = 1; 1,0645; 1,2840; 1,7551; 2,7183 → 0,125[1 + 2·4,1036 + 2,7183] ≈ 1,491 — их (f″ > 0)."),
    'steps': summary(['∫ u dv = uv - ∫ v du', 'u:  x, x², ln x;    dv:  eˣ, sin, cos', 'трапец:   (h/2)[y₀ + 2(...) + yₙ]', "f'' > 0 → их;   f'' < 0 → бага"],
                     ['Г1.    ∫ x e⁻ˣ dx', 'Г2.    ∫ ln x dx,   [1; 2]', 'Г3.    ∫ x² cos x dx', 'Г4*.  ∫ exp(x²) dx,  [0; 1],  n = 4']),
}

build(WEEK, TITLE, parts2('Хэсэгчлэн интегралчлах', 'Трапецийн дүрэм'), [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10],
      homework_tex=r'\textbf{Г1.} $xe^{-x}$. \ \textbf{Г2.} $\ln x$. \ \textbf{Г3.} Давтан. \ \textbf{Г4*.} Трапец.',
      answers_tex=r"Г1 — $-(x+1)e^{-x}+C$. \ Г2 — $2\ln2-1$. \ Г3 — $x^2\sin x+2x\cos x-2\sin x+C$. \ Г4 — $\approx1{,}491$ (их).")
