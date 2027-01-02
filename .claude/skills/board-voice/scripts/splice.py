#!/usr/bin/env python3
"""Дууны нэг хэсгийг (1–3 өгүүлбэр) шинээр үүсгэсэн mp3-аар солино. Дахин шахахгүй: MP3 фреймүүдийг чимээгүй завсарт залгана.

  python3 splice.py <хичээл> <самбар> <эхлэх> <дуусах> <шинэ.mp3> <гаралт.mp3> [<ш0> <ш1>]
  python3 splice.py --pauses <шинэ.mp3>      # завсруудыг хэвлэнэ: ш0, ш1-ийг эндээс сонгоно
эхлэх / дуусах — show.py-ийн цаг (сек): солих өгүүлбэрийн эхлэл ба ДАРААГИЙН өгүүлбэрийн эхлэл ('end' — дууны төгсгөл).
ш0 / ш1 — шинэ файлыг хөрш өгүүлбэртэй нь үүсгэсэн бол авах өгүүлбэрийн эхлэл ба дараагийнх нь эхлэл (шинэ файлын цагаар).
Хэвлэх зүйл: чангарал, хоолойн өндрийн зөрүү. Чангарлыг 1.5 дБ алхмаар автоматаар тэгшилнэ."""
import subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from common import R
SR, FR, DELAY = 44100, 1152, 529

def crc16(b):
    c = 0
    for x in b:
        c ^= x
        for _ in range(8): c = (c >> 1) ^ 0xA001 if c & 1 else c >> 1
    return c

def frames(path):
    d = Path(path).read_bytes(); p = 0; out = []
    while p + 4 <= len(d):
        h = int.from_bytes(d[p:p + 4], 'big')
        assert h >> 17 == 0x7ffd and h >> 12 & 15 == 9 and h >> 10 & 3 == 0 and h >> 6 & 3 == 3, f'{path}: 128 kbps, 44.1 кГц, моно MP3 биш ({p})'
        n = 417 + (h >> 9 & 1); out.append(d[p:p + n]); p += n
    assert out[0][21:25] == b'Info', f'{path}: Info толгой алга'
    return out[0], out[1:]

HEAD = lambda f: 21 if f[1] & 1 else 23            # толгой 4 (+CRC 2) + side info 17
def silent(tail):
    """Дараагийн фреймийн bit reservoir-ийг (511 хүртэл байт) дамжуулдаг 2 чимээгүй фрейм"""
    body = 417 - 21; buf = (bytes(2 * body) + tail)[-2 * body:]
    return [b'\xff\xfb\x90\xc0' + bytes(17) + buf[i * body:(i + 1) * body] for i in (0, 1)]
def part(F, a, b): return silent(b''.join(f[HEAD(f):] for f in F[max(0, a - 3):a])) + F[a:b]
def gain(f, k):
    if not k: return f
    o = HEAD(f) - 17; v = int.from_bytes(f[o:o + 17], 'big')
    for g in (0, 1):                                 # mdb 9 + private 5 + scfsi 4, гранул бүр 59 бит
        s = 136 - (18 + 59 * g + 21) - 8
        if v >> (136 - (18 + 59 * g) - 12) & 0xfff: v = v & ~(255 << s) | max(0, min(255, (v >> s & 255) + k)) << s
    return f[:o] + v.to_bytes(17, 'big') + f[o + 17:]

def decode(*files):
    js = r"""import {readFileSync,writeFileSync,readdirSync,existsSync} from 'node:fs';import {createRequire} from 'node:module';import {homedir} from 'node:os';
const {chromium}=createRequire(process.cwd()+'/package.json')('playwright-core'),r=homedir()+'/.cache/ms-playwright';
const p=readdirSync(r).filter(d=>/^chromium-\d+$/.test(d)).flatMap(d=>['chrome-linux64','chrome-linux'].map(s=>`${r}/${d}/${s}/chrome`)).find(existsSync);
const b=await chromium.launch({executablePath:p,headless:true});try{const g=await b.newPage();for(const f of process.argv.slice(2)){
const o=await g.evaluate(async s=>{const u=Uint8Array.from(atob(s),c=>c.charCodeAt(0)),x=(await new OfflineAudioContext(1,1,44100).decodeAudioData(u.buffer)).getChannelData(0),z=new Uint8Array(x.buffer,x.byteOffset,x.byteLength);let t='';for(let i=0;i<z.length;i+=32768)t+=String.fromCharCode(...z.subarray(i,i+32768));return btoa(t)},readFileSync(f).toString('base64'));writeFileSync(f+'.f32',Buffer.from(o,'base64'))}}finally{await b.close()}"""
    with tempfile.TemporaryDirectory() as t:
        L = []
        for i, f in enumerate(files): q = Path(t) / f'{i}.mp3'; q.write_bytes(Path(f).read_bytes()); L.append(str(q))
        m = Path(t) / 'd.mjs'; m.write_text(js); subprocess.run(['node', str(m), *L], check=True, cwd=R)
        return [np.fromfile(q + '.f32', np.float32).astype(float) for q in L]

W = 441
def rms(x): n = len(x) // W; return np.sqrt((x[:n * W].reshape(n, W) ** 2).mean(1))
def level(x, th): r = rms(x); r = r[r >= th]; return 20 * np.log10(np.sqrt((r ** 2).mean()))
def pitch(x, th):
    v = []
    for i in range(0, len(x) - 2048, 1024):
        f = x[i:i + 2048] - x[i:i + 2048].mean()
        if np.sqrt((f ** 2).mean()) < th * 3: continue
        c = np.fft.irfft(np.abs(np.fft.rfft(f * np.hanning(2048), 4096)) ** 2); k = np.arange(SR // 400, SR // 70); j = k[np.argmax(c[k])]
        if c[j] > .45 * c[0]: v.append(SR / j)
    return float(np.median(v))

def pauses(f):
    x, = decode(f); r = rms(x); q = r < np.sort(r)[int(len(r) * .9)] * .05; i = 0; print(f'нийт {len(x) / SR:.2f} сек')
    while i < len(r):
        j = i
        while j < len(r) and q[j] == q[i]: j += 1
        if q[i] and j - i >= 18: print(f'  завсар {i / 100:.2f}–{j / 100:.2f} ({(j - i) / 100:.2f})')
        i = j

def main():
    if sys.argv[1:2] == ['--pauses'] and len(sys.argv) == 3: return pauses(sys.argv[2])
    if len(sys.argv) not in (7, 9): sys.exit(__doc__)
    les, n, t0, t1, new, out = sys.argv[1:7]; cut = [float(v) for v in sys.argv[7:]]; c, w = les.split('/')
    old = R / f'public/lessons/{c}/audio/{w}-board{n}.mp3'; assert Path(out).resolve() != old.resolve(), 'гаралтыг тусдаа файлд бич'
    (IH, O), (_, N) = frames(old), frames(new); o, x = decode(old, new); D = len(o) / SR
    th = np.sort(rms(o))[int(len(o) // W * .9)] * .05; on = lambda a: np.where(rms(a) >= th)[0] * W / SR
    t0 = float(t0); t1 = D if t1 == 'end' else float(t1); ao, ax = on(o), on(x)
    if cut: ax = ax[(ax >= cut[0] - .12) & (ax < cut[1] - .06)]
    s0 = ao[ao >= t0 - .12][0]; e0 = ao[ao < t1 - .06][-1] + .01        # хуучин хэсгийн дуу гарсан хязгаар
    nx, ne = ax[0], ax[-1] + .01; xs = x[int(nx * SR):int(ne * SR)]; fi = lambda t: max(0, round((t * SR + DELAY) / FR))
    L0, L1 = level(o[int(s0 * SR):int(e0 * SR)], th), level(xs, th); k = round((L0 - L1) / 1.505)
    a, b = fi(s0 - .10), fi(e0 + .10); q0, q1 = max(1, fi(nx - .05)), fi(ne + .05)
    mid = [gain(f, k) for f in part(N, q0, q1)]; res = (O[:a] if s0 > .2 else O[:1]) + mid + (part(O, b, len(O)) if t1 < D - .2 else O[-3:])
    h = bytearray(IH); fl = int.from_bytes(h[25:29], 'big'); p = 29; tot = len(IH) + sum(map(len, res))
    if fl & 1: h[p:p + 4] = len(res).to_bytes(4, 'big'); p += 4
    if fl & 2: h[p:p + 4] = tot.to_bytes(4, 'big'); p += 4
    if fl & 4: h[p:p + 100] = bytes(i * 256 // 100 for i in range(100))
    if any(h[190:192]): h[190:192] = crc16(h[:190]).to_bytes(2, 'big')
    Path(out).write_bytes(bytes(h) + b''.join(res)); y, = decode(out)
    P0, P1, PA = pitch(o[int(s0 * SR):int(e0 * SR)], th), pitch(xs, th), pitch(o, th); dP = (P1 / PA - 1) * 100
    j0 = (a * FR - DELAY) / SR; j1 = j0 + (len(mid) * FR) / SR
    print(f'солив {s0:.2f}–{e0:.2f} → {ne - nx:.2f} сек; залгаас ≈{j0:.2f}, {j1:.2f}; нийт {D:.2f} → {len(y) / SR:.2f} сек (тооцоо {D + (len(res) - len(O)) * FR / SR:.2f})')
    print(f'чангарал {L0:.1f} → {L1:.1f} дБ, засвар {k * 1.505:+.1f} дБ; өндөр: хуучин {P0:.0f}, шинэ {P1:.0f}, самбарын дундаж {PA:.0f} Гц ({dP:+.0f}%)')
    # шалгалт: хөндөөгүй хэсэг яг хэвээр, залгаасанд чимээ алга
    i0 = int((j0 - .03) * SR); m = len(o) - int((e0 + .2) * SR)
    d0 = np.abs(y[:i0] - o[:i0]).max() if i0 > 0 else 0; d1 = np.abs(y[-m:] - o[-m:]).max() if t1 < D - .2 else 0
    pk = [np.abs(y[max(0, int((j - .03) * SR)):int((j + .05) * SR)]).max() for j in (j0, j1)]
    ok = d0 < 1e-3 and d1 < 1e-3 and max(pk) < th * 3
    print(f'шалгалт: өмнөх хэсгийн зөрүү {d0:.1e}, дараах {d1:.1e}; залгаасын оргил {pk[0]:.4f}, {pk[1]:.4f} (чимээгүйн босго {th:.4f})', '✓' if ok else '✗ ШАЛГА')
    sys.exit(not ok)
if __name__ == '__main__': main()
