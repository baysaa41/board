#!/usr/bin/env python3
"""11-р ангийн математик · 15-р долоо хоног · Нэгж тойрог: cos θ, sin θ — цэгийн координат; мөч дэх тэмдэг; 30°, 45°, 60° утга; холбоот өнцөг; sin² + cos² = 1, tg = sin/cos"""
import math
from g11 import *

WEEK = 15
DATE = wdate(WEEK)
TITLE = 'Тригонометр функцийн утга, адилтгал'


def unit(cx, cy, R, deg=None, label=None, color='red', s=17):
    """Нэгж тойрог; deg өгвөл тухайн өнцгийн цэг ба проекцууд."""
    out = [*axes(cx, cy, R + 40, R + 40, R + 40, R + 40, labels=False), pen('gray'), circle(cx, cy, R),
           pen('black'), cw('1', cx + R + 10, cy + 22, 14), cw('1', cx - 14, cy - R - 6, 14)]
    if deg is not None:
        a = math.radians(deg)
        px, py = cx + R * math.cos(a), cy - R * math.sin(a)
        out += [pen(color, 'bold'), line((cx, cy), (px, py)), {'dot': [px, py, 6]},
                pen('blue'), line((px, py), (px, cy)), pen('green'), line((px, py), (cx, py)),
                pen('red'), arc(cx, cy, 28, 0, deg, 16)]
        if label:
            out += [pen(color), w(label, px + (10 if math.cos(a) >= 0 else -150), py - 10, s)]
    return out


b1 = {
    'id': 1, 'title': 'Нээлт', 'minutes': 15, 'row': r'Хүрдний суудал — өнцөг 90°-ээс их үед өндөр?',
    'tex': r'Радиус 1 (×10 м) хүрдэн цагийн зүүний эсрэг эргэнэ. Суудлын байрлал $(x;y)$. \textcolor{mmorange}{\textbf{Асуулт:}} 30° эргэхэд $y$? 150° эргэхэд? 210°-д?',
    'talk': r'30°: $y=\frac12$; 150°: мөн $\frac12$; 210°: $-\frac12$. Тэгш өнцөгт гурвалжны $\sin$ — зөвхөн хурц өнцөгт; нэгж тойрогоор \textbf{дурын} өнцөгт тодорхойлно.',
    'notes': ('Хүрдний загвар — 16-р долоо хоногийн синусоид графикийн сэдэл.'),
    'steps': [
        *ma_opening(WEEK, 'Тригонометр функц', DATE),
        *unit(1250, 470, 150, 150, 'P(?; ?)'),
        pen('black'), ls(['30°  эргэхэд  y = ?', '150°?     210°?'], 380, 300, 21, 60),
        pause(700),
        pen('blue'), ls(['1/2,    1/2,    -1/2', 'дурын өнцөгт  →  нэгж тойрог'], 380, 460, 21, 60),
    ],
}

b2 = {
    'id': 2, 'title': 'Нэгж тойрог', 'minutes': 30, 'row': r'$P(\cos\theta;\sin\theta)$; $\mathrm{tg}\,\theta=\frac{\sin\theta}{\cos\theta}$',
    'full': 'Нэгж тойрог ба тригонометр функц',
    'tex': r'Ox-ийн эерэг чиглэлээс цагийн зүүний эсрэг $\theta$ эргүүлсэн нэгж радиусын төгсгөл $P(x;y)$: \fbox{$\cos\theta=x$, $\sin\theta=y$}, $\mathrm{tg}\,\theta=\frac yx$ ($x\ne0$). '
           r'Иймд $-1\le\sin\theta,\cos\theta\le1$. $\cos0=1$, $\sin90°=1$, $\cos180°=-1$, $\sin270°=-1$.',
    'notes': ('Сөрөг өнцөг — цагийн зүүний дагуу. θ ба θ + 360° — ижил цэг (үечлэл, 16-р долоо хоног).'),
    'steps': [
        {'header': 'Нэгж тойрог'},
        *unit(1250, 470, 160, 50, 'P(cos θ; sin θ)'),
        pen('red', 'bold'), ls(['cos θ  =  x', 'sin θ  =  y', 'tg θ  =  y / x'], 380, 300, 23, 60),
        pause(500),
        pen('black'), ls(['-1  ≤  sin θ,  cos θ  ≤  1', 'cos 180° = -1,    sin 270° = -1'], 380, 520, 20, 56),
    ],
}

b3 = {
    'id': 3, 'title': 'Мөч дэх тэмдэг', 'minutes': 25, 'row': r'I — бүгд $+$; II — $\sin$; III — $\mathrm{tg}$; IV — $\cos$',
    'full': 'Тригонометр функцийн тэмдэг',
    'tex': r'I мөч: бүгд эерэг. II: $\sin>0$ ($\cos,\mathrm{tg}<0$). III: $\mathrm{tg}>0$. IV: $\cos>0$. '
           r'$\sin200°<0$, $\cos300°>0$, $\mathrm{tg}\,100°<0$.',
    'notes': ('Цээжлэх хэллэг: «Бүгд — Синус — Тангенс — Косинус». x, y-ийн тэмдгээс шууд гаргаж болно.'),
    'steps': [
        {'header': 'Мөч дэх тэмдэг'},
        *unit(1250, 470, 150),
        pen('blue'), cw('I:  бүгд +', 1340, 380, 18), cw('II:  sin +', 1150, 380, 18), cw('III:  tg +', 1150, 570, 18), cw('IV:  cos +', 1350, 570, 18),
        pause(500),
        pen('black'), ls(['sin 200°  <  0', 'cos 300°  >  0', 'tg 100°  <  0'], 380, 320, 21, 60),
    ],
}

b4 = {
    'id': 4, 'title': 'Онцгой өнцгүүд', 'minutes': 30, 'row': r'$30°$, $45°$, $60°$-ын утгууд',
    'full': '30°, 45°, 60°-ын тригонометр утгууд',
    'tex': r'Тэгш өнцөгт гурвалжнуудаас: $\sin30°=\frac12$, $\sin45°=\frac{\sqrt2}2$, $\sin60°=\frac{\sqrt3}2$; $\cos$ — эсрэг дарааллаар; '
           r'$\mathrm{tg}30°=\frac{\sqrt3}3$, $\mathrm{tg}45°=1$, $\mathrm{tg}60°=\sqrt3$. $0°$, $90°$: $\sin$ 0, 1; $\cos$ 1, 0; $\mathrm{tg}90°$ — тодорхойгүй.',
    'notes': ('Санах арга: sin — √0/2, √1/2, √2/2, √3/2, √4/2. Зөв гурвалжны хагас (30-60-90), тэгш өнцөгт адил хажуут (45-45-90).'),
    'steps': [
        {'header': 'Онцгой өнцгүүд'},
        pen('black'), {'grid': {'at': [380, 280], 'cols': 6, 'rows': 4, 'cell': [130, 56], 'size': 20,
                                'labels': ['', '0', 'π/6', 'π/4', 'π/3', 'π/2', 'sin', '0', '1/2', '√2/2', '√3/2', '1', 'cos', '1', '√3/2', '√2/2', '1/2', '0',
                                           'tg', '0', '√3/3', '1', '√3', '—']}},
        pause(500),
        pen('gray'), w('sin:   √0/2,   √1/2,   √2/2,   √3/2,   √4/2', 380, 560, 19),
    ],
}

b5 = {
    'id': 5, 'title': 'Бие даалт', 'minutes': 25, 'row': r'Тэмдэг, утга',
    'tex': r'\textbf{Д1.} Тэмдэг: $\sin130°$, $\cos250°$, $\mathrm{tg}\,320°$, $\cos\frac{5\pi}6$. \ \textbf{Д2.} $2\sin30°+\sqrt3\,\mathrm{tg}60°$. \ '
           r'\textbf{Д3.} $\sin^245°+\cos^260°$. \ \textbf{Д4*.} $\sin\theta=1$, $0\le\theta<2\pi$ — $\theta$; $\cos\theta=-1$?',
    'talk': r'Д1: $+$, $-$, $-$, $-$. Д2: $1+3=4$. Д3: $\frac12+\frac14=\frac34$. Д4: $\frac\pi2$; $\pi$.',
    'notes': 'Д4*: нэгж тойргийн «онцгой» цэгүүд.',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', 'тэмдэг:   sin 130°,   cos 250°,   tg 320°,   cos 5π/6'), ('Д2.', '2 sin 30° + √3 tg 60°'), ('Д3.', 'sin² 45° + cos² 60°'),
                    ('Д4*.', 'sin θ = 1;    cos θ = -1    (0 ≤ θ < 2π)')], s=20),
    ],
}

# ── 2-р хэсэг ─────────────────────────────────────────────────────────────

b6 = {
    'id': 6, 'title': 'Холбоот өнцөг', 'minutes': 35, 'row': r'Ox-тэй үүсгэх хурц өнцөг + мөчийн тэмдэг',
    'full': 'Дурын өнцгийн утгыг хурц өнцгөөр',
    'tex': r'Холбоот (суурь) өнцөг $\alpha$ — радиус Ox-тэй үүсгэх хурц өнцөг. Утгын хэмжээ ижил, тэмдгийг мөчөөр. '
           r'$\sin150°=\sin30°=\frac12$; $\cos210°=-\cos30°=-\frac{\sqrt3}2$; $\mathrm{tg}315°=-\mathrm{tg}45°=-1$; $\sin\frac{5\pi}3=-\frac{\sqrt3}2$.',
    'notes': ('II: 180° - θ, III: θ - 180°, IV: 360° - θ. Нэгж тойрог дээрх цэгүүдийн тэгш хэмээр тайлбарла.'),
    'steps': [
        {'header': 'Холбоот өнцөг'},
        *unit(1250, 470, 150, 150),
        pen('gray'), line((1250, 470), (1250 + 150 * math.cos(math.radians(30)), 470 - 75)), pen('green'), line((1250 + 130, 395), (1250 - 130, 395)),
        pen('black'), w('II: 180° - θ,   III: θ - 180°,   IV: 360° - θ', 380, 300, 19),
        pause(500),
        pen('blue'), ls(['sin 150° = sin 30° = 1/2', 'cos 210° = -cos 30° = -√3/2', 'tg 315° = -tg 45° = -1', 'sin 5π/3 = -sin π/3 = -√3/2'], 380, 380, 20, 56),
    ],
}

b7 = {
    'id': 7, 'title': 'Үндсэн адилтгал', 'minutes': 30, 'row': r'$\sin^2\theta+\cos^2\theta=1$; $\mathrm{tg}\,\theta=\frac{\sin\theta}{\cos\theta}$',
    'full': 'Тригонометрийн үндсэн адилтгалууд',
    'tex': r'Нэгж тойрогт $x^2+y^2=1$ → \fbox{$\sin^2\theta+\cos^2\theta=1$}; \fbox{$\mathrm{tg}\,\theta=\frac{\sin\theta}{\cos\theta}$}. '
           r'$\sin\alpha=\frac35$, $\alpha$ — II мөч: $\cos\alpha=-\sqrt{1-\frac9{25}}=-\frac45$, $\mathrm{tg}\,\alpha=-\frac34$.',
    'notes': ('Язгуур гаргахад ± — мөчөөр тэмдгийг сонго. 3-4-5 гурвалжин.'),
    'steps': [
        {'header': 'Үндсэн адилтгал'},
        pen('red', 'bold'), ls(['sin²θ + cos²θ  =  1', 'tg θ  =  sin θ / cos θ'], 380, 300, 23, 64),
        pause(500),
        pen('black'), w('sin α = 3/5,    α — II мөч', 380, 450, 21),
        pen('blue'), ls(['cos α  =  -√(1 - 9/25)  =  -4/5', 'tg α  =  -3/4'], 420, 510, 21, 58),
    ],
}

b8 = {
    'id': 8, 'title': 'Хялбарчлах, батлах', 'minutes': 25, 'row': r'$1+\mathrm{tg}^2\theta=\frac1{\cos^2\theta}$ гэх мэт',
    'full': 'Илэрхийлэл хялбарчлах, адилтгал батлах',
    'tex': r'$\frac{1-\cos^2\alpha}{\sin\alpha}=\frac{\sin^2\alpha}{\sin\alpha}=\sin\alpha$. $1+\mathrm{tg}^2\theta=\frac{\cos^2\theta+\sin^2\theta}{\cos^2\theta}=\frac1{\cos^2\theta}$. '
           r'$(\sin\theta+\cos\theta)^2=1+2\sin\theta\cos\theta$. Батлахдаа нэг талаас нөгөө тал руу хувирга.',
    'notes': ('Хоёр талыг зэрэг хувиргах нь буруу логик — нэг талаас эхэл. sin² θ = (sin θ)².'),
    'steps': [
        {'header': 'Хялбарчлах, батлах'},
        pen('black'), w('(1 - cos²α) / sin α  =  sin²α / sin α  =  sin α', 380, 300, 20),
        pause(500),
        pen('blue'), ls(['1 + tg²θ  =  (cos²θ + sin²θ) / cos²θ', '=  1 / cos²θ'], 380, 400, 20, 56),
        pause(500),
        pen('red'), w('(sin θ + cos θ)²  =  1 + 2 sin θ cos θ', 380, 560, 20),
    ],
}

b9 = {
    'id': 9, 'title': 'Бие даалт 2', 'minutes': 30, 'row': r'Холбоот өнцөг, адилтгал',
    'tex': r'\textbf{Д1.} $\cos135°$, $\sin240°$, $\mathrm{tg}\frac{7\pi}6$, $\cos\frac{11\pi}6$. \ \textbf{Д2.} $\cos\alpha=-\frac5{13}$, $\alpha$ — III мөч: $\sin\alpha$, $\mathrm{tg}\,\alpha$. \ '
           r'\textbf{Д3.} Хялбарчил: $\cos\theta\,\mathrm{tg}\,\theta$; $\frac{\sin^2\theta}{1-\cos\theta}$. \ \textbf{Д4*.} $\mathrm{tg}\,\alpha=2$, I мөч — $\sin\alpha$, $\cos\alpha$.',
    'talk': r'Д1: $-\frac{\sqrt2}2$, $-\frac{\sqrt3}2$, $\frac{\sqrt3}3$, $\frac{\sqrt3}2$. Д2: $-\frac{12}{13}$, $\frac{12}5$. Д3: $\sin\theta$; $1+\cos\theta$. Д4: $\cos^2\alpha=\frac15$: $\frac{2}{\sqrt5}$, $\frac1{\sqrt5}$.',
    'notes': 'Д4*: 1 + tg²α = 1/cos²α.',
    'steps': [
        {'header': 'Бие даалт'},
        *task_list([('Д1.', 'cos 135°,    sin 240°,    tg 7π/6,    cos 11π/6'), ('Д2.', 'cos α = -5/13,   III мөч   →   sin α,  tg α'),
                    ('Д3.', 'хялбарчил:    cos θ · tg θ;     sin²θ / (1 - cos θ)'), ('Д4*.', 'tg α = 2,   I мөч   →   sin α,  cos α')], s=20),
    ],
}

b10 = {
    'id': 10, 'title': 'Дүгнэлт', 'minutes': 30, 'row': 'Гол санаа, гэрийн даалгавар',
    'full': 'Дүгнэлт ба гэрийн даалгавар',
    'tex': r'$P(\cos\theta;\sin\theta)$; мөчийн тэмдэг; 30°, 45°, 60°; холбоот өнцөг; $\sin^2+\cos^2=1$, $\mathrm{tg}=\frac{\sin}{\cos}$.',
    'notes': ('Хариу (багшид): Г1: cos 120° = -1/2, tg 135° = -1, sin 420° = sin 60° = √3/2. Г2: IV мөч → sin α = -4/5, tg α = -4/3. '
              'Г3: (1 - sin²)/cos = cos. Г4*: sin⁴ - cos⁴ = (sin² - cos²)(sin² + cos²) = sin² - cos².'),
    'steps': summary(['P(cos θ; sin θ)', 'I бүгд,  II sin,  III tg,  IV cos', 'холбоот өнцөг  +  тэмдэг', 'sin² + cos² = 1,    tg = sin / cos'],
                     ['Г1.    cos 120°,    tg 135°,    sin 420°', 'Г2.    cos α = 3/5,   IV мөч   →   sin α,  tg α', 'Г3.    (1 - sin²θ) / cos θ   хялбарчил',
                      'Г4*.  sin⁴θ - cos⁴θ  =  sin²θ - cos²θ   батал']),
}

build(WEEK, TITLE, parts2('Нэгж тойрог, тэмдэг, онцгой утга', 'Холбоот өнцөг, адилтгал'), [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10],
      homework_tex=r'\textbf{Г1.} Утгууд. \ \textbf{Г2.} $\sin$, $\mathrm{tg}$. \ \textbf{Г3.} Хялбарчлах. \ \textbf{Г4*.} Батлах.',
      answers_tex=r'Г1 — $-\frac12$; $-1$; $\frac{\sqrt3}2$. \ Г2 — $-\frac45$; $-\frac43$. \ Г3 — $\cos\theta$. \ Г4 — адилтгал.')
