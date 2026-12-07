#!/usr/bin/env python3
"""12-р ангийн математик · 18-р долоо хоног · sin(α ± β), cos(α ± β), tg(α ± β); давхар өнцөг; зэрэг бууруулах (cos², sin²); туслах өнцөг a sin x + b cos x = R sin(x + α); адилтгал батлах"""
from g12 import *

WEEK = 18
DATE = wdate(WEEK)
TITLE = 'Тригонометрийн адилтгал ба томьёонууд'

b1 = {
    'id': 1, 'title': 'Нээлт', 'minutes': 15, 'row': r'$\sin75°$-ийг тооцоолуургүй?',
    'tex': r'\textcolor{mmorange}{\textbf{Асуулт:}} $75°=45°+30°$. $\sin75°=\sin45°+\sin30°$ байж болох уу? Тооцоолуураар шалга: $\sin75°\approx0{,}966$, $\sin45°+\sin30°\approx1{,}207$.',
    'talk': r'Болохгүй (1-ээс их ч гарна!). Зөв томьёо: $\sin(\alpha+\beta)=\sin\alpha\cos\beta+\cos\alpha\sin\beta$ → $\frac{\sqrt2}2\cdot\frac{\sqrt3}2+\frac{\sqrt2}2\cdot\frac12=\frac{\sqrt6+\sqrt2}4\approx0{,}966$ ✓.',
    'notes': ('«Функц шугаман биш» гэдгийг мэдрүүлэх: sin(a + b) ≠ sin a + sin b, (a + b)² ≠ a² + b² шиг.'),
    'steps': [
        *ma_opening(WEEK, 'Тригонометрийн томьёо', DATE),
        pen('black'), w('sin 75° = sin 45° + sin 30° ?', 380, 300, 22),
        pen('gray'), w('0,966   ≠   1,207', 380, 370, 20),
        pause(700),
        pen('blue'), ls(['sin(α + β) = sin α cos β + cos α sin β', '= (√2/2)(√3/2) + (√2/2)(1/2)  =  (√6 + √2)/4'], 380, 460, 20, 60),
    ],
}

b2 = {
    'id': 2, 'title': 'Нийлбэр, ялгавар', 'minutes': 30, 'row': r'$\sin(\alpha\pm\beta)$, $\cos(\alpha\pm\beta)$, $\mathrm{tg}(\alpha\pm\beta)$',
    'full': 'Нийлбэр ба ялгаврын томьёо',
    'tex': r'$\sin(\alpha\pm\beta)=\sin\alpha\cos\beta\pm\cos\alpha\sin\beta$; $\cos(\alpha\pm\beta)=\cos\alpha\cos\beta\mp\sin\alpha\sin\beta$; '
           r'$\mathrm{tg}(\alpha\pm\beta)=\frac{\mathrm{tg}\alpha\pm\mathrm{tg}\beta}{1\mp\mathrm{tg}\alpha\,\mathrm{tg}\beta}$. Баталгаа — 11-р ангийн скаляр үржвэр (нэгж векторууд).',
    'notes': ('cos-д тэмдэг эсрэг (∓) — түгээмэл алдаа. 11-р долоо хоногийн комплекс үржвэрээс ч гарна.'),
    'steps': [
        {'header': 'Нийлбэр, ялгавар'},
        pen('red', 'bold'), ls(['sin(α ± β)  =  sin α cos β  ±  cos α sin β', 'cos(α ± β)  =  cos α cos β  ∓  sin α sin β', 'tg(α ± β)  =  (tg α ± tg β) / (1 ∓ tg α tg β)'], 380, 300, 21, 64),
        pause(500),
        pen('gray'), w('cos-д тэмдэг эсрэг!', 380, 520, 20),
    ],
}

b3 = {
    'id': 3, 'title': 'Хэрэглээ', 'minutes': 30, 'row': r'Онцгой бус өнцөг; илэрхийлэл хураах',
    'full': 'Нийлбэрийн томьёоны хэрэглээ',
    'tex': r'$\cos15°=\cos(45°-30°)=\frac{\sqrt6+\sqrt2}4$. $\mathrm{tg}105°=\frac{\sqrt3+1}{1-\sqrt3}=-2-\sqrt3$. '
           r'$\sin50°\cos10°+\cos50°\sin10°=\sin60°=\frac{\sqrt3}2$. $\sin\alpha=\frac35$, $\cos\beta=\frac{12}{13}$ (I мөч): $\sin(\alpha+\beta)=\frac35\cdot\frac{12}{13}+\frac45\cdot\frac5{13}=\frac{56}{65}$.',
    'notes': ('Хураах — томьёог урвуугаар таних.'),
    'steps': [
        {'header': 'Хэрэглээ'},
        pen('blue'), ls(['cos 15° = cos(45° - 30°) = (√6 + √2)/4', 'tg 105° = (√3 + 1)/(1 - √3) = -2 - √3', 'sin 50° cos 10° + cos 50° sin 10° = sin 60°'], 380, 300, 20, 60),
        pause(500),
        pen('black'), w('sin α = 3/5,   cos β = 12/13:', 380, 500, 20),
        pen('blue'), w('sin(α + β) = 36/65 + 20/65 = 56/65', 420, 560, 20),
    ],
}

b4 = {
    'id': 4, 'title': 'Давхар өнцөг', 'minutes': 30, 'row': r'$\sin2\alpha=2\sin\alpha\cos\alpha$; $\cos2\alpha$ — гурван хэлбэр',
    'full': 'Давхар өнцгийн томьёо',
    'tex': r'$\beta=\alpha$: \fbox{$\sin2\alpha=2\sin\alpha\cos\alpha$}, \fbox{$\cos2\alpha=\cos^2\alpha-\sin^2\alpha=2\cos^2\alpha-1=1-2\sin^2\alpha$}, $\mathrm{tg}2\alpha=\frac{2\mathrm{tg}\alpha}{1-\mathrm{tg}^2\alpha}$. '
           r'$\sin\alpha=\frac35$ (I): $\sin2\alpha=\frac{24}{25}$, $\cos2\alpha=1-\frac{18}{25}=\frac7{25}$.',
    'notes': ('cos 2α-ийн гурван хэлбэрээс тохиромжтойг сонгох.'),
    'steps': [
        {'header': 'Давхар өнцөг'},
        pen('red', 'bold'), ls(['sin 2α  =  2 sin α cos α', 'cos 2α  =  cos²α - sin²α  =  2cos²α - 1  =  1 - 2sin²α', 'tg 2α  =  2 tg α / (1 - tg²α)'], 380, 300, 20, 62),
        pause(500),
        pen('blue'), ls(['sin α = 3/5:   sin 2α = 2 · 3/5 · 4/5 = 24/25', 'cos 2α = 1 - 2 · 9/25 = 7/25'], 380, 510, 20, 56),
    ],
}

b5 = {
    'id': 5, 'title': 'Бие даалт', 'minutes': 25, 'row': r'Нийлбэр, давхар өнцөг',
    'tex': r'\textbf{Д1.} $\sin15°$; $\cos75°$. \ \textbf{Д2.} $\cos80°\cos20°+\sin80°\sin20°$. \ \textbf{Д3.} $\cos\alpha=-\frac45$, II мөч — $\sin2\alpha$, $\cos2\alpha$, $\mathrm{tg}2\alpha$. \ '
           r'\textbf{Д4*.} $\mathrm{tg}(\alpha+\beta)$, $\mathrm{tg}\alpha=2$, $\mathrm{tg}\beta=3$ — $\alpha+\beta$ ($\alpha,\beta$ хурц).',
    'talk': r'Д1: $\frac{\sqrt6-\sqrt2}4$ (хоёулаа). Д2: $\cos60°=\frac12$. Д3: $\sin\alpha=\frac35$: $-\frac{24}{25}$; $\frac7{25}$; $-\frac{24}7$. Д4: $\frac5{1-6}=-1$ → $\alpha+\beta=135°$.',
    'notes': 'Д4*: хоёр хурц өнцгийн нийлбэр (0°; 180°)-д; tg = -1 → 135°.',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', 'sin 15°;      cos 75°'), ('Д2.', 'cos 80° cos 20° + sin 80° sin 20°'), ('Д3.', 'cos α = -4/5,   II мөч:   sin 2α,  cos 2α,  tg 2α'),
                    ('Д4*.', 'tg α = 2,   tg β = 3   (хурц)   →   α + β')], s=21),
    ],
}

# ── 2-р хэсэг ─────────────────────────────────────────────────────────────

b6 = {
    'id': 6, 'title': 'Зэрэг бууруулах', 'minutes': 25, 'row': r'$\cos^2\alpha=\frac{1+\cos2\alpha}2$, $\sin^2\alpha=\frac{1-\cos2\alpha}2$',
    'full': 'Зэрэг бууруулах томьёо',
    'tex': r'$\cos2\alpha$-ийн томьёоноос: \fbox{$\cos^2\alpha=\frac{1+\cos2\alpha}2$}, \fbox{$\sin^2\alpha=\frac{1-\cos2\alpha}2$}. '
           r'$\cos^215°=\frac{1+\frac{\sqrt3}2}2=\frac{2+\sqrt3}4$; $\sin^2x$-ийн интеграл (24-р долоо хоног)-д зайлшгүй.',
    'notes': ('Хагас өнцөг: cos(α/2) = ±√((1 + cos α)/2).'),
    'steps': [
        {'header': 'Зэрэг бууруулах'},
        pen('red', 'bold'), ls(['cos²α  =  (1 + cos 2α) / 2', 'sin²α  =  (1 - cos 2α) / 2'], 380, 300, 23, 64),
        pause(500),
        pen('blue'), w('cos²15°  =  (1 + √3/2)/2  =  (2 + √3)/4', 380, 460, 20),
        pen('gray'), w('интеграл (24-р долоо хоног)', 380, 540, 19),
    ],
}

b7 = {
    'id': 7, 'title': 'Туслах өнцөг', 'minutes': 35, 'row': r'$a\sin x+b\cos x=R\sin(x+\alpha)$, $R=\sqrt{a^2+b^2}$',
    'full': 'Туслах өнцгийн томьёо',
    'tex': r'\fbox{$a\sin x+b\cos x=R\sin(x+\alpha)$}, $R=\sqrt{a^2+b^2}$, $\cos\alpha=\frac aR$, $\sin\alpha=\frac bR$. '
           r'$\sin x+\sqrt3\cos x=2\sin\left(x+\frac\pi3\right)$; $3\sin x+4\cos x=5\sin(x+\alpha)$, $\mathrm{tg}\,\alpha=\frac43$, $\alpha\approx53{,}1°$ — хамгийн их утга 5, бага $-5$.',
    'notes': ('Хоёр долгионыг нэг долгион болгох — физикт (хэлбэлзэл). Max/min-ийг уламжлалгүй олох.'),
    'steps': [
        {'header': 'Туслах өнцөг'},
        pen('red', 'bold'), w('a sin x + b cos x  =  R sin(x + α)', 380, 300, 22, boxed=True),
        pen('gray'), w('R = √(a² + b²),   cos α = a/R,   sin α = b/R', 380, 370, 19),
        pause(500),
        pen('blue'), ls(['sin x + √3 cos x  =  2 sin(x + π/3)', '3 sin x + 4 cos x  =  5 sin(x + α),   α ≈ 53,1°', 'max 5,   min -5'], 380, 460, 20, 58),
    ],
}

b8 = {
    'id': 8, 'title': 'Адилтгал батлах', 'minutes': 25, 'row': r'Нэг талаас эхэлж нөгөө тал руу',
    'full': 'Тригонометрийн адилтгал батлах',
    'tex': r'$(\sin x+\cos x)^2=1+\sin2x$: зүүн $=\sin^2x+2\sin x\cos x+\cos^2x$ ✓. '
           r'$\frac{1-\cos2x}{\sin2x}=\frac{2\sin^2x}{2\sin x\cos x}=\mathrm{tg}\,x$ ✓. $\cos^4x-\sin^4x=\cos2x$ ✓.',
    'notes': ('Хоёр талыг зэрэг хувиргахгүй — нэг талаас. Ихэнхдээ «төвөгтэй» талаас эхэл.'),
    'steps': [
        {'header': 'Адилтгал батлах'},
        pen('black'), w('(sin x + cos x)²  =  1 + sin 2x', 380, 300, 21),
        pen('blue'), w('sin²x + 2 sin x cos x + cos²x  ✓', 420, 360, 20),
        pause(500),
        pen('black'), w('(1 - cos 2x) / sin 2x  =  tg x', 380, 450, 21),
        pen('blue'), w('2 sin²x / (2 sin x cos x)  ✓', 420, 510, 20),
        pen('gray'), w('cos⁴x - sin⁴x  =  cos 2x', 380, 600, 19),
    ],
}

b9 = {
    'id': 9, 'title': 'Бие даалт 2', 'minutes': 30, 'row': r'Туслах өнцөг, батлах',
    'tex': r'\textbf{Д1.} $\sin x-\cos x$-ийг $R\sin(x+\alpha)$ хэлбэрт. \ \textbf{Д2.} $5\sin x+12\cos x$-ийн хамгийн их утга. \ \textbf{Д3.} Батал: $\frac{\sin2x}{1+\cos2x}=\mathrm{tg}\,x$. \ '
           r'\textbf{Д4*.} $\sin^2x$-ийг $\cos2x$-ээр, $\sin^4x$-ийг $\cos2x$, $\cos4x$-ээр.',
    'talk': r'Д1: $\sqrt2\sin\left(x-\frac\pi4\right)$. Д2: 13. Д3: $\frac{2\sin x\cos x}{2\cos^2x}$. Д4: $\frac{1-\cos2x}2$; $\left(\frac{1-\cos2x}2\right)^2=\frac38-\frac12\cos2x+\frac18\cos4x$.',
    'notes': 'Д4*: cos²2x-ийг дахин бууруулна.',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', 'sin x - cos x   →   R sin(x + α)'), ('Д2.', '5 sin x + 12 cos x:   хамгийн их утга'), ('Д3.', 'батал:   sin 2x / (1 + cos 2x) = tg x'),
                    ('Д4*.', 'sin⁴x   →   cos 2x,  cos 4x-ээр')], s=21),
    ],
}

b10 = {
    'id': 10, 'title': 'Дүгнэлт', 'minutes': 30, 'row': 'Гол санаа, гэрийн даалгавар',
    'full': 'Дүгнэлт ба гэрийн даалгавар',
    'tex': r'$\sin(\alpha\pm\beta)$, $\cos(\alpha\pm\beta)$ (тэмдэг эсрэг); $\sin2\alpha$, $\cos2\alpha$ (3 хэлбэр); $\cos^2$, $\sin^2$ бууруулах; $a\sin x+b\cos x=R\sin(x+\alpha)$.',
    'notes': ('Хариу (багшид): Г1: sin 105° = (√6 + √2)/4. Г2: tg α = 1/2: tg 2α = 1/(3/4) = 4/3. Г3: R = 2, cos α = √3/2, sin α = 1/2 → 2 sin(x + π/6). Г4*: sin 3x = 3 sin x - 4 sin³x.'),
    'steps': summary(['sin(α ± β),   cos(α ± β):   тэмдэг ∓', 'sin 2α = 2 sin α cos α;   cos 2α — 3 хэлбэр', 'cos²α = (1 + cos 2α)/2', 'a sin x + b cos x = R sin(x + α)'],
                     ['Г1.    sin 105°', 'Г2.    tg α = 1/2   →   tg 2α', 'Г3.    √3 sin x + cos x   →   R sin(x + α)', 'Г4*.  sin 3x-ийг sin x-ээр илэрхийл']),
}

build(WEEK, TITLE, parts2('Нийлбэр, ялгавар, давхар өнцөг', 'Бууруулах, туслах өнцөг, батлах'), [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10],
      homework_tex=r'\textbf{Г1.} $\sin105°$. \ \textbf{Г2.} $\mathrm{tg}2\alpha$. \ \textbf{Г3.} Туслах өнцөг. \ \textbf{Г4*.} Гурвалсан өнцөг.',
      answers_tex=r'Г1 — $\frac{\sqrt6+\sqrt2}4$. \ Г2 — $\frac43$. \ Г3 — $2\sin(x+\frac\pi6)$. \ Г4 — $3\sin x-4\sin^3x$.')
