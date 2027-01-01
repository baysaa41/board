#!/usr/bin/env python3
"""Самбар бүрийн унших текст, бичээс, багшийн тайлбарыг хамтад нь хэвлэнэ (нягтлахад)."""
from common import *
p, ids = args(); f, D = drafts(p); tot = 0
print('ноорог:', f)
for b in boards(p, ids):
    t = (b.get('audioText') if b.get('audio') else D.get(b['id'])) or b.get('audioText') or ''; tot += len(t)
    print(f"\n@@ {b['id']} {b['title']} · {len(t)} тэмдэгт{' · УРТ' if len(t) > 750 else ''}{' · ДУУТАЙ' if b.get('audio') else ''}\n{t}\n-- тайлбар: {b.get('notes', '')}")
    print('-- самбар:', ' ¦ '.join(x for s in b['steps'] for k in ('header', 'write', 'lines') if k in s for x in (s[k] if k == 'lines' else [s[k]])))
print(f'\nнийт {tot} тэмдэгт ≈ {2 * tot} кредит')
