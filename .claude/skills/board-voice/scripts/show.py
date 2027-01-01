#!/usr/bin/env python3
"""Өгүүлбэр бүрийн эхлэх цаг + алхмын дугаар (cue бичихэд). «??» — цаг эргэлзээтэй."""
from common import *
p, ids = args()
for b in boards(p, ids):
    g = gaps(p, b['id']); print(f"\n@@ #{b['id']} {b['title']} {g['duration']}s")
    for r in align(b['audioText'], g):
        x, e = r['end'] - r['start'], r['expect']
        print(f"{r['start']:.2f} {r['text']}" + (' ??' if not .65 < x / e < 1.5 and abs(x - e) > .35 else ''), end=' / ')
    print('\nзавсар:', ' '.join(f"{x['end']}({x['len']})" for x in g['gaps'])); print(' ¦ '.join(steps(b)))
