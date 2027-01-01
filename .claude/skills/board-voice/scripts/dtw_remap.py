#!/usr/bin/env python3
"""Дахин дуу оруулсан самбарын cue-г хуучин → шинэ дууны спектрийн тулгалтаар (DTW) шилжүүлнэ.
Хуучин mp3: $BV_WORK/oldmp3/<курс>-weekNN-M.mp3. Эхлээд --apply-гүй ажиллуулж шалгана."""
import re, subprocess
import numpy as np
from common import *
H=640 # 40мс
def feat(f):
    x=np.fromfile(f,dtype=np.int16).astype(np.float32)/32768;n=(len(x)-1024)//H
    F=np.abs(np.fft.rfft(x[np.arange(1024)[None]+H*np.arange(n)[:,None]]*np.hanning(1024),axis=1))**2
    mel=lambda h:2595*np.log10(1+h/700);inv=lambda m:700*(10**(m/2595)-1)
    e=inv(np.linspace(mel(80),mel(7000),28));fr=np.arange(513)*16000/1024
    B=np.array([np.clip(np.minimum((fr-e[i])/(e[i+1]-e[i]),(e[i+2]-fr)/(e[i+2]-e[i+1])),0,None) for i in range(26)])
    L=np.log(F@B.T+1e-5);D=np.cos(np.pi*np.arange(1,14)[:,None]*(np.arange(26)+.5)/26);C=L@D.T
    E=L.mean(1,keepdims=True);return np.hstack([(C-C.mean(0))/C.std(0),2*(E-E.mean())/E.std()])
def path(a,b):
    d=np.sqrt(np.maximum(0,(a*a).sum(1)[:,None]+(b*b).sum(1)[None]-2*a@b.T));n,m=d.shape
    G=np.full((n+1,m+1),np.inf);G[0,0]=0;P=np.zeros((n+1,m+1),np.int8)
    for i in range(1,n+1):
        for j in range(1,m+1):
            c=(G[i-1,j-1],G[i-1,j]+.6,G[i,j-1]+.6);k=min(range(3),key=c.__getitem__);P[i,j]=k;G[i,j]=c[k]+d[i-1,j-1]
    i,j=n,m;r=[]
    while i and j:
        r.append((i-1,j-1));k=P[i,j];i-=k!=2;j-=k!=1
    r=np.array(r[::-1]);return r,d[r[:,0],r[:,1]].mean(),d.mean()

def main():
    p, ids = args(); c, w = p.split('/'); ap = '--apply' in sys.argv; j = lesson(p); sc = R / f'scripts/cues/{c}-{w}.txt'; L = sc.read_text().split('\n')
    todo = [b for b in j['boards'] if (not ids or b['id'] in ids) and (W / f"oldmp3/{key(p, b['id'])}.mp3").exists()]
    if not todo: sys.exit(f'хуучин mp3 алга: {W}/oldmp3/{key(p, "N")}.mp3')
    subprocess.run(['node', str(Path(__file__).with_name('decode.mjs')), str(W), p, *[str(b['id']) for b in todo]], check=True, cwd=R)
    for b in todo:
        n = b['id']; k = key(p, n); r, cost, rnd = path(feat(W / f'pcm/{k}.o'), feat(W / f'pcm/{k}.n'))
        go, gn = ([x['end'] for x in gaps(p, n, d)['gaps']] for d in ('gapsold', 'gaps'))
        def m(t):
            if t <= .3: return t
            v = float(np.median(r[np.abs(r[:, 0] * .04 - t) <= .06][:, 1]) * .04) if t < r[-1, 0] * .04 else t - r[-1, 0] * .04 + r[-1, 1] * .04
            near = min(go, key=lambda g: abs(g - t), default=1e9)
            if abs(near - t) <= .12 and gn:  # өгүүлбэрийн эхлэл: шинэ дууны завсрын төгсгөлд наана
                q = min(gn, key=lambda g: abs(g - v))
                if abs(q - v) <= .35: v = q + (t - near)
            return round(max(0., v), 2)
        cs = [s['cue'] for s in b['steps'] if 'cue' in s]; nw = [m(t) for t in cs]
        print(n, f'зардал {cost:.2f} / санамсаргүй {rnd:.2f}', 'дараалал зөв' if nw == sorted(nw) else 'ДАРААЛАЛ АЛДАА', '|', ' '.join(f'{a}→{z}' for a, z in zip(cs, nw)))
        if not ap or nw != sorted(nw) or cost > rnd * .55: continue
        for s in b['steps']:
            if 'cue' in s: s['cue'] = m(s['cue'])
        cur = None
        for i, x in enumerate(L):
            if h := re.match(r'# (\d+)', x): cur = int(h[1])
            elif cur == n and x.strip() and not x.startswith('//'):
                L[i] = ' | '.join(f'{m(float(t)):g} {q}' for t, q in (y.strip().split(' ', 1) for y in x.split(' | ')))
    if ap: save(p, j); sc.write_text('\n'.join(L)); print('хэрэглэв (давтан --apply бүү хий: цаг дахин шилжинэ)')


main()
