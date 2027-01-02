#!/usr/bin/env python3
"""splice.py-ийн гаргасан mp3-ыг самбарт тавина: хуучныг oldmp3-д хадгалж, manifest-ийн hash-ийг одоогийн audioText-ээр шинэчилнэ
(ингэхгүй бол make-audio.mjs дараа нь самбарыг бүтнээр дахин үүсгэж кредит зарцуулна). Эхлээд text_to_json.py ажилласан байх ёстой.
  python3 splice_apply.py <хичээл> <самбар> <залгасан.mp3> <шинэ өгүүлбэрийн тэмдэгтийн тоо>"""
import datetime, hashlib, json, shutil, sys
from common import R, W, key, lesson
if len(sys.argv) != 5: sys.exit(__doc__)
p, n, f, ch = sys.argv[1:]; c, w = p.split('/'); d = R / f'public/lessons/{c}/audio'
mp3, mf = d / f'{w}-board{n}.mp3', d / f'{w}.manifest.json'; m = json.loads(mf.read_text())
t = next(b for b in lesson(p)['boards'] if b['id'] == int(n))['audioText'].strip(); e = m[n]
h = hashlib.sha256(f"{e['voiceId']}\n{t}".encode()).hexdigest()[:16]
if h == e['hash']: sys.exit('audioText өөрчлөгдөөгүй: эхлээд ноорогийг засаж text_to_json.py ажиллуул')
shutil.copy(mp3, W / f'oldmp3/{key(p, n)}.mp3'); shutil.copy(f, mp3)
e.update(hash=h, chars=len(t), at=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')); e.setdefault('spliced', []).append(int(ch))
mf.write_text(json.dumps(m, ensure_ascii=False, indent=1) + '\n'); print(f'{p} #{n}: тавигдлаа. Дараа нь: gaps.sh, dtw_remap.py, шалгалт')
