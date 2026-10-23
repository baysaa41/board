"""Математик анализ 1B (MATH101B, program 64) курсын нийтлэг функцууд (gen_ma1b_weekNN.py).

lessonlib-ийн функцуудаас гадна:
- `lim`, `integ`, `sigma` — доод/дээд индекстэй томьёо (өргөнийг фонтоор хэмжинэ);
- `curve` — функцийн график, `fig_axes` — тэнхлэг;
- `build(week, parts, boards, ...)` — JSON ба lesson_plan.tex-ийг хамт бичнэ.
  Самбар бүрт `tex` (PDF-ийн самбарын агуулга, LaTeX) ба хүсвэл `talk` (LaTeX) түлхүүр нэмнэ; JSON-д орохгүй.
"""
import datetime
import json
import subprocess
from pathlib import Path

from lessonlib import *  # noqa: F401,F403
from lessonlib import save, w, line, axes

COURSE = 'math-analysis-1b'
LABEL = 'Математик анализ 1B'
PROGRAM = 64
START = datetime.date(2026, 10, 5)  # 1-р долоо хоногийн огноо
ROOT = Path(__file__).resolve().parent.parent.parent
TOPICS = json.loads((Path(__file__).with_name('ma1b_topics.json')).read_text(encoding='utf-8'))
FULL_TITLE = 'Математик анализ 1B (MATH101B)'
GEN_PREFIX = 'gen_ma1b_'
HOURS_TEX = '4 цаг (2 хэсэг × 2 цаг)'
SOURCE_TEX = 'МУИС ХШУИС — MATH101B «Математик анализ 1B» лекцийн хөтөлбөр (curriculum program 64'
SOURCES = {'MATH101B': 'МУИС ХШУИС — MATH101B Математик анализ 1B лекцийн материал (curriculum program 64)'}


def configure(course, label, program, start, topics_file, full_title, gen_prefix, hours_tex, source_tex, sources):
    """Өөр курсэд ашиглах (ж: gen_g6_weekNN.py): курсын тогтмолуудыг солино. build(), wdate() эдгээрийг хэрэглэнэ."""
    global COURSE, LABEL, PROGRAM, START, TOPICS, FULL_TITLE, GEN_PREFIX, HOURS_TEX, SOURCE_TEX, SOURCES
    COURSE, LABEL, PROGRAM, START = course, label, program, start
    TOPICS = json.loads((Path(__file__).with_name(topics_file)).read_text(encoding='utf-8'))
    FULL_TITLE, GEN_PREFIX, HOURS_TEX, SOURCE_TEX, SOURCES = full_title, gen_prefix, hours_tex, source_tex, sources

_W = json.loads(subprocess.run(
    ['node', '--input-type=module', '-e',
     "import {GLYPHS} from './src/engine/font.js';"
     "console.log(JSON.stringify(Object.fromEntries(Object.entries(GLYPHS).map(([k,v])=>[k,v[0]]))))"],
    cwd=ROOT / 'board', capture_output=True, text=True, check=True).stdout)


def width(text, s):
    """plan.js-ийн write()-тэй ижил: тэмдэгт бүр (өргөн + 0.2)·s."""
    return sum(_W.get(ch, 0.6) + 0.2 for ch in text) * s


def wdate(week):
    return (START + datetime.timedelta(days=7 * (week - 1))).strftime('%Y.%m.%d')


def lim(sub, rest, x, y, s=19, pre=''):
    """[pre] lim_{sub} rest — sub-ийг «lim»-ийн доор жижгээр бичнэ. Төгсгөлийн x-ийг .end-д хадгалахгүй — width()-ээр тооцно."""
    x0 = x + width(pre, s) if pre else x
    wl = width('lim', s)
    ss = round(s * 0.65)
    out = [w(pre, x, y, s)] if pre else []
    out += [w('lim', x0, y, s), w(sub, x0 + wl / 2 - width(sub, ss) / 2, y + 1.1 * s, ss)]
    if rest:
        out.append(w(rest, x0 + wl + 0.3 * s, y, s))
    return out


def lim_end(rest, x, s=19, pre=''):
    """lim(...)-ийн баруун захын x (хүрээ татахад)."""
    return x + width(pre, s) + width('lim', s) + 0.3 * s + width(rest, s)


def integ_end(lo, hi, rest, x, s=19, pre=''):
    """integ(...)-ийн баруун захын x."""
    ss = round(s * 0.6)
    x0 = x + width(pre, s)
    lim_end = max(x0 + 0.78 * s + width(hi, ss) if hi else 0, x0 + 0.42 * s + width(lo, ss) if lo else 0)
    return max(x0 + 0.87 * s, lim_end + 0.3 * s) + width(rest, s)


def integ(lo, hi, rest, x, y, s=19, pre=''):
    """[pre] ∫_lo^hi rest."""
    x0 = x + width(pre, s) if pre else x
    ss = round(s * 0.6)
    out = [w(pre, x, y, s)] if pre else []
    out.append(w('∫', x0, y, s))
    xs = x0 + 0.62 * s
    if hi:
        out.append(w(hi, x0 + 0.78 * s, y - 2.0 * s, ss))
    if lo:
        out.append(w(lo, x0 + 0.42 * s, y + 1.0 * s, ss))
    lim_end = max(x0 + 0.78 * s + width(hi, ss) if hi else 0, x0 + 0.42 * s + width(lo, ss) if lo else 0)
    out.append(w(rest, max(xs + 0.25 * s, lim_end + 0.3 * s), y, s))
    return out


def sigma(lo, hi, rest, x, y, s=19, pre=''):
    """[pre] ∑_{lo}^{hi} rest — индексүүдийг ∑-ийн доор/дээр."""
    x0 = x + width(pre, s) if pre else x
    ss = round(s * 0.6)
    ws = width('∑', s)
    out = [w(pre, x, y, s)] if pre else []
    out.append(w('∑', x0, y, s))
    if hi:
        out.append(w(hi, x0 + ws / 2 - width(hi, ss) / 2, y - 1.75 * s, ss))
    if lo:
        out.append(w(lo, x0 + ws / 2 - width(lo, ss) / 2, y + 1.0 * s, ss))
    out.append(w(rest, x0 + ws + 0.2 * s, y, s))
    return out


def curve(f, a, b, ox, oy, ux, uy=None, n=48, ymin=None, ymax=None):
    """у = f(х) графикийн хэсэг [a, b] (х нэгжээр). ymin/ymax-аас гарсан цэгийг тасална → line алхмын жагсаалт."""
    uy = ux if uy is None else uy
    segs, cur = [], []
    for i in range(n + 1):
        xv = a + (b - a) * i / n
        try:
            yv = f(xv)
        except (ZeroDivisionError, ValueError, OverflowError):
            yv = None
        ok = yv is not None and (ymin is None or yv >= ymin) and (ymax is None or yv <= ymax)
        if ok:
            cur.append((ox + ux * xv, oy - uy * yv))
        elif cur:
            segs.append(cur)
            cur = []
    if cur:
        segs.append(cur)
    return [line(*sg) for sg in segs if len(sg) > 1]


def fig_axes(ox, oy, left, right, up, down, xl='х', yl='у'):
    out = axes(ox, oy, left, right, up, down, labels=False)
    out += [w(xl, ox + right - 6, oy + 28, 15), w(yl, ox + 12, oy - up + 12, 15)]
    return out


# ── JSON + TeX ────────────────────────────────────────────────────────────

def _tex_lesson(week, title, parts, boards, homework_tex, answers_tex):
    t = TOPICS[str(week)]
    rows, body = [], []
    by_id = {b['id']: b for b in boards}
    for p in parts:
        rows.append(r'\midrule' if rows else '')
        rows.append(r'\multicolumn{4}{@{}l}{\sffamily\bfseries\color{mmblue} ' + p['title'].replace(' · ', ' (2 цаг): ') + r'}\\')
        body.append(r'\newpage' + '\n' + r'\section*{' + p['title'].replace(' · ', ': ') + '}\n')
        for i in p['boards']:
            b = by_id[i]
            rows.append(f"{i} & {b['title']} & {b.get('row', '')} & {b['minutes']} мин\\\\")
            body.append(f"\\begin{{board}}{{{i} — {b.get('full', b['title'])}}}{{{b['minutes']}}}\n{b['tex']}\n\\end{{board}}")
            if b.get('talk'):
                body.append(f"\\begin{{talk}}\n{b['talk']}\n\\end{{talk}}")
            body.append('')
    # DB-ийн зорилтод $...$-ээс гадуурх '^' (ж: e^sin x) LaTeX-д алдаа өгнө
    def _esc(o):
        parts = o.split('$')
        return '$'.join(p if i % 2 else p.replace('^', r'\^{}').replace('_', r'\_') for i, p in enumerate(parts))
    quiz_line = rf"\textbf{{Шалгах тест:}} quiz \#{t['quiz']}." if t.get('quiz') else ''
    objectives = '\n'.join(r'  \item ' + _esc(o) for o in t['objectives'])
    return rf"""% {FULL_TITLE} — {week}-р долоо хоног ({GEN_PREFIX}week{week:02d}.py-ээр үүсгэсэн, гараар засахгүй)
% Хөрвүүлэх: xelatex lesson_plan.tex
\newcommand{{\weeklabel}}{{{week}-р долоо хоног}}
\input{{../preamble}}
\begin{{document}}
\sloppy

\begin{{center}}
  {{\sffamily\Large\bfseries {FULL_TITLE}}}\\[4pt]
  {{\sffamily\large {week}-р долоо хоног — \textcolor{{mmblue}}{{{title}}}}}\\[6pt]
  {{\small Огноо: {wdate(week)} \quad·\quad Нийт хугацаа: {HOURS_TEX}\quad·\quad Хэлбэр: самбарын видео хичээл}}
\end{{center}}

\section*{{Хичээлийн зорилт}}
Энэ долоо хоногийн төгсгөлд оюутан:
\begin{{enumerate}}[label=\arabic*.]
{objectives}
\end{{enumerate}}

\section*{{Эх сурвалж}}
\begin{{itemize}}
  \item {SOURCE_TEX}, {week}-р долоо хоног: {t['topic']}).
\end{{itemize}}
\boardfiles{{{week:02d}}}

\section*{{Хичээлийн бүтэц}}
\begin{{center}}
\begin{{tabularx}}{{\linewidth}}{{@{{}}c l X r@{{}}}}
\toprule
\textbf{{Самбар}} & \textbf{{Хэсэг}} & \textbf{{Агуулга}} & \textbf{{Хугацаа}}\\
{chr(10).join(r for r in rows if r)}
\bottomrule
\end{{tabularx}}
\end{{center}}

{chr(10).join(body)}
\section*{{Гэрийн даалгавар}}
{homework_tex}

{quiz_line}

\section*{{Гэрийн даалгаврын хариу (багшид)}}
{answers_tex}

\end{{document}}
"""


def build(week, title, parts, boards, homework_tex, answers_tex):
    t = TOPICS[str(week)]
    clean = [{k: v for k, v in b.items() if k not in ('tex', 'talk', 'row', 'full')} for b in boards]
    lesson = {'title': f'{LABEL} · {week}-р долоо хоног · {title}', 'program': PROGRAM, 'week': week,
              'date': wdate(week), 'parts': parts, 'boards': clean, **({'check_quiz': t['quiz']} if t.get('quiz') else {}),
              'sources': SOURCES}
    save(week, lesson, course=COURSE, label=LABEL)
    tex = ROOT / f'lessons/{COURSE}/week{week:02d}/lesson_plan.tex'
    tex.parent.mkdir(parents=True, exist_ok=True)
    tex.write_text(_tex_lesson(week, title, parts, boards, homework_tex, answers_tex), encoding='utf-8')
    print('wrote', tex)


def ma_opening(week, title, date, color='blue'):
    """1-р самбарын эхлэл; урт гарчгийг огноотой давхцахгүйгээр жижигрүүлнэ."""
    text = f'{week}-р долоо хоног:  {title}'
    s = min(26, int(1110 / width(text, 1)))
    return [pen('black'), w(date, 1500, 135, 18), pause(500),
            pen(color, 'bold'), w(text, 360, 140, s, underline=True), pause(900)]


def pw(base, exp, x, y, s=19, after=''):
    """base^exp: зэргийг жижгээр өргөж бичнэ (фонтод дээд индекс үсэггүй үед, ж: (1 + х)^(1/х))."""
    ss = round(s * 0.62)
    xe = x + width(base, s)
    out = [w(base, x, y, s), w(exp, xe, y - 0.95 * s, ss)]
    if after:
        out.append(w(after, xe + width(exp, ss) + 0.2 * s, y, s))
    return out


def ev(expr, lo, hi, x, y, s=19, after='', pre=''):
    """[pre] expr |_lo^hi [after] — орлуулалтын босоо зураас, хязгаарыг дээр/доор нь жижгээр."""
    ss = round(s * 0.6)
    out = [w(pre, x, y, s)] if pre else []
    xe = x + width(pre, s) + width(expr, s)
    out.append(w(expr, x + width(pre, s), y, s))
    xb = xe + 0.15 * s
    out += [line((xb, y - 1.55 * s), (xb, y + 0.45 * s)), w(hi, xb + 0.2 * s, y - 1.2 * s, ss), w(lo, xb + 0.2 * s, y + 0.55 * s, ss)]
    if after:
        out.append(w(after, xb + 0.2 * s + max(width(hi, ss), width(lo, ss)) + 0.6 * s, y, s))
    return out
