"""Аймаг, дүүргийн олимпиадын (ММО II даваа I шат) бодлогын анализ — gen_district_*.py-ийн нийтлэг функцууд.

Хичээл бүр = нэг жилийн нэг ангилал: week01 = 2024–2025 C, week02 = D, week03 = E, week04 = F.
Эх сурвалж: ММО-61 цуврал (бодлого + албан ёсны бодолт), mmo.mn/olympiads/problems/?year=61.
"""
from lessonlib import *
from ma1b import width

COURSE = 'olympiad-district'
LABEL = 'Аймаг, дүүргийн олимпиад'
SOURCE_61 = {
    'ММО': 'Монголын Математикийн 61-р олимпиад, II давааны I шат (2024.12.14) — бодлого ба албан ёсны бодолт '
           '(https://www.mmo.mn/olympiads/problems/?year=61, цуврал MMO2025.pdf)',
}
X0, XMAX = 380, 1800   # контентын зүүн ба баруун хязгаар


def wrap(text, size, maxw):
    """Үгээр нь мөр болгон хуваана (plan.js-ийн бодит өргөнөөр)."""
    out, cur = [], ''
    for word in text.split(' '):
        cand = f'{cur} {word}' if cur else word
        if cur and width(cand, size) > maxw:
            out.append(cur)
            cur = word
        else:
            cur = cand
    if cur:
        out.append(cur)
    return out


def para(text, x, y, size=18, lh=None, maxw=None):
    """Урт өгүүлбэрийг мөр болгоод бичнэ. Буцаах: (алхам, дараагийн мөрийн y)."""
    lh = lh or round(size * 2.4)
    rows = wrap(text, size, maxw or XMAX - x)
    return ls(rows, x, y, size, lh), y + lh * len(rows)


def c(text, cx, y, size, **kw):
    """Төв нь cx, суурь шугам нь y."""
    return w(text, cx - width(text, size) / 2, y, size, **kw)


def statement(label_text, text, x=X0, y=240, size=18, lh=None, maxw=None, author=None):
    """Ногоон «Бодлого C1.» шошго + өгүүлбэр. Буцаах: (алхмууд, дараагийн y)."""
    st, y2 = para(text, x, y + 50, size, lh, maxw)
    steps = [pen('green', 'bold'), w(label_text, x - 20, y, 19), pen('black'), st]
    if author:
        steps += [pen('gray'), w(f'(Дэвшүүлсэн: {author})', (maxw and x + maxw or XMAX) - width(f'(Дэвшүүлсэн: {author})', 14),
                                 y2 - 12, 14), pen('black')]
        y2 += 20
    return steps, y2


def answer(text, x, y, size=22):
    return [pen('red', 'bold'), w(text, x, y, size, boxed=True), pen('black')]


def intro(cat, grades, problems, n_score=7, olymp='ММО-61', date='2024.12.14'):
    """1-р самбар: олимпиадын тухай + бодлогуудын сэдэв, оноо."""
    steps = [pen('black'), w(date, 1560, 135, 18), pause(500),
             pen('blue', 'bold'), w(f'{olymp} · Аймаг, дүүргийн олимпиад · {cat} ангилал', 360, 140, 26, underline=True),
             pause(700),
             pen('black'), ls([f'II даваа, I шат  ·  {grades}  ·  {len(problems)} бодлого × {n_score} оноо  ·  уламжлалт (бичгээр)'],
                              380, 250, 18),
             pause(600), pen('orange', 'bold'), w('Бодлогууд:', 380, 340, 21), pen('black')]
    y = 410
    for i, (topic, gist) in enumerate(problems, 1):
        steps += [pen('green', 'bold'), w(f'{cat}{i}.', 400, y, 19), pen('blue'), w(topic, 480, y, 18),
                  pen('black'), w(gist, 800, y, 17)]
        y += 58
    return steps


def lesson(week, cat, grades, topic, parts, boards, year='2024–2025', olymp='ММО-61', sources=None):
    return {'title': f'{LABEL} · {cat} · {year} ({olymp}) · {grades} · {topic}', 'week': week,
            'date': datetime.date.today().strftime('%Y.%m.%d'), 'parts': parts, 'boards': boards,
            'sources': sources or SOURCE_61}


def source(n, date, pdf):
    """ММО-n цувралын эх сурвалж."""
    return {'ММО': f'Монголын Математикийн {n}-р олимпиад, II давааны I шат ({date}) — бодлого ба албан ёсны бодолт '
                   f'(https://www.mmo.mn/olympiads/problems/?year={n}, цуврал {pdf})'}


def save_district(week, les):
    save(week, les, course=COURSE, label=LABEL)


# ── D3 = E4 (геометр) — хоёр ангилалд адил бодлого ─────────────────────────
D3_TEXT = ('BC, AD талууд нь тэнцүү урттай ABCD дөрвөн өнцөгт өгөгджээ. BC = CE = DE байх E цэгийг E ба A цэгүүд '
           'CD шулууны хоёр өөр талд оршихоор авав. Хэрэв ∠BAE + ∠CBE = 90° бол ∠ABE + ∠DAE = 90° гэж батал.')
_A, _B, _E = (1350, 300), (1180, 690), (1720, 650)
_O = (1442.8, 572.5)
_C, _D = (1457.2, 767.5), (1627.2, 377.5)


def d3_figure(with_o=False):
    out = [pen('black'), poly(_A, _B, _C, _D), pen('blue'), line(_B, _E, _C), line(_A, _E, _D),
           pen('black'), label('A', _A, 0, -24), label('B', _B, -22, 0), label('C', _C, 0, 22), label('D', _D, 20, -14),
           label('E', _E, 22, 0)]
    if with_o:
        out += [pen('red'), poly(_A, _B, _E), line(_B, _O, _E), line(_A, _O), {'dot': [_O[0], _O[1], 5]},
                label('O', _O, -22, -6)]
    return out


def d3_boards(start, code, minutes=(5, 20)):
    st, _ = statement(f'Бодлого {code}.', D3_TEXT, maxw=720, author='Т. Хулан')
    b_a = {
        'id': start, 'title': f'{code} · нөхцөл', 'minutes': minutes[0],
        'notes': ('Зураг: BC = CE = DE = AD — дөрвөн тэнцүү хэрчим. ∠BAE + ∠CBE = 90° нөхцөл нь «тойргийн төв» гэсэн дохио: '
                  'ABE гурвалжныг багтаасан тойргийн төв O бол ∠BOE = 2∠BAE ба OBE адил хажуут → ∠OBE = 90° − ∠BAE. '
                  'Тэгэхээр ∠CBE = ∠OBE!'),
        'steps': [{'header': f'Бодлого {code} · Тэнцүү хэрчмүүд'}, *st, *d3_figure(),
                  pause(700), pen('orange', 'bold'), w('Санаа:', 380, 560, 19),
                  pen('black'), ls(['ABE-г багтаасан тойргийн төв O:', '∠BOE = 2∠BAE  ⇒  ∠OBE = 90° - ∠BAE'], 400, 620, 18, 50)],
    }
    b_b = {
        'id': start + 1, 'title': f'{code} · бодолт', 'minutes': minutes[1],
        'notes': ('Албан бодолтыг товчилсон хэлбэр. α = ∠BAE (нөхцөлөөс α < 90°), O — ABE-ийн тойргийн төв, R — радиус. '
                  '1) ∠OBE = 90° − α = ∠CBE. CBE ба OBE хоёулаа BE суурьтай адил хажуут, суурийн өнцөг тэнцүү → тэнцүү '
                  'гурвалжин → BC = BO = R (C нь O эсвэл O-гийн BE-ийн тусгал). 2) AD = BC = R, DE = CE = R → D нь A, E-ээс R '
                  'зайтай → D = O эсвэл AOED ромбо. 3) D = O бол ∠DAE = ∠OAE шууд; ромбод AE диагональ өнцгийг хагасална → ∠DAE = ∠OAE. '
                  '∠AOE = 2∠ABE ба OAE адил хажуут тул ∠OAE = 90° − ∠ABE. Иймд ∠ABE + ∠DAE = 90°. Албан бодолт «C нь ABE дотор / гадна» гэж хоёр тохиолдол ялгадаг.'),
        'steps': [{'header': f'{code} · Бодолт'}, *d3_figure(with_o=True),
                  pen('black'), w('α = ∠BAE,   O — ABE-ийн тойргийн төв,   OA = OB = OE = R', 380, 250, 18),
                  pause(600),
                  pen('green', 'bold'), w('1.', 380, 330, 18),
                  pen('black'), ls(['∠BOE = 2α  ⇒  ∠OBE = 90° - α = ∠CBE', 'CBE, OBE: суурь BE, суурийн өнцөг тэнцүү',
                                    '⇒  тэнцүү гурвалжин  ⇒  BC = CE = R'], 420, 330, 18, 46),
                  pause(800),
                  pen('green', 'bold'), w('2.', 380, 500, 18),
                  pen('black'), ls(['AD = BC = R,   DE = CE = R', '⇒  D = O  эсвэл  AOED ромбо'], 420, 500, 18, 46),
                  pause(800),
                  pen('green', 'bold'), w('3.', 380, 620, 18),
                  pen('black'), w('∠DAE = ∠OAE = 90° - ∠ABE', 420, 620, 18),
                  *answer('∠ABE + ∠DAE = 90°', 420, 720, 22)],
    }
    return [b_a, b_b]


def hatch(x0, y0, x1, y1, gap=12):
    """Тэгш өнцөгтийг 45°-ын зураасаар «будна»."""
    out, d = [], gap
    while d < (x1 - x0) + (y1 - y0):
        a = (x0 + min(d, x1 - x0), y0 + max(0, d - (x1 - x0)))
        b = (x0 + max(0, d - (y1 - y0)), y0 + min(d, y1 - y0))
        out.append(line(a, b))
        d += gap
    return out


# ── E1 = F2: 4 × n хүснэгт, 2 × 2 бүрт яг нэг будагдсан нүд ───────────────
COLS = [('O', '....'), ('X₁', '#.#.'), ('X₂', '.#.#'), ('P', '...#'), ('Q', '.#..'), ('R', '..#.'), ('T', '#...')]


def column(x, y, pattern, cell=30, name=None):
    """Дээрээс доош 4 нүдтэй багана; '#' нүдийг будна."""
    out = [pen('black'), poly((x, y), (x + cell, y), (x + cell, y + 4 * cell), (x, y + 4 * cell))]
    for i in range(1, 4):
        out.append(line((x, y + i * cell), (x + cell, y + i * cell)))
    out.append(pen('red'))
    for i, ch in enumerate(pattern):
        if ch == '#':
            out += hatch(x, y + i * cell, x + cell, y + (i + 1) * cell, 8)
    if name:
        out += [pen('blue', 'bold'), c(name, x + cell / 2, y + 4 * cell + 30, 17)]
    return out


def pair_figure(x, y, left, right, title, color, cell=50):
    """Хөрш хоёр баганын 4 × 2 зураг: мөр бүрийн хажууд будсан нүдний тоо."""
    out = [pen('black'), poly((x, y), (x + 2 * cell, y), (x + 2 * cell, y + 4 * cell), (x, y + 4 * cell)),
           line((x + cell, y), (x + cell, y + 4 * cell))]
    out += [line((x, y + i * cell), (x + 2 * cell, y + i * cell)) for i in range(1, 4)]
    out.append(pen('red'))
    for j, pat in enumerate((left, right)):
        for i, ch in enumerate(pat):
            if ch == '#':
                out += hatch(x + j * cell, y + i * cell, x + (j + 1) * cell, y + (i + 1) * cell, 10)
    out.append(pen('blue', 'bold'))
    out += [w(str((left[i] + right[i]).count('#')), x + 2 * cell + 18, y + i * cell + 34, 18) for i in range(4)]
    return out + [pen(color, 'bold'), c(title, x + cell, y - 16, 17)]


def cols_lemma_board(bid, code, minutes=15):
    """Хөрш хоёр баганы дараалсан мөрийн будсан нүдний нийлбэр 1 → баганын 7 төрөл ба хөршлөл."""
    steps = [{'header': f'{code} · Хөрш хоёр багана'},
             pen('black'), ls(['Хөрш 2 багана:  дараалсан 2 мөр  =  2 × 2 хүснэгт',
                               '⇒   2 мөрийн будсан нүд нийлээд  1',
                               '⇒   1-ийн дараа  0,   0-ийн дараа  1',
                               '1, 0, 1, 0   эсвэл   0, 1, 0, 1'], 380, 260, 18, 45),
             *pair_figure(1230, 290, '#...', '..#.', 'болно', 'green'),
             *pair_figure(1480, 290, '#...', '...#', 'болохгүй', 'red'),
             pen('red', 'bold'), poly((1480, 340), (1580, 340), (1580, 440), (1480, 440)),
             w('0 + 0 = 0', 1640, 398, 18),
             pause(800),
             pen('green', 'bold'), w('Баганын төрөл (бусад нь хөршгүй):', 380, 462, 18)]
    for k, (nm, pat) in enumerate(COLS):
        steps += column(420 + k * 100, 495, pat, 30, nm)
    steps += [pause(800), pen('black'),
              ls(['O  ↔  X₁, X₂   (O-ийн хөрш зөвхөн X;  X-ийн хөрш зөвхөн O)',
                  'P  ↔  Q,     R  ↔  T   (ээлжилнэ)'], 420, 715, 18, 50)]
    return {
        'id': bid, 'title': f'{code} · багана', 'minutes': minutes,
        'notes': ('Хөрш хоёр баганыг 4 × 2 тууз гэж үзье. Дараалсан хоёр мөр нь 2 × 2 хүснэгт тул нийт яг нэг будсан нүдтэй → '
                  'дараалсан мөрийн будсан нүдний нийлбэр 1. Иймд 1, 0, 0, 1 болохгүй (2, 3-р мөр 0 + 0 = 0), зөвхөн 1, 0, 1, 0 эсвэл 0, 1, 0, 1: туузад сондгой (1, 3) мөр бүрт яг нэг, '
                  'тэгш мөрөнд будалтгүй, эсвэл эсрэгээр. Үүнээс баганын боломжит 7 төрөл (O хоосон, X₁ = 1 ба 3-р нүд, '
                  'X₂ = 2 ба 4-р нүд, P, Q, R, T — ганц нүдтэй) ба тэдний хөршлөл гарна. Жишээ: O-ийн хөрш нь хоёр мөрийг '
                  'дангаараа будах ёстой → X₁ эсвэл X₂. Албан бодолт ижил: баганыг a, …, h гэж тэмдэглэсэн.'),
        'steps': steps,
    }


# ── E6 = F6: Домино ба робот ────────────────────────────────────────────
E6_TEXT = ('2024 × 2024 хүснэгтийн нүднүүдийг 1 × 2 ба 2 × 1 хэмжээтэй доминогоор давхардалгүй хучжээ. Аль нэг нүдэнд '
           'робот тавив. Робот доминогийн нэг нүднээс нөгөө нүд рүү шилжих ба шилжсэн чиглэлдээ дараагийн домино байвал '
           'тэр домино руу орно, байхгүй бол зогсоно. Робот хэсэг хугацааны дараа анх эхэлсэн байрандаа ирж чадах уу?')
_DOMS = [((0, 0), (0, 1)), ((0, 2), (0, 3)), ((0, 4), (1, 4)), ((0, 5), (0, 6)), ((0, 7), (1, 7)), ((1, 0), (1, 1)),
         ((1, 2), (1, 3)), ((1, 5), (1, 6)), ((2, 0), (2, 1)), ((2, 2), (3, 2)), ((2, 3), (3, 3)), ((2, 4), (2, 5)),
         ((2, 6), (3, 6)), ((2, 7), (3, 7)), ((3, 0), (3, 1)), ((3, 4), (4, 4)), ((3, 5), (4, 5)), ((4, 0), (5, 0)),
         ((4, 1), (5, 1)), ((4, 2), (4, 3)), ((4, 6), (4, 7)), ((5, 2), (5, 3)), ((5, 4), (5, 5)), ((5, 6), (5, 7))]
_PATH = [(0, 7), (1, 7), (2, 7), (3, 7), (4, 7), (4, 6), (4, 5), (3, 5), (2, 5), (2, 4), (2, 3), (3, 3), (4, 3), (4, 2),
         (4, 1), (5, 1)]


def dominoes(x0, y0, cell, path=True):
    out = [pen('gray'), poly((x0, y0), (x0 + 8 * cell, y0), (x0 + 8 * cell, y0 + 6 * cell), (x0, y0 + 6 * cell)), pen('black')]
    for (i, j), (a, b) in _DOMS:
        out.append(poly((x0 + j * cell + 5, y0 + i * cell + 5), (x0 + (b + 1) * cell - 5, y0 + i * cell + 5),
                        (x0 + (b + 1) * cell - 5, y0 + (a + 1) * cell - 5), (x0 + j * cell + 5, y0 + (a + 1) * cell - 5)))
    if path:
        ctr = [(x0 + (j + .5) * cell, y0 + (i + .5) * cell) for i, j in _PATH]
        out += [pen('red', 'bold'), {'dot': [ctr[0][0], ctr[0][1], 7]}, line(*ctr),
                {'arrow': [ctr[-1][0], ctr[-1][1], ctr[-1][0], ctr[-1][1] + cell * .9]}]
    return out


def e6_boards(start, code, minutes=(10, 25)):
    st, _ = statement(f'Бодлого {code}.', E6_TEXT, size=17, author='Х. Нурсолтан')
    b_a = {
        'id': start, 'title': f'{code} · нөхцөл', 'minutes': minutes[0],
        'notes': ('Жишээ хучилт дээр роботын зам (улаан): доминогийн дотор нэг алхам, дараа нь мөн чиглэлдээ дараагийн домино '
                  'руу нэг алхам — ээлжилнэ. Эргэлт зөвхөн доминогийн дотор хийгдэнэ, буцаж эргэхгүй. Тиймээс шулуун хэсэг '
                  'бүр «дотор» алхмаар эхэлж «гадна» алхмаар төгсөнө → тэгш тооны алхам → сондгой тооны нүд (5, 3, 3, …). '
                  'Хариу: чадахгүй.'),
        'steps': [{'header': f'Бодлого {code} · Домино ба робот'}, *st, *dominoes(1260, 470, 56),
                  pause(800), pen('orange', 'bold'), w('Ажиглалт:', 380, 530, 19),
                  pen('black'), ls(['алхам:  дотор, гадна, дотор, гадна, …', 'эргэлт  —  зөвхөн доминогийн дотор',
                                    'шулуун хэсэг бүр  —  сондгой тооны нүд'], 400, 600, 18, 52)],
    }
    b_b = {
        'id': start + 1, 'title': f'{code} · бодолт', 'minutes': minutes[1],
        'notes': ('Эсрэгээс нь робот буцаж ирсэн гэе. Зам тодорхойлогдсон ба буцааж болох тул анхны давталт нь эхлэлийн нүд → '
                  'энгийн цикл. 1) Шулуун хэсэг бүр тэгш алхамтай → булангийн нүднүүдийн (мөр, багана) тэгш сондгой ижил; '
                  'шилжүүлбэл бүгд тэгш координаттай. 2) Нүдний төвүүдээр олон өнцөгт: талбай S нь 4-ийн давталт (оройнууд '
                  'тэгш координаттай), хүрээн дээрх цэг B = алхмын тоо: хэвтээ ба босоо хэсгүүд тус бүр «урагш = буцаж» тул '
                  'B/2 тэгш. Пикийн томьёо S = I + B/2 − 1 → дүрс дэх нүд I + B = S + B/2 + 1 — сондгой. 3) Гэтэл замд '
                  'орсон домино бүтнээрээ замд, бусад домино бүтнээрээ дотор эсвэл гадна → дүрс доминонуудаас тогтоно → тэгш. '
                  'Зөрчил. Албан бодолт сондгой талтай циклийг тэгш өнцөгт хүртэл «засаж» талбайн тэгш сондгойг хадгална.'),
        'steps': [{'header': f'{code} · Бодолт:  чадахгүй'},
                  pen('black'), w('Эсрэгээс нь: зам цикл үүсгэнэ гэе.', 380, 250, 18),
                  pause(600),
                  pen('green', 'bold'), w('1.', 380, 320, 18),
                  pen('black'), ls(['Тал бүр тэгш алхам  ⇒  оройнууд тэгш координаттай (шилжүүлбэл)'], 420, 320, 18),
                  pause(700),
                  pen('green', 'bold'), w('2.', 380, 400, 18),
                  pen('black'), ls(['Пик:   S = I + B/2 - 1,     S — 4-ийн давталт,     B/2 — тэгш',
                                    'дүрс дэх нүд  =  I + B  =  S + B/2 + 1  —  сондгой'], 420, 400, 18, 50),
                  pause(700),
                  pen('green', 'bold'), w('3.', 380, 540, 18),
                  pen('black'), ls(['Замын домино бүтнээрээ замд, бусад нь бүтнээрээ дотор/гадна',
                                    '⇒  дүрс доминонуудаас тогтоно  ⇒  нүдний тоо тэгш'], 420, 540, 18, 50),
                  *answer('Зөрчил  ⇒  чадахгүй', 420, 710, 22)],
    }
    return [b_a, b_b]


# ── ММО-58: ковидын үеийн онлайн/хагас онлайн зохион байгуулалт (mmo.mn мэдээ, 2022.02) ──
_C58_MIN = {'D': 150, 'E': 180, 'F': 210}


def covid58(cat, x=1345, y=330, maxw=455):
    """Танилцуулгын самбарын баруун талд ММО-58-ийн онцлог хэлбэрийг бичнэ."""
    items = ['Аймаг бүрд биш, 4 бүс ба УБ-ын дүүргүүдэд: «Бүс, дүүргийн олимпиад».',
             '2022.02.19, 10:00-д орон даяар нэг зэрэг.']
    if cat == 'C':
        items += ['Бага ангилал: нөхөх тест, гэрээсээ онлайнаар (mmo.mn), 60 минут, камерын хяналтгүй.']
    else:
        extra = ' (тэр жил Дунд 1 = 6–8-р анги)' if cat == 'D' else ''
        items += [f'4 бодлого, {_C58_MIN[cat]} минут{extra}.',
                  'Шалгалтын төв эсвэл гэрээсээ Zoom-ын камерын хяналттай.',
                  'Бодолтоо имэйлээр илгээж, mmo.mn-д хуулсан; засалт онлайн.']
    steps = [pause(500), pen('red', 'bold'), w('Ковидын үе (2022)', x, y, 19), pen('black')]
    yy = y + 52
    for it in items:
        lines = wrap('– ' + it, 16, maxw)
        steps.append(ls(lines, x, yy, 16, 36))
        yy += 36 * len(lines) + 8
    return steps


COVID58_NOTE = (' Ковидын улмаас ММО-58-ийн энэ шат «Бүс, дүүргийн олимпиад» нэрээр (4 бүс + УБ-ын дүүргүүд), хагас цахим '
                'хэлбэрээр явагдсан: Бага ангилал гэрээсээ онлайн тест; Дунд, Ахлах ангилал шалгалтын төвд эсвэл гэрээсээ '
                'Zoom-ын камерын хяналттай, бодолтоо имэйлээр илгээж mmo.mn-д хуулсан, засалт онлайн. Эх сурвалж: mmo.mn мэдээ, 2022.02.17–21.')
