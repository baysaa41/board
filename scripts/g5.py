"""5-р ангийн математик (program 23) курсын тохиргоо."""
import primary as _p
from primary import *  # noqa: F401,F403
from primary import setup

setup(5)


# Том хэмжээгээр бичихэд мөр давхцах, доод захаас гарахаас сэргийлсэн хязгаарууд
def table(x, y, cells, cw_=200, ch=100, s=46, *a, **k):
    return _p.table(x, y, cells, cw_, ch, min(s, int(ch * .46)), *a, **k)


def qs(rows, x, y, s=48, dy=110, *a, **k):
    return _p.qs(rows, x, y, min(s, int(dy * .5)), dy, *a, **k)


def eqs(rows, x, y, dx, dy, cols=2, s=48, *a, **k):
    return _p.eqs(rows, x, y, dx, dy, cols, min(s, int(dy * .5)), *a, **k)


def ask(q, y=780, x=700, s=42):
    return _p.ask(q, min(y, 836 - round(s * .5)), x, s)


def fxs(rows, x=440, y=330, dx=600, dy=170, cols=2, s=46, c='black'):
    n = -(-len(rows) // cols)
    if n > 1 and y + (n - 1) * dy > 700:   # доор нь асуулт багтах зай үлдээнэ
        y = min(y, 555)
        dy = (700 - y) // (n - 1)
    return _p.fxs(rows, x, y, dx, dy, cols, s, c)
