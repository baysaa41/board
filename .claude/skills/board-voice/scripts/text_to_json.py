#!/usr/bin/env python3
"""Ноорог текстийг хичээлийн JSON-ий audioText-д хийнэ. Дуутай самбарыг зөвхөн дугаарыг нь зааж өгсөн үед солино."""
from common import *
p, ids = args(); f, D = drafts(p); j = lesson(p); c = n = 0
for b in j['boards']:
    if (ids and b['id'] not in ids) or (b.get('audio') and not ids): continue
    if not D.get(b['id']): sys.exit(f"ноорогт алга: {b['id']}")
    b['audioText'] = D[b['id']]; c += 2 * len(D[b['id']]); n += 1
save(p, j); print(f'{f}: {n} самбар, {c} кредит')
