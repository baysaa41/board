#!/usr/bin/env python3
"""Унших текстийн ноорог (audio-texts-*.md) шалгагч: самбар дутуу/илүү, гарчиг зөрсөн, цифр/латин/тэмдэг үлдсэн, дуудлагын дүрэм.
Хэрэглээ: python3 scripts/audio_check.py <файл.md>...      --status : курс бүрийн бүрдэлт"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
L = ROOT / 'public/lessons'
# TTS буруу уншдаг тул өөрөөр бичих үгс (хэрэглэгчийн засвар)
SAY = {r'\bүйлд(?=[эл])': 'үүлд…', r'\bквадрат': 'кавдрат…', r'\bногд': 'ноогд…', r'\bалгебр': 'аалгебр…', r'\bмодуль|\bмодули': 'модул…', r'\bвенн': 'вэнн',
       r'\b(нэгийн|хоёрын|гурвын|дөрвийн|тавын|зургаагийн|долоогийн|наймын|есийн|арвын) харьцаа(тай|гаар|нууд|нд)': 'ес, арван нэг харьцаатай',
       r'\b(хорин|гучин|дөчин|тавин|жаран|далан|наян|ерэн)(ыг|ийг|аас|оос|ээс|өөс|д)\b|\b(ернээс|араваас|араваар|гураваар|гуравнд)\b': 'хорийг, наяас, арваас… (тооны үндсэн хэлбэр)',
       r'\b(ыг|ийг|[а-яёөү]+) (үржих|харьцах) [а-яёөү]+ (хүснэгт|хөлөг|хөлг|дэд хүснэгт|торонд|домино|хавтан|зурвас)': 'наймыг үржих арав хэмжээтэй …',
       r'\b(нэг|хоёр|гурав|дөрөв|тав|зургаа|долоо|найм|ес|арав) (үржих|харьцах) [а-яёөү ]+ (хэмжээтэй|хүснэгт|хөлөг|хөлг)': 'наймыг үржих арав хэмжээтэй',
       r'(?<!гэсэн )\bүржвэр \w+ хуваагд': 'давталт',
       r'\b(гурав|дөрөв|тав|долоо|найм|ес|арав) зэрэг\b': 'таван зэрэг, гурван зэрэг…',
       # үсгийн нэр (эм, эр, эс жинхэнэ үг байж болох тул доорх хэллэгүүдийг алгасна)
       r'\b(а|б|о|е|ц)\b': 'аа, бээ, оо, еэ, цээ', r'\bэрт?эй\b|\bэр\b(?! хүн)': 'ээр', r'\bэм\b(?! (бичи|биеэс|дуслаар))|\bэмд\b': 'ээм', r'\bэн\b': 'ээн', r'\bэл\b': 'ээль',
       r'\bэс\b(?= (үсэг|дээр|нь|настай|нэмэх|хасах|тэнцүү))': 'ээс', r'\bаш(ийг|т)?\b': 'ааш', r'\b(кью|кю)\b': 'күү', r'\bикс': 'ийкс', r'\b(игрек|игрэг|ийгрек)': 'ийгрэг',
       r'\bэф(ийн|д|ийг|ээс|тэй|ээр)?\b': 'ээф',
       r'\bэ\b(?! хоёр, нийт)': 'еэ',
       r'\bдэ\b(?! жин)': 'дээ', r'\bгэ\b': 'гээ', r'\b(цэ|сээ)\b': 'цээ', r'\bтэ\b': 'тээ', r'\b[вб]э(?=-)': 'вээ, бээ'}


def parse(p):
    out, cur, n = {}, None, None
    for l in re.sub(r'<!--.*?-->', '', Path(p).read_text(encoding='utf-8'), flags=re.S).splitlines():
        if m := re.match(r'## (\S+)', l):
            cur = out.setdefault(m[1], {})
        elif m := re.match(r'### (\d+)\. ?(.*)', l):
            n = int(m[1]); cur[n] = [m[2], '']
        elif cur is not None and cur and l.strip():
            cur[n][1] += l.strip() + ' '
    return out


def main(files):
    bad = chars = cnt = 0
    for f in files:
        for path, bs in parse(f).items():
            real = {b['id']: b['title'] for b in json.loads((L / f'{path}.json').read_text(encoding='utf-8'))['boards']}
            E = [f'дутуу самбар {i}' for i in real if not bs.get(i, ['', ''])[1].strip()] + [f'илүү самбар {i}' for i in bs if i not in real]
            for i, (t, x) in bs.items():
                if real.get(i, t) != t: E.append(f'{i}: гарчиг «{t}» ≠ «{real[i]}»')
                if m := re.findall(r"[^\sА-Яа-яЁёӨөҮү.,:;?!«»()—–-]+", x): E.append(f'{i}: унших боломжгүй тэмдэгт {m[:6]}')
                E += [f'{i}: «{m[0]}…» → {v}' for k, v in SAY.items() if (m := re.search(k, x, re.I))]
                chars += len(x.strip()); cnt += 1
            for e in E: print(path, e)
            bad += len(E)
    print(f'{cnt} самбар, {chars} тэмдэгт (дуу үүсгэвэл ≈ {chars * 2} кредит), алдаа {bad}')
    return bad


def status():
    draft = {(p, i) for f in (ROOT / 'scripts').glob('audio-texts*.md') for p, bs in parse(f).items() for i, (_, x) in bs.items() if x.strip()}
    tot = [0, 0, 0]
    for d in sorted(x for x in L.iterdir() if x.is_dir()):
        n = a = dr = 0
        for f in d.glob('*.json'):
            for b in json.loads(f.read_text(encoding='utf-8'))['boards']:
                n += 1
                if b.get('audioText'): a += 1
                elif (f'{d.name}/{f.stem}', b['id']) in draft: dr += 1
        tot = [x + y for x, y in zip(tot, (n, a, dr))]
        print(f'{d.name:20} самбар {n:4}  текст орсон {a:3}  ноорог {dr:3}  дутуу {n - a - dr:4}')
    print(f'НИЙТ самбар {tot[0]}  текст орсон {tot[1]}  ноорог {tot[2]}  дутуу {tot[0] - tot[1] - tot[2]}')


if __name__ == '__main__':
    if '--status' in sys.argv: status()
    else: sys.exit(bool(main(sys.argv[1:])))
