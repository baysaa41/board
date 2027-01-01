#!/bin/bash
# Хөтчөөр тоглуулж зураас/ярианы зөрүүг хэмжинэ (3 зэрэг). Кадр гацсан хугацааг хасаж тооцно.
. "$(dirname "$0")/lib.sh"; T=e2e/sync-bv-$$.mjs; trap 'rm -f "$T"' EXIT
python3 - "$T" <<'P'
import sys
s=open('e2e/sync-check.mjs').read().replace('width: 1400, height: 820','width: 760, height: 480')
a="    const hit = log.find(r => r[1] > c.d0 + 0.001);\n    const off = hit ? hit[0] - c.a0 : NaN;"
assert a in s,'sync-check.mjs өөрчлөгдсөн: sync.sh-ийг шинэчил'
open(sys.argv[1],'w').write(s.replace(a,"""    const k = log.findIndex(r => r[1] > c.d0 + 0.001), hit = log[k];
    const raw = hit ? hit[0] - c.a0 : NaN;
    const off = !hit ? NaN : raw < 0 ? raw : Math.max(0, (log[k - 1]?.[0] ?? 0) - c.a0);"""))
P
export CHROME_PATH=${CHROME_PATH:-$(ls -d ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome | tail -1)} T P C K BV_WORK
printf '%s\n' $N | xargs -P3 -I{} bash -c 'timeout 200 node $T $P {} > $BV_WORK/sync/$C-$K-{}.log 2>&1 || true'
for n in $N; do grep 'самбар\|зөрүү\|урт кадр' "$BV_WORK/sync/$C-$K-$n.log" || echo "самбар $n: ажиллаагүй, $BV_WORK/sync/$C-$K-$n.log"; done
