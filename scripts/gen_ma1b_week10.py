#!/usr/bin/env python3
"""Математик анализ 1B · 10-р долоо хоног · Эх функц ба тодорхой биш интеграл → week10.json + lesson_plan.tex"""
from ma1b import *

WEEK = 10
DATE = wdate(WEEK)
TITLE = 'Эх функц ба тодорхой биш интеграл'


def I(rest, x, y, s=19, pre=''):
    """Тодорхой биш интеграл: ∫ rest."""
    return integ('', '', rest, x, y, s, pre=pre)


# ── 1-р хэсэг ─────────────────────────────────────────────────────────────

b1 = {
    'id': 1, 'title': 'Нээлт', 'minutes': 10, 'row': r"$v(t)=10t$ мэдэгдэж байвал $s(t)=$? — уламжлалын урвуу",
    'tex': r"Уламжлал: $s(t)\to v(t)=s'(t)$. \textcolor{mmorange}{\textbf{Асуулт:}} хурд $v(t)=10t$ мэдэгдэж байвал замыг $s(t)$ олох уу? $s=5t^2$? $5t^2+3$?",
    'talk': r"Урвуу үйлдэл — интегралчлал. Хариу нэг биш: $5t^2+C$; $C$-г эхний нөхцөлөөс ($s(0)$) олно.",
    'notes': ('4–9-р долоо хоногт функцээс уламжлалыг олсон: s(t) → v(t) = s′(t). Одоо урвуу бодлого: хурд v(t) = 10t мэдэгдэж байвал зам s(t)? s = 5t²-ийн уламжлал 10t; '
              'гэхдээ 5t² + 3, 5t² − 7 ч мөн. Хариу — функцүүдийн бүхэл бүл 5t² + C. C-г эхлэлийн байрлалаас олно. Энэ урвуу үйлдэл — интегралчлал; анализын хоёр дахь хагас эхэлж байна.'),
    'steps': [
        *ma_opening(WEEK, TITLE, DATE),
        pen('black'), w("уламжлал:     s(t)   →   v(t) = s′(t)", 380, 280, 21),
        pen('blue'), w("урвуу:     v(t)   →   s(t) = ?", 380, 370, 21),
        pause(700),
        pen('orange', 'bold'), w('Асуулт:', 380, 500, 22),
        pen('black'), w("v(t) = 10t:     s(t) = 5t² ?     5t² + 3 ?     5t² - 7 ?", 420, 580, 21),
        pen('red', 'bold'), w('?', 1600, 700, 80),
    ],
}

PX, PY, PU = 1450, 700, 75
par = [*fig_axes(PX, PY, 260, 280, 440, 30)]
for c, col in ((-1, 'gray'), (0, 'blue'), (1, 'green'), (2, 'orange')):
    par += [pen(col, 'bold' if c == 0 else None), *curve(lambda x, c=c: 0.5 * x * x + c + 1.5, -3.2, 3.2, PX, PY, PU, ymax=5.6)]
par += [pen('black'), w('F + C', PX + 150, PY - 400, 16)]

b2 = {
    'id': 2, 'title': 'Эх функц', 'minutes': 20, 'row': r"$F'=f$; $F+C$; хоёр эх функцийн ялгавар тогтмол",
    'full': 'Эх функц',
    'tex': r"$F$ нь $f$-ийн эх функц: \fbox{$F'(x)=f(x)$}. $F$ эх функц бол $F+C$ ч мөн. Хоёр эх функцийн ялгавар тогтмол: $(F_1-F_2)'=0\Rightarrow F_1-F_2=C$ (Лагранжийн мөрдлөг). "
           r"Геометр: графикууд босоо чиглэлд шилжсэн «зэрэгцээ» муруйнууд.",
    'notes': ("Завсар дээр F′(x) = f(x) бол F нь f-ийн эх функц. Жишээ: x² нь 2x-ийн, sin x нь cos x-ийн эх функц. F эх функц бол F + C ч мөн (тогтмолын уламжлал 0). "
              "Эсрэгээр: хоёр эх функцийн ялгаварын уламжлал 0 → тогтмол (7-р долоо хоногийн мөрдлөг). Тиймээс бүх эх функц = F + C. Зураг: ½x² + C — босоо чиглэлд шилжсэн "
              "ижил хэлбэрийн муруйнууд, x тус бүр дээр шүргэгч нь параллель."),
    'steps': [
        {'header': 'Эх функц'},
        pen('red', 'bold'), w("F′(х)  =  f(х)", 380, 280, 24, boxed=True),
        pen('black'), w('F  —  f-ийн эх функц', 760, 280, 19),
        pause(700),
        ls(["(х²)′ = 2х     ⇒     х²  —  2х-ийн эх функц", "F  эх функц   ⇒   F + C  ч мөн"], 400, 400, 19, 60),
        pen('blue', 'bold'), w("(F₁ - F₂)′ = 0   ⇒   F₁ - F₂ = C", 400, 580, 20, underline=True),
        pen('gray'), w('(7-р долоо хоногийн мөрдлөг)', 400, 650, 16),
        *par,
    ],
}

b3 = {
    'id': 3, 'title': 'Тодорхой биш интеграл', 'minutes': 20, 'row': r"$\int f\,dx=F+C$; чанарууд",
    'full': 'Тодорхой биш интеграл ба чанарууд',
    'tex': r"\fbox{$\int f(x)\,dx=F(x)+C$}. Чанар: $\left(\int f\,dx\right)'=f$, $d\int f\,dx=f\,dx$, $\int dF=F+C$, $\int(af\pm bg)\,dx=a\int f\,dx\pm b\int g\,dx$. "
           r"$\int10t\,dt=5t^2+C$; $s(0)=3\Rightarrow C=3$.",
    'notes': ("Бүх эх функцийн олонлогийг тодорхой биш интеграл гэж ∫f(x)dx гэж тэмдэглэнэ: ∫f dx = F + C. f — интегралчлагдах функц, f dx — интеграл доорх илэрхийлэл. "
              "Чанар: уламжлал ба интеграл харилцан урвуу — (∫f dx)′ = f, ∫dF = F + C; шугаман. Нээлт: ∫10t dt = 5t² + C, s(0) = 3 бол C = 3. Шалгах: үргэлж үр дүнгээ уламжилж шалга!"),
    'steps': [
        {'header': 'Тодорхой биш интеграл'},
        pen('red', 'bold'), *I('f(х) dх  =  F(х) + C', 380, 290, 22),
        pen('red'), {'box': [362, 232, 860, 335]},
        pause(700),
        pen('black'), ls(["(∫ f dх)′  =  f,          ∫ dF  =  F + C", "∫ (af ± bg) dх  =  a ∫ f dх  ±  b ∫ g dх"], 400, 420, 19, 60),
        pen('green', 'bold'), w('Нээлт:', 380, 580, 18),
        pen('black'), w("∫ 10t dt  =  5t² + C,       s(0) = 3   ⇒   C = 3", 500, 580, 19),
        pen('blue'), w('үргэлж уламжилж шалга!', 400, 690, 18, underline=True),
    ],
}

table = ["∫ хᵃ dх = хᵃ⁺¹/(a + 1) + C   (a ≠ -1)", "∫ dх/х = ln|х| + C", "∫ aˣ dх = aˣ/ln a + C", "∫ eˣ dх = eˣ + C",
         "∫ sin х dх = -cos х + C", "∫ cos х dх = sin х + C", "∫ dх/cos²х = tg х + C", "∫ dх/sin²х = -ctg х + C",
         "∫ dх/(1 + х²) = arctg х + C", "∫ dх/√(1 - х²) = arcsin х + C", "∫ dх/(х² - a²) = ln|(х - a)/(х + a)|/(2a) + C", "∫ dх/√(х² ± a²) = ln|х + √(х² ± a²)| + C"]

b4 = {
    'id': 4, 'title': 'Хүснэгт', 'minutes': 25, 'row': 'Үндсэн интегралын хүснэгт',
    'full': 'Үндсэн интегралын хүснэгт',
    'tex': r"$\int x^adx=\frac{x^{a+1}}{a+1}$ ($a\ne-1$), $\int\frac{dx}x=\ln|x|$, $\int a^xdx=\frac{a^x}{\ln a}$, $\int e^xdx=e^x$, $\int\sin x\,dx=-\cos x$, $\int\cos x\,dx=\sin x$, "
           r"$\int\frac{dx}{\cos^2x}=\operatorname{tg}x$, $\int\frac{dx}{\sin^2x}=-\operatorname{ctg}x$, $\int\frac{dx}{1+x^2}=\operatorname{arctg}x$, $\int\frac{dx}{\sqrt{1-x^2}}=\arcsin x$, "
           r"$\int\frac{dx}{x^2-a^2}=\frac1{2a}\ln\left|\frac{x-a}{x+a}\right|$, $\int\frac{dx}{\sqrt{x^2\pm a^2}}=\ln\left|x+\sqrt{x^2\pm a^2}\right|$ (бүгд $+C$).",
    'talk': r"Уламжлалын хүснэгтийг урвуугаар уншсан. $\int\frac{dx}x=\ln|x|$ — модуль нь сөрөг $x$-д ч хүчинтэй байлгана. Сүүлийн хоёр — «өндөр логарифм», уламжилж шалга.",
    'notes': ("Уламжлалын хүснэгтийг (4-р долоо хоног) урвуугаар уншина. Онцлог: a = −1 үед ∫dx/x = ln|x| (модуль — x < 0-д ч). Сүүлийн хоёр «өндөр логарифм»-ыг уламжилж шалгаж болно. "
              "Цээжлэх хүснэгт; бусад интегралыг арга (орлуулга, хэсэгчлэх) ашиглан эдгээр рүү шилжүүлнэ."),
    'steps': [
        {'header': 'Үндсэн интегралын хүснэгт'},
        pen('black'), ls(table[0::2], 380, 260, 17, 76),
        ls(table[1::2], 1110, 260, 17, 76),
        pen('blue'), line((1080, 220), (1080, 720)),
    ],
}

b5 = {
    'id': 5, 'title': 'Бие даалт', 'minutes': 45, 'row': r"Хүснэгт ашиглах; $\operatorname{tg}^2x$; эх функц нөхцөлтэй*",
    'tex': r"\textbf{Д1.} $\int\left(3x^2-\frac4x+e^x\right)dx$. \ \textbf{Д2.} $\int\left(\sqrt x+\frac1{\sqrt x}\right)dx$. \ \textbf{Д3.} $\int\operatorname{tg}^2x\,dx$. \ "
           r"\textbf{Д4*.} $F'=2x$, $F(1)=3$ байх $F$.",
    'talk': r"Д1: $x^3-4\ln|x|+e^x+C$. Д2: $\frac23x^{3/2}+2\sqrt x+C$. Д3: $\operatorname{tg}^2x=\frac1{\cos^2x}-1$ $\Rightarrow\operatorname{tg}x-x+C$. Д4: $x^2+2$.",
    'notes': ("Д1: x³ − 4 ln|x| + eˣ + C. Д2: x^(1/2) + x^(−1/2) → (2/3)x^(3/2) + 2√x + C. Д3: tg²x = 1/cos²x − 1 → tg x − x + C (тригонометр адилтгал!). Д4*: F = x² + C, 1 + C = 3 → F = x² + 2."),
    'steps': [
        {'header': 'Бие даалт'},
        pen('green', 'bold'), w('Д1.', 360, 260, 18), pen('black'), *I('(3х² - 4/х + eˣ) dх', 440, 260, 18),
        pause(600),
        pen('green', 'bold'), w('Д2.', 360, 370, 18), pen('black'), *I('(√х + 1/√х) dх', 440, 370, 18),
        pause(600),
        pen('green', 'bold'), w('Д3.', 360, 480, 18), pen('black'), *I('tg²х dх', 440, 480, 18),
        pause(600),
        pen('green', 'bold'), w('Д4*.', 360, 590, 18), pen('black'), w("F′(х) = 2х,   F(1) = 3   байх  F(х)-ийг ол.", 450, 590, 18),
    ],
}

# ── 2-р хэсэг: орлуулга, хэсэгчлэх ────────────────────────────────────────

b6 = {
    'id': 6, 'title': 'Орлуулга I', 'minutes': 25, 'row': r"$\int f(\varphi(x))\varphi'(x)dx=\int f(u)du$; дифференциал дор оруулах",
    'full': 'Орлуулах арга: дифференциал дор оруулах',
    'tex': r"\fbox{$\int f(\varphi(x))\varphi'(x)\,dx=\int f(u)\,du$}, $u=\varphi(x)$ (дифференциалын хэлбэрийн инвариант). $\int\sin3x\,dx=-\frac13\cos3x+C$; "
           r"$\int xe^{x^2}dx=\frac12e^{x^2}+C$; $\int\operatorname{tg}x\,dx=-\ln|\cos x|+C$.",
    'notes': ("6-р долоо хоногийн хэлбэрийн инвариант: dF(u) = f(u)du нь u = φ(x) үед ч хүчинтэй → ∫f(φ(x))φ′(x)dx = F(φ(x)) + C. «φ′(x)dx = dφ» — дифференциал дор оруулах. "
              "sin 3x dx = (1/3) sin 3x d(3x) → −cos 3x / 3. x e^(x²) dx = (1/2)e^(x²) d(x²) → e^(x²)/2. tg x dx = −d(cos x)/cos x → −ln|cos x|. Шалгах: уламжил."),
    'steps': [
        {'header': 'Орлуулга:  дифференциал дор оруулах'},
        pen('red', 'bold'), *I("f(φ(х)) · φ′(х) dх  =", 380, 280, 20), *I('f(u) du,     u = φ(х)', 820, 280, 20),
        pen('red'), {'box': [362, 225, 1260, 325]},
        pause(800),
        pen('black'), *I('sin 3х dх  =  (1/3) ∫ sin 3х d(3х)  =  -cos 3х / 3 + C', 400, 420, 19),
        *I('х · ', 400, 520, 19), *pw('e', 'х²', 400 + width('∫', 19) + 8 + width('х · ', 19), 520, 19, after='dх  =  (1/2) ∫ eᵘ du  =  (1/2)eᵘ + C,    u = х²'),
        *I('tg х dх  =  -∫ d(cos х)/cos х  =  -ln|cos х| + C', 400, 620, 19),
        pen('blue'), w("φ′(х) dх  =  dφ", 400, 720, 19, underline=True),
    ],
}

b7 = {
    'id': 7, 'title': 'Орлуулга II', 'minutes': 25, 'row': r"Хувьсагч солих: $\int x\sqrt{x-1}dx$, $\int\frac{\ln x}x dx$, $\int\frac{dx}{x^2+4}$",
    'full': 'Орлуулах арга: хувьсагч солих',
    'tex': r"$x=\psi(t)$: $\int f(x)dx=\int f(\psi(t))\psi'(t)dt$. $\int x\sqrt{x-1}\,dx$, $t=\sqrt{x-1}$, $x=t^2+1$, $dx=2t\,dt$: $\int(t^2+1)t\cdot2t\,dt=\frac25t^5+\frac23t^3+C$. "
           r"$\int\frac{\ln x}x dx=\frac{\ln^2x}2+C$; $\int\frac{dx}{x^2+4}=\frac12\operatorname{arctg}\frac x2+C$.",
    'notes': ("Хувьсагч солих: x = ψ(t) гэж тавьж dx = ψ′(t)dt; эцэст нь t-г x-ээр буцааж илэрхийлнэ. Язгуурыг арилгах: t = √(x − 1) → x = t² + 1, dx = 2t dt → "
              "∫(t² + 1) t · 2t dt = 2t⁵/5 + 2t³/3 + C, t = √(x − 1). ln x / x: u = ln x, du = dx/x → u²/2. 1/(x² + 4): x = 2u → (1/2)arctg(x/2). Ерөнхий: ∫dx/(x² + a²) = (1/a)arctg(x/a)."),
    'steps': [
        {'header': 'Орлуулга:  хувьсагч солих'},
        pen('black'), *I('х √(х - 1) dх', 380, 270, 19),
        ls(["t = √(х - 1),    х = t² + 1,    dх = 2t dt"], 700, 270, 18, 50),
        *I('(t² + 1) · t · 2t dt  =  2t⁵/5 + 2t³/3 + C', 420, 370, 19, pre='=  '),
        pause(800),
        *I('(ln х / х) dх  =  ∫ u du  =  ln²х / 2 + C,      u = ln х', 380, 500, 19),
        *I('dх/(х² + 4)  =  (1/2) arctg(х/2) + C', 380, 610, 19),
        pen('blue'), *I('dх/(х² + a²)  =  (1/a) arctg(х/a) + C', 400, 720, 18),
    ],
}

b8 = {
    'id': 8, 'title': 'Хэсэгчлэх', 'minutes': 25, 'row': r"$\int u\,dv=uv-\int v\,du$; $xe^x$, $\ln x$, $x\cos x$",
    'full': 'Хэсэгчлэн интегралчлах',
    'tex': r"$(uv)'=u'v+uv'\Rightarrow$ \fbox{$\int u\,dv=uv-\int v\,du$}. $\int xe^xdx$: $u=x$, $dv=e^xdx$ $\Rightarrow xe^x-e^x+C$. $\int\ln x\,dx=x\ln x-x+C$. "
           r"$\int x\cos x\,dx=x\sin x+\cos x+C$. $u$ — уламжлахад хялбардах ($x^n$, $\ln x$, $\operatorname{arctg}x$).",
    'notes': ("Үржвэрийн уламжлалаас: d(uv) = v du + u dv → ∫u dv = uv − ∫v du. u-г уламжлахад хялбардах хүчин зүйлээр сонго: олон гишүүнт (eˣ, sin, cos-той), харин ln x, arctg x-тэй бол "
              "u = ln x / arctg x. x eˣ: u = x, dv = eˣdx → x eˣ − ∫eˣ dx = eˣ(x − 1). ln x: u = ln x, dv = dx → x ln x − ∫x · (1/x)dx = x ln x − x. x cos x: u = x → x sin x + cos x."),
    'steps': [
        {'header': 'Хэсэгчлэн интегралчлах'},
        pen('red', 'bold'), *I('u dv  =  uv  -  ∫ v du', 380, 285, 22),
        pen('red'), {'box': [362, 230, 840, 330]},
        pen('gray'), w('← (uv)′ = u′v + uv′', 900, 285, 17),
        pause(800),
        pen('black'), *I('х eˣ dх:     u = х,  dv = eˣdх     ⇒     х eˣ - ∫ eˣ dх  =  eˣ(х - 1) + C', 400, 420, 18),
        *I('ln х dх:     u = ln х,  dv = dх     ⇒     х ln х - х + C', 400, 520, 18),
        *I('х cos х dх  =  х sin х + cos х + C', 400, 620, 18),
        pen('blue'), w('u  —  уламжлахад хялбардах:   хⁿ,  ln х,  arctg х', 400, 720, 18, underline=True),
    ],
}

b9 = {
    'id': 9, 'title': 'Давталт, цикл', 'minutes': 25, 'row': r"$\int x^2e^x$ (2 удаа); $\int e^x\sin x$ (цикл); $\int\operatorname{arctg}x$",
    'full': 'Хэсэгчлэх: давтах ба цикл',
    'tex': r"$\int x^2e^xdx=x^2e^x-2\int xe^xdx=e^x(x^2-2x+2)+C$. Цикл: $I=\int e^x\sin x\,dx=e^x\sin x-\int e^x\cos x\,dx=e^x\sin x-e^x\cos x-I$ $\Rightarrow I=\frac{e^x(\sin x-\cos x)}2+C$. "
           r"$\int\operatorname{arctg}x\,dx=x\operatorname{arctg}x-\frac12\ln(1+x^2)+C$.",
    'notes': ("xⁿ eˣ — n удаа хэсэгчил: x²eˣ → x²eˣ − 2∫x eˣ = eˣ(x² − 2x + 2). Цикл: I = ∫eˣ sin x dx. Хоёр удаа хэсэгчлэхэд I дахин гарна: I = eˣ sin x − eˣ cos x − I → "
              "2I = eˣ(sin x − cos x). u-г хоёр удаа ижил төрлөөр (eˣ эсвэл тригонометр) сонгох нь чухал. arctg x: u = arctg x, dv = dx → x arctg x − ∫x/(1 + x²)dx = x arctg x − ½ ln(1 + x²)."),
    'steps': [
        {'header': 'Хэсэгчлэх: давтах ба цикл'},
        pen('black'), *I('х² eˣ dх  =  х² eˣ - 2 ∫ х eˣ dх  =  eˣ(х² - 2х + 2) + C', 380, 280, 19),
        pause(700),
        pen('green', 'bold'), w('Цикл:', 380, 390, 18),
        pen('black'), *I('eˣ sin х dх  =  eˣ sin х - ∫ eˣ cos х dх', 400, 450, 19, pre='I  =  '),
        w("=  eˣ sin х - eˣ cos х - I", 460, 530, 19),
        pen('red', 'bold'), w("I  =  eˣ(sin х - cos х)/2 + C", 400, 620, 20, boxed=True),
        pen('black'), *I('arctg х dх  =  х arctg х - (1/2) ln(1 + х²) + C', 400, 730, 18),
    ],
}

b10 = {
    'id': 10, 'title': 'Дүгнэлт', 'minutes': 20, 'row': 'Гол санаа, гэрийн даалгавар, шалгах тест',
    'full': 'Дүгнэлт ба гэрийн даалгавар',
    'tex': r"$F'=f$, $\int f=F+C$; хүснэгт; орлуулга (дифференциал дор оруулах, хувьсагч солих); хэсэгчлэх (давталт, цикл).",
    'notes': ("Гэрийн даалгаврын хариу (багшид): Г1: d(1 + sin x)/(1 + sin x) → ln(1 + sin x) + C. Г2: u = 1 − x² → −√(1 − x²) + C. Г3: u = ln x, dv = x²dx → x³ ln x / 3 − x³/9 + C. "
              "Г4*: цикл → eˣ(sin x + cos x)/2 + C. Шалгах тест: quiz #7223."),
    'steps': [
        {'header': 'Дүгнэлт ба гэрийн даалгавар'},
        pen('green', 'bold'), w('Гол санаа:', 360, 235, 18),
        pen('black'),
        ls(["1.   F′ = f;     ∫ f dх = F + C;     хүснэгт", "2.   орлуулга:   φ′dх = dφ;    х = ψ(t)",
            "3.   хэсэгчлэх:   ∫ u dv = uv - ∫ v du"], 380, 290, 17, 46),
        pause(1200),
        pen('orange', 'bold'), w('Гэрийн даалгавар:', 360, 480, 20),
        pen('black'),
        *I('cos х / (1 + sin х) dх', 380, 545, 17, pre='Г1.    '),
        *I('х / √(1 - х²) dх', 380, 610, 17, pre='Г2.    '),
        *I('х² ln х dх', 380, 675, 17, pre='Г3.    '),
        *I('eˣ cos х dх', 380, 740, 17, pre='Г4*.  '),
    ],
}

build(WEEK, TITLE, [
    {'id': 1, 'title': '1-р хэсэг · Эх функц ба интегралын хүснэгт', 'boards': [1, 2, 3, 4, 5]},
    {'id': 2, 'title': '2-р хэсэг · Орлуулах ба хэсэгчлэх арга', 'boards': [6, 7, 8, 9, 10]},
], [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10],
    homework_tex=r"\textbf{Г1.} $\int\frac{\cos x}{1+\sin x}dx$. \ \textbf{Г2.} $\int\frac{x}{\sqrt{1-x^2}}dx$. \ \textbf{Г3.} $\int x^2\ln x\,dx$. \ \textbf{Г4*.} $\int e^x\cos x\,dx$.",
    answers_tex=r"Г1 — $\ln(1+\sin x)+C$. \ Г2 — $-\sqrt{1-x^2}+C$. \ Г3 — $\frac{x^3\ln x}3-\frac{x^3}9+C$. \ Г4 — $\frac{e^x(\sin x+\cos x)}2+C$.")
