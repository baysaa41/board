#!/usr/bin/env python3
"""12-р ангийн математик · 11-р долоо хоног · Тригонометр хэлбэр z = r(cos φ + i sin φ), аргумент; илтгэгч хэлбэр re^(iφ); үржүүлэх, хуваах (модуль үржих, аргумент нэмэх); Муаврын томьёо; квадрат язгуур"""
import math
from g12 import *

WEEK = 11
DATE = wdate(WEEK)
TITLE = 'Комплекс тооны тригонометр ба илтгэгч хэлбэр'

OX, OY, U = 1150, 470, 50


def cplane(xmin=-3, xmax=3, ymin=-3, ymax=3, ox=OX, oy=OY, u=U):
    out, P = coord(ox, oy, xmin, xmax, ymin, ymax, u, 12)
    out += [pen('gray'), w('Re', P(xmax, 0)[0] - 10, oy - 14, 15), w('Im', ox - 46, P(0, ymax)[1] + 4, 15)]
    return out, P


def vec(P, x, y, label, color='red', dx=8, dy=-8, s=16):
    return [pen(color, 'bold'), *sarrow(OX, OY, *P(x, y), 10), w(label, P(x, y)[0] + dx, P(x, y)[1] + dy, s)]


cg, P = cplane()

b1 = {
    'id': 1, 'title': 'Нээлт', 'minutes': 15, 'row': r'$i$-ээр үржүүлэхэд цэг хаашаа очих вэ?',
    'tex': r'\textcolor{mmorange}{\textbf{Асуулт:}} $z=2+i$, $iz=-1+2i$, $i^2z=-2-i$. Хавтгайд тэмдэглэ. $i$-ээр үржүүлэх нь ямар геометр хувиргалт вэ?',
    'talk': r'Эхийг тойруулан 90° эргүүлэх (модуль хэвээр). Үржүүлэхэд аргументууд нэмэгддэг — үүнийг тригонометр хэлбэр тодорхой харуулна.',
    'notes': ('10-р долоо хоногийн геометр дүрслэлийн үргэлжлэл.'),
    'steps': [
        *ma_opening(WEEK, 'Тригонометр хэлбэр', DATE),
        *cg, *vec(P, 2, 1, 'z'),
        pen('black'), w('z = 2 + i,    iz = ?,    i²z = ?', 380, 300, 21),
        pause(700),
        *vec(P, -1, 2, 'iz', 'blue', -40), *vec(P, -2, -1, 'i²z', 'green', -50, 24),
        pen('blue'), ls(['iz = -1 + 2i', 'i²z = -2 - i', '×i   →   90° эргэлт'], 380, 400, 21, 58),
    ],
}

b2 = {
    'id': 2, 'title': 'Тригонометр хэлбэр', 'minutes': 35, 'row': r'$z=r(\cos\varphi+i\sin\varphi)$, $r=|z|$, $\varphi=\arg z$',
    'full': 'Комплекс тооны тригонометр хэлбэр',
    'tex': r'$a=r\cos\varphi$, $b=r\sin\varphi$ → \fbox{$z=r(\cos\varphi+i\sin\varphi)$}, $r=|z|$, $\varphi=\arg z$ ($\mathrm{tg}\,\varphi=\frac ba$, мөчийг харгалз). '
           r'$1+i=\sqrt2\left(\cos\frac\pi4+i\sin\frac\pi4\right)$; $-\sqrt3+i=2\left(\cos\frac{5\pi}6+i\sin\frac{5\pi}6\right)$; $-3=3(\cos\pi+i\sin\pi)$.',
    'notes': ('arg-ийг (-π; π] эсвэл [0; 2π)-д сонгоно. tg φ-ээс шууд arctg авбал II, III мөчид алдана — зургаар шалга.'),
    'steps': [
        {'header': 'Тригонометр хэлбэр'},
        *cg, *vec(P, -math.sqrt(3), 1, '-√3 + i', 'blue', -80),
        pen('red'), arc(OX, OY, 26, 0, 150, 16),
        pen('red', 'bold'), w('z = r(cos φ + i sin φ)', 380, 300, 22, boxed=True),
        pen('gray'), w('r = |z|,   tg φ = b/a', 380, 360, 19),
        pause(500),
        pen('blue'), ls(['1 + i  =  √2 (cos π/4 + i sin π/4)', '-√3 + i  =  2 (cos 5π/6 + i sin 5π/6)', '-3  =  3 (cos π + i sin π)'], 380, 440, 19, 56),
    ],
}

b3 = {
    'id': 3, 'title': 'Илтгэгч хэлбэр', 'minutes': 25, 'row': r'$e^{i\varphi}=\cos\varphi+i\sin\varphi$; $z=re^{i\varphi}$',
    'full': 'Эйлерийн томьёо ба илтгэгч хэлбэр',
    'tex': r'Эйлерийн томьёо \fbox{$e^{i\varphi}=\cos\varphi+i\sin\varphi$} → $z=re^{i\varphi}$. $1+i=\sqrt2e^{i\pi/4}$; $2i=2e^{i\pi/2}$. '
           r'$e^{i\pi}=-1$, өөрөөр $e^{i\pi}+1=0$ — математикийн таван гол тоог холбосон.',
    'notes': ('Томьёоны баталгаа — цуваагаар (28-р долоо хоног). Энд тэмдэглэгээ болгон хэрэглэнэ.'),
    'steps': [
        {'header': 'Илтгэгч хэлбэр'},
        pen('red', 'bold'), *ex(['e', ('^', 'iφ'), '  =  cos φ + i sin φ'], 380, 310, 24),
        pause(500),
        pen('blue'), *ex(['z  =  r e', ('^', 'iφ')], 380, 400, 22),
        *ex(['1 + i  =  √2 e', ('^', 'iπ/4'), ',      2i  =  2 e', ('^', 'iπ/2')], 380, 470, 21),
        pen('red'), *ex(['e', ('^', 'iπ'), ' + 1  =  0'], 380, 570, 24),
    ],
}

b4 = {
    'id': 4, 'title': 'Үржүүлэх, хуваах', 'minutes': 30, 'row': r'Модуль үржих/хуваагдах, аргумент нэмэгдэх/хасагдах',
    'full': 'Тригонометр хэлбэрээр үржүүлэх, хуваах',
    'tex': r'$z_1z_2=r_1r_2\big(\cos(\varphi_1+\varphi_2)+i\sin(\varphi_1+\varphi_2)\big)$; $\frac{z_1}{z_2}=\frac{r_1}{r_2}\big(\cos(\varphi_1-\varphi_2)+i\sin(\varphi_1-\varphi_2)\big)$. '
           r'$z_1=2\left(\cos\frac\pi3+i\sin\frac\pi3\right)$, $z_2=3\left(\cos\frac\pi6+i\sin\frac\pi6\right)$: $z_1z_2=6\left(\cos\frac\pi2+i\sin\frac\pi2\right)=6i$; $\frac{z_1}{z_2}=\frac23\left(\cos\frac\pi6+i\sin\frac\pi6\right)$.',
    'notes': ('Нийлбэрийн томьёо (18-р долоо хоног)-ноос гарна. Илтгэгч хэлбэрээр: eᵃeᵇ = eᵃ⁺ᵇ — шууд.'),
    'steps': [
        {'header': 'Үржүүлэх, хуваах'},
        pen('red', 'bold'), ls(['z₁z₂:   r₁r₂,   φ₁ + φ₂', 'z₁/z₂:   r₁/r₂,   φ₁ - φ₂'], 380, 300, 22, 60),
        pause(500),
        pen('black'), w('z₁ = 2(cos π/3 + i sin π/3),    z₂ = 3(cos π/6 + i sin π/6)', 380, 440, 18),
        pen('blue'), ls(['z₁z₂  =  6(cos π/2 + i sin π/2)  =  6i', 'z₁/z₂  =  (2/3)(cos π/6 + i sin π/6)'], 420, 500, 20, 56),
    ],
}

b5 = {
    'id': 5, 'title': 'Бие даалт', 'minutes': 25, 'row': r'Хэлбэр шилжүүлэх, үйлдэл',
    'tex': r'\textbf{Д1.} Тригонометр хэлбэрт: $\sqrt3+i$; $-2-2i$; $-5i$. \ \textbf{Д2.} $4\left(\cos\frac{2\pi}3+i\sin\frac{2\pi}3\right)$-ийг $a+bi$-д. \ '
           r'\textbf{Д3.} $z_1=2e^{i\pi/4}$, $z_2=e^{i\pi/2}$: $z_1z_2$, $\frac{z_1}{z_2}$. \ \textbf{Д4*.} $\frac{1+i}{1-i}$-ийг тригонометр хэлбэрээр бод.',
    'talk': r'Д1: $2\left(\cos\frac\pi6+i\sin\frac\pi6\right)$; $2\sqrt2\left(\cos\frac{5\pi}4+i\sin\frac{5\pi}4\right)$; $5\left(\cos\frac{3\pi}2+i\sin\frac{3\pi}2\right)$. Д2: $-2+2\sqrt3i$. '
           r'Д3: $2e^{i3\pi/4}$; $2e^{-i\pi/4}$. Д4: $\frac{\sqrt2e^{i\pi/4}}{\sqrt2e^{-i\pi/4}}=e^{i\pi/2}=i$.',
    'notes': 'Д1: -2 - 2i — III мөч, 5π/4 (эсвэл -3π/4).',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', 'тригонометр хэлбэрт:   √3 + i;    -2 - 2i;    -5i'), ('Д2.', '4(cos 2π/3 + i sin 2π/3)   →   a + bi'), ('Д3.', 'z₁ = 2(cos π/4 + i sin π/4),   z₂ = i:    z₁z₂,   z₁/z₂'),
                    ('Д4*.', '(1 + i)/(1 - i)   тригонометр хэлбэрээр')], s=20),
    ],
}

# ── 2-р хэсэг ─────────────────────────────────────────────────────────────

b6 = {
    'id': 6, 'title': 'Муаврын томьёо', 'minutes': 30, 'row': r'$z^n=r^n(\cos n\varphi+i\sin n\varphi)$',
    'full': 'Муаврын томьёо',
    'tex': r'Үржүүлэхийг давтвал \fbox{$z^n=r^n(\cos n\varphi+i\sin n\varphi)$}. $(1+i)^8=(\sqrt2)^8(\cos2\pi+i\sin2\pi)=16$. '
           r'$(\sqrt3+i)^6=2^6(\cos\pi+i\sin\pi)=-64$. Алгебрын аргаар маш урт — тригонометр хэлбэрээр хурдан.',
    'notes': ('8-р долоо хоногийн (1 + i)⁴ = -4-тэй тулга: (√2)⁴(cos π) = -4 ✓.'),
    'steps': [
        {'header': 'Муаврын томьёо'},
        pen('red', 'bold'), w('zⁿ  =  rⁿ (cos nφ + i sin nφ)', 380, 300, 23, boxed=True),
        pause(500),
        pen('blue'), ls(['(1 + i)⁸  =  (√2)⁸ (cos 2π + i sin 2π)  =  16', '(√3 + i)⁶  =  2⁶ (cos π + i sin π)  =  -64'], 380, 410, 20, 60),
        pen('gray'), w('шалгах:   (1 + i)⁴ = 4 cos π = -4  ✓', 380, 560, 19),
    ],
}

b7 = {
    'id': 7, 'title': 'Квадрат язгуур', 'minutes': 35, 'row': r'$(a+bi)^2=w$ → систем; эсвэл $\sqrt r\,e^{i\varphi/2}$',
    'full': 'Комплекс тооны квадрат язгуур',
    'tex': r'$\sqrt{3+4i}$: $(a+bi)^2=3+4i$ → $a^2-b^2=3$, $2ab=4$; $a^2+b^2=|w|=5$ → $a^2=4$, $b^2=1$ → $\pm(2+i)$. '
           r'Тригонометрээр: $w=re^{i\varphi}$ → $\pm\sqrt r\,e^{i\varphi/2}$. $\sqrt i=\pm e^{i\pi/4}=\pm\frac{\sqrt2}2(1+i)$.',
    'notes': ('a² + b² = |w| тэгшитгэлийг нэмэх нь системийг хялбарчилна. Хоёр язгуур эхийн хувьд тэгш хэмтэй.'),
    'steps': [
        {'header': 'Квадрат язгуур'},
        pen('black'), w('√(3 + 4i):    (a + bi)² = 3 + 4i', 380, 300, 21),
        pen('blue'), ls(['a² - b² = 3,    2ab = 4,    a² + b² = 5', 'a² = 4,   b² = 1   →   ±(2 + i)'], 420, 360, 20, 56),
        pause(500),
        pen('black'), *ex(['w = r e', ('^', 'iφ'), '   →   ± √r e', ('^', 'iφ/2')], 380, 500, 21),
        pen('blue'), *ex(['√i  =  ± e', ('^', 'iπ/4'), '  =  ± (√2/2)(1 + i)'], 420, 570, 20),
    ],
}

b8 = {
    'id': 8, 'title': 'Тэгшитгэл', 'minutes': 25, 'row': r'$z^2=w$; комплекс коэффициенттэй квадрат тэгшитгэл',
    'full': 'Квадрат язгуурын хэрэглээ',
    'tex': r'$z^2=-5+12i$: $a^2-b^2=-5$, $ab=6$, $a^2+b^2=13$ → $\pm(2+3i)$. '
           r'$z^2-(3+i)z+(2+2i)=0$: $D=(3+i)^2-4(2+2i)=-2i$, $\sqrt{-2i}=\pm(1-i)$ → $z=\frac{3+i\pm(1-i)}2$ → $2$, $1+i$.',
    'notes': ('Комплекс коэффициенттэй үед язгуурууд хосмог байх албагүй.'),
    'steps': [
        {'header': 'Тэгшитгэл'},
        pen('black'), w('z² = -5 + 12i', 380, 300, 21), pen('blue'), w('a² + b² = 13,   ab = 6   →   ±(2 + 3i)', 680, 300, 20),
        pause(500),
        pen('black'), w('z² - (3 + i)z + (2 + 2i) = 0', 380, 400, 21),
        pen('blue'), ls(['D = (3 + i)² - 4(2 + 2i)  =  -2i', '√(-2i) = ±(1 - i)   →   z = 2,   z = 1 + i'], 420, 460, 20, 56),
    ],
}

b9 = {
    'id': 9, 'title': 'Бие даалт 2', 'minutes': 30, 'row': r'Муавр, язгуур',
    'tex': r'\textbf{Д1.} $(1-i)^6$. \ \textbf{Д2.} $\left(\cos\frac\pi9+i\sin\frac\pi9\right)^{9}$. \ \textbf{Д3.} $\sqrt{-3-4i}$. \ \textbf{Д4*.} $z^2=2i$.',
    'talk': r'Д1: $(\sqrt2)^6e^{-i3\pi/2}=8i$. Д2: $\cos\pi+i\sin\pi=-1$. Д3: $\pm(1-2i)$. Д4: $\pm(1+i)$.',
    'notes': 'Д1: 1 - i = √2 e^(-iπ/4).',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', '(1 - i)⁶'), ('Д2.', '(cos π/9 + i sin π/9)⁹'), ('Д3.', '√(-3 - 4i)'), ('Д4*.', 'z² = 2i')], s=22),
    ],
}

b10 = {
    'id': 10, 'title': 'Дүгнэлт', 'minutes': 30, 'row': 'Гол санаа, гэрийн даалгавар',
    'full': 'Дүгнэлт ба гэрийн даалгавар',
    'tex': r'$z=r(\cos\varphi+i\sin\varphi)=re^{i\varphi}$; үржвэр: $r$ үржих, $\varphi$ нэмэх; хуваалт: хуваах, хасах; Муавр $z^n$; квадрат язгуур — систем эсвэл $\sqrt re^{i\varphi/2}$.',
    'notes': ('Хариу (багшид): Г1: 2(cos(-π/3) + i sin(-π/3)). Г2: (√2)¹⁰ e^(i10π/4) = 32 e^(iπ/2) = 32i. Г3: a² + b² = 10, a² - b² = 8 → ±(3 + i). '
              'Г4*: -16 = 16(cos π + i sin π) → z = 2(cos((π + 2kπ)/4) + i sin(...)), k = 0..3 → √2(±1 ± i).'),
    'steps': summary(['z = r(cos φ + i sin φ)', 'үржвэр:  r · r,  φ + φ;    хуваалт:  r / r,  φ - φ', 'zⁿ = rⁿ (cos nφ + i sin nφ)', '√w:   систем  эсвэл  √r,  φ/2'],
                     ['Г1.    1 - √3 i   тригонометр хэлбэрт', 'Г2.    (1 + i)¹⁰', 'Г3.    √(8 + 6i)', 'Г4*.  z⁴ = -16   (4 язгуур)']),
}

build(WEEK, TITLE, parts2('Тригонометр ба илтгэгч хэлбэр', 'Муавр, квадрат язгуур'), [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10],
      homework_tex=r'\textbf{Г1.} Хэлбэр. \ \textbf{Г2.} Муавр. \ \textbf{Г3.} Язгуур. \ \textbf{Г4*.} Дөрвөн язгуур.',
      answers_tex=r'Г1 — $2\left(\cos\frac{-\pi}3+i\sin\frac{-\pi}3\right)$. \ Г2 — $32i$. \ Г3 — $\pm(3+i)$. \ Г4 — $\sqrt2(\pm1\pm i)$.')
